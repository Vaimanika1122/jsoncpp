# JSONCpp Coding Task Factory

This fork is based on the eligible `open-source-parsers/jsoncpp` starter repository. The original upstream repository is not modified.

## Pinned starting point

All five tasks use this exact base commit:

`f6e5c9567d68b754186c858368c3110a6838b0ee`

The branch head contains the task-factory tooling and task packages. The five oracle changes are supplied separately as patches so the no-op agent starts from the unmodified base and the oracle applies only the requested feature.

## Five feature task packages

Each directory under `task_factory/tasks/` is a separate task package. It contains:

- `instruction.md`: requested new behavior and acceptance criteria
- `solution/solution.patch`: oracle implementation patch
- `tests/test_feature.cpp`: feature-specific C++ test
- `tests/test_regression.cpp`: existing parser/writer behavior regression check
- `tests/fail_to_pass.json` and `tests/pass_to_pass.json`: test group manifests
- `tests/run.sh`: CMake build and test runner
- `environment/Dockerfile`: Ubuntu 24.04 build environment
- `task.toml`: task metadata and pinned `base_commit`

Tasks:
1. `recursive-object-merge`
2. `json-path-lookup`
3. `array-filter-utility`
4. `flatten-nested-object`
5. `object-diff-utility`

## Task factory utility

`factory.py` is a reusable manifest-driven packager. It requires a JSON manifest with exactly five fully authored tasks; it intentionally does not invent task requirements, tests, or oracle patches. `tasks.example.json` is a schema example, not a ready-to-run five-task manifest.

Install Harbor using the hackathon-required version family:

```sh
pip install "harbor==0.25.*"
```

## Validation status and commands

The repository packages and their Git metadata have been checked. Harbor execution and reward values have **not** yet been run from this environment. Do not report a task as validated until both commands complete successfully in Docker:

```sh
harbor run -p task_factory/tasks/<task-id> -a nop -k 1 -o runs/<task-id>-nop --no-delete -y
harbor run -p task_factory/tasks/<task-id> -a oracle -k 1 -o runs/<task-id>-oracle --no-delete -y
```

Expected behavior for a correctly configured task:
- `nop`: reward 0.0 because the feature test fails while regression checks pass
- `oracle`: reward 1.0 because the oracle patch supplies the requested behavior and all tests pass
- `null` reward: environment/harness failure requiring investigation

Keep tasks scoped to new feature behavior, not bug fixes. Do not claim Harbor reward validation until actual run output has been recorded.
