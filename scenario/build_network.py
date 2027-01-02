"""Rebuild city.net.xml from the twelve nodes and eight straight-through routes."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
# Coordinates use local metres, with north pointing up.
NODES = {
    "SW": (120, 120), "SE": (240, 120), "NW": (120, 240), "NE": (240, 240),
    "W0": (0, 120), "W1": (0, 240), "E0": (360, 120), "E1": (360, 240),
    "S0": (120, 0), "S1": (240, 0), "N0": (120, 360), "N1": (240, 360),
}
CORRIDORS = [
    ("W0", "SW", "SE", "E0"), ("W1", "NW", "NE", "E1"),
    ("S0", "SW", "NW", "N0"), ("S1", "SE", "NE", "N1"),
]


def write_xml(root, path):
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def build():
    nodes = ET.Element("nodes")
    for name, (x, y) in NODES.items():
        ET.SubElement(nodes, "node", id=name, x=str(x), y=str(y),
                      type="traffic_light" if name in {"SW", "SE", "NW", "NE"} else "priority")
    edges = ET.Element("edges")
    connections = ET.Element("connections")
    routes = ET.Element("routes")
    ET.SubElement(routes, "vType", id="car", vClass="passenger",
                  emissionClass="HBEFA3/PC_G_EU4", sigma="0.35",
                  accel="2.6", decel="4.5", length="4.8", minGap="2.5")
    for path in CORRIDORS:
        for route in (path, path[::-1]):
            road_ids = []
            for start, end in zip(route, route[1:]):
                road = f"{start}_{end}"
                ET.SubElement(edges, "edge", id=road, **{"from": start, "to": end},
                              numLanes="1", speed="13.89")
                road_ids.append(road)
            for before, after in zip(road_ids, road_ids[1:]):
                ET.SubElement(connections, "connection", **{"from": before, "to": after},
                              fromLane="0", toLane="0")
            ET.SubElement(routes, "route", id=route[0], edges=" ".join(road_ids))
    converter = shutil.which("netconvert") or str(Path(sys.executable).parent / "netconvert")
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        for root, name in [(nodes, "nodes.xml"), (edges, "edges.xml"), (connections, "connections.xml")]:
            write_xml(root, folder / name)
        subprocess.run([converter, "--node-files", "nodes.xml", "--edge-files", "edges.xml",
                        "--connection-files", "connections.xml", "--no-turnarounds",
                        "--no-internal-links", "false", "--output-file", "city.net.xml"],
                       cwd=folder, check=True)
        # Retain the portable network, without netconvert's host-specific header.
        network = ET.parse(folder / "city.net.xml").getroot()
        write_xml(network, HERE / "city.net.xml")
    write_xml(routes, HERE / "routes.rou.xml")


if __name__ == "__main__":
    build()
