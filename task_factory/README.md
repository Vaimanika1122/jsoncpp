# JSONCpp Coding Task Factory

This repository is a fork of the allowed Track 1 starter, `open-source-parsers/jsoncpp`. The upstream repository is unchanged.

## Base revision

Every task package is pinned to the full upstream commit:

`93acc7b155048f1a66c43235cc205519f1e7a6ea`

Each Dockerfile checks out that commit into `/app`. The agent receives only the task instruction. The oracle applies `solution/solution.patch`; the verifier builds JsonCpp, runs its CTest regression suite, and compiles/runs the task's feature test.

## Five task packages

- `recursive-object-merge` — recursively merge object trees with overwrite control
- `json-path-lookup` — retrieve a value by a delimited object-member path
- `array-filter-utility` — produce a filtered array from a predicate
- `flatten-nested-object` — flatten nested objects into joined keys
- `object-diff-utility` — report added, removed, and changed top-level members

Each folder under `task_factory/tasks/` contains `instruction.md`, `solution/solution.patch`, `solution/solve.sh`, `tests/test_feature.cpp`, `tests/test_regression.cpp`, `tests/fail_to_pass.json`, `tests/pass_to_pass.json`, `tests/test.sh`, `environment/Dockerfile`, and `task.toml`.

## Tools and running

The factory utility is in `task_factory/factory.py`. Harbor is installed using the required version family:

```sh
python -m pip install "harbor==0.25.*"
docker info
```

Run the baseline and oracle validation for each task:

```sh
harbor run -p task_factory/tasks/recursive-object-merge -a nop -k 1 -o runs/merge-nop --no-delete -y
harbor run -p task_factory/tasks/recursive-object-merge -a oracle -k 1 -o runs/merge-oracle --no-delete -y
```

Repeat with each task directory. Expected results are reward `0.0` for `nop` (feature test fails while the existing suite passes) and `1.0` for `oracle`. A null reward means an environment or harness failure.

## Validation status

The five task directories, their patch files, metadata, and required test assets are committed. **Harbor and Docker execution has not been run in this session**, so no reward values or successful build claims are reported. The local execution environment did not have Docker or Harbor installed, and GitHub cloning from that environment was blocked by DNS/network resolution. Run the commands above on a machine with Docker and Harbor before submission and preserve the run logs as validation evidence.

## Submission items still needed

The hackathon guide also asks for saved validation logs, a technical explanation, sample outputs, and an end-to-end walkthrough demo. Those are not represented as completed by this repository scaffold.
