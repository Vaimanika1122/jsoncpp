# Walkthrough demo script (3–5 minutes)

> This is a recording script/storyboard. It is not a recorded video.

## 1. Introduction (20 seconds)
" This project is a JSONCpp coding-task factory for the Innodata AI Hackathon. It creates five separate feature-development challenges from one pinned upstream commit."

## 2. Show the repository (40 seconds)
Open the GitHub branch `task-factory/initial-implementation`. Show `task_factory/tasks/` and the five task directories. Open one task and point out `instruction.md`, `task.toml`, `environment/Dockerfile`, `tests/test.sh`, and `solution/solution.patch`.

## 3. Explain the five tasks (45 seconds)
Briefly describe recursive object merge, JSON path lookup, array filtering, nested-object flattening, and object diff. Emphasize that each starts from the same pinned JSONCpp revision.

## 4. Explain the verifier (45 seconds)
Open `tests/test.sh`. Explain that it builds JSONCpp, runs its existing CTest regression suite, then compiles the task's feature and regression tests. The verifier writes a Harbor reward file.

## 5. Demonstrate automated validation (60–90 seconds)
Open the GitHub Actions tab and select **Harbor task validation**. Show the 10 matrix jobs. Open one NOP job and one Oracle job, then show their logs and uploaded artifacts. State the observed rewards only if the run actually completed and the artifacts confirm them.

## 6. Close (15 seconds)
"The NOP run checks that the new feature is not already present, while the Oracle run checks that the reference solution makes the feature tests pass without breaking regression behavior."
