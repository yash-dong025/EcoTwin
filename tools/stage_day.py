"""Show or stage the files for one EcoTwin review day. Commits stay manual."""
import argparse
import json
import subprocess
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    milestones = json.loads((root / "docs" / "milestones.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, choices=range(1, len(milestones) + 1))
    parser.add_argument("--stage", action="store_true", help="Run git add for these paths.")
    args = parser.parse_args()
    day = milestones[args.day - 1]
    print(day["message"])
    print(day["review"])
    print(*day["files"], sep="\n")
    if args.stage:
        repo = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=root, text=True)
        if Path(repo.strip()).resolve() != root:
            parser.error("Initialize Git in the EcoTwin folder first.")
        subprocess.run(["git", "add", "--", *day["files"]], cwd=root, check=True)


if __name__ == "__main__":
    main()
