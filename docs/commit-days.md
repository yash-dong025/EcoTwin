# Twenty commit days

All project files are present locally. Day 1 builds on the shared GitHub foundation on Yash's implementation branch, `yash-donga/ecotwin`. Each day covers a different set of files. Review the day's change, run its check and record your own observations before committing. Coordinate responsibilities and share progress with your team. The schedule uses 20 working days; Day 1 is December 30, 2026. Continue on weekdays through January 26, 2027.

From the project root, preview a milestone with `python3 tools/stage_day.py 1`. Add `--stage` to stage only that milestone. Inspect the staged changes, then commit using the suggested message or your own. Repeat with the next number on your next working day. Use explicit paths for any additional changes you made that day.

```sh
cd ~/Desktop/EcoTwin
python3 tools/stage_day.py 1 --stage
git diff --cached --stat
git diff --cached
git commit -m "docs: define EcoTwin scope and daily milestones"
```

If you unpack the ZIP into a fresh folder, run `git init -b main` there once. The helper only stages files. Git records the date when you actually commit.

| Day | Suggested commit | What to review or demonstrate |
| --- | --- | --- |
| 1 | `docs: define EcoTwin scope and daily milestones` | Read the official brief. Agree on owners and review dates with your team. |
| 2 | `build: pin the simulation and test dependencies` | Create a Python 3.12 environment and verify the installed SUMO version. |
| 3 | `feat: generate the four-junction street network` | Trace the eight directions of travel through the two-by-two signal grid. |
| 4 | `feat: model directional demand and signal clearance` | Review rush-direction changes and time the minimum green, amber and all-red phases. |
| 5 | `feat: render the district map and planner dashboard` | From frontend run npm ci and npm run dev. Inspect the base map before connecting SUMO. |
| 6 | `feat: disperse tailpipe emissions over the city grid` | Inject one gram into an interior cell. Inspect the next tick and explain the loss. |
| 7 | `feat: collect live vehicles and emissions from SUMO` | Advance a seeded city, inspect an emitting vehicle and trace its contribution to one grid cell. |
| 8 | `feat: encode traffic observations and phase decisions` | Check the four binary requests and reverse the queued direction at one junction. |
| 9 | `feat: wrap the city in a Gymnasium environment` | Inspect the observation shape, decision interval and two reward terms. |
| 10 | `feat: stream fixed-time traffic to the live dashboard` | Build the frontend and run ECOTWIN_CONTROLLER=fixed python -m uvicorn twin.api:app. Inspect the moving cars, cells and signals. |
| 11 | `test: verify simulation broadcasting and failure cleanup` | Run the stream tests and inspect the single-worker lifecycle. |
| 12 | `feat: compare controllers on paired demand seeds` | Read the metric definitions. Verify that each controller uses identical held-out traffic requests. |
| 13 | `feat: train the shared signal policy with clipped PPO` | Run training or review a rollout and validation scores for both learning rates. |
| 14 | `model: package trained PPO weights and validation evidence` | Load the checkpoint and run the signal and Gymnasium integration tests. |
| 15 | `test: verify learned control in the live map` | Run the API tests and start the server with its default PPO controller. Compare signal activity with the carbon layer. |
| 16 | `report: record held-out simulation outcomes` | Run the benchmark and compare per-seed waits, arrivals, CO₂ and hotspot readings. |
| 17 | `docs: interpret the emissions and wait tradeoff` | Review the combined reward against the fixed and initial controllers. |
| 18 | `build: package the simulator and dashboard in Docker` | Build the image, run it locally and watch the charts update. |
| 19 | `feat: launch EcoTwin directly from the Desktop` | Use the launcher and inspect simulator startup and shutdown. |
| 20 | `docs: publish the run and demonstration guide` | Run all tests, review the guide, then demonstrate the complete project with your team. |

After day 20, run `git status --short` and `git log --format='%ad %s' --date=short` to check the result.
