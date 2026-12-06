# Harbor validation

## Automated validation

The workflow `.github/workflows/harbor-task-validation.yml` runs one NOP and one Oracle trial for each of the five tasks (10 independent jobs). It installs the required Harbor version family, checks Docker and the task package structure, runs Harbor, asserts the reward, and uploads the command log plus a JSON summary as a workflow artifact.

Expected outcomes:

| Task | NOP reward | Oracle reward |
|---|---:|---:|
| recursive-object-merge | 0.0 | 1.0 |
| json-path-lookup | 0.0 | 1.0 |
| array-filter-utility | 0.0 | 1.0 |
| flatten-nested-object | 0.0 | 1.0 |
| object-diff-utility | 0.0 | 1.0 |

A NOP reward of 0.0 is meaningful only when the verifier log also shows that the pre-existing regression suite passed and the requested feature test failed. An Oracle reward of 1.0 requires the reference patch to apply and both regression and feature tests to pass.

## How to run locally

From the repository root:

```bash
python -m pip install "harbor==0.25.*"
docker info

for task in task_factory/tasks/*; do
  name="$(basename "$task")"
  harbor run -p "$task" -a nop -k 1 -o "validation-output/$name-nop" --no-delete -y
  harbor run -p "$task" -a oracle -k 1 -o "validation-output/$name-oracle" --no-delete -y
done
```

## Evidence and status

The GitHub Actions workflow uploads each trial's Harbor log and `validation-summary.json` as a downloadable artifact. The workflow run itself is the execution record. Do not mark a task validated until both jobs have completed successfully and the artifacts contain the expected rewards.

The workflow definition is committed in this branch, but execution evidence is generated only after GitHub Actions runs it. A configured workflow is not proof of a passing trial.
