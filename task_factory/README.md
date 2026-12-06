# Repository Task Factory

A small, repository-aware packager for Track 1 Coding Task Factory submissions.

The factory reads a Git checkout, verifies the pinned base commit, and turns a manifest of authored feature tasks into Harbor-compatible task directories. It deliberately does not invent feature requirements or silently synthesize solution patches: each task must provide its instruction, oracle patch, tests, runner, and Docker environment.

## Requirements

- Python 3.10+
- Git
- Docker (for Harbor execution)
- `pip install "harbor==0.25.*"`

## Generate

From the repository root:

```sh
python3 task_factory/factory.py generate \
  --repo . \
  --manifest task_factory/tasks.json \
  --output generated_tasks
```

The manifest must pin a full 40-character commit SHA and contain exactly five distinct tasks. Each task supplies a unified Git patch and the complete contents of its package files. Required package files are:

- `instruction.md`
- `solution/solution.patch`
- `tests/fail_to_pass.json`
- `tests/pass_to_pass.json`
- `tests/run.sh`
- `environment/Dockerfile`

Additional test sources may be included under `tests/`. The factory writes `task.toml` with the pinned `base_commit`.

## Validate

The factory performs structural validation and checks every solution patch with `git apply --check` against the pinned checkout. It does not claim that Harbor execution passed; run the generated tasks separately:

```sh
harbor run -p generated_tasks/<task-id> -a nop -k 1 -o runs/<task-id>-nop --no-delete -y
harbor run -p generated_tasks/<task-id> -a oracle -k 1 -o runs/<task-id>-oracle --no-delete -y
```

Expected outcomes for a correctly authored task are reward 0.0 for `nop` (new feature tests fail while regression tests pass) and 1.0 for `oracle`. A null reward indicates an environment or harness failure and must be investigated.

## Manifest format

See `tasks.example.json`. Paths are relative to each task package and contents are UTF-8 strings. Keep feature tasks genuinely distinct and scoped to new behavior; do not submit bug fixes as feature tasks.
