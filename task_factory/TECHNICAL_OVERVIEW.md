# Technical overview — JSONCpp Coding Task Factory

## Objective

This project packages five independent, feature-oriented C++ tasks against one pinned JSONCpp source revision. Each task is an isolated Harbor evaluation package with an instruction, an Ubuntu build environment, a reference patch, a verifier, and a reward contract.

## Reproducible source baseline

- Upstream repository: https://github.com/open-source-parsers/jsoncpp
- Base commit: `93acc7b155048f1a66c43235cc205519f1e7a6ea`
- Build system: CMake
- Language standard for task tests: C++11
- Task environment: Ubuntu 24.04 with CMake, GCC/G++, Git and CA certificates
- Harbor version family: `0.25.*`

Each task Dockerfile checks out the same full 40-character commit. The task patches are kept separate so each challenge starts from the identical baseline.

## Task catalogue

1. **Recursive object merge** — merge JSON object trees recursively, with documented overwrite behavior.
2. **JSON path lookup** — resolve a delimited path through nested object members and return a value pointer or null.
3. **Array filter utility** — return a new array containing elements accepted by a predicate.
4. **Flatten nested object** — flatten nested object members into joined keys.
5. **Object diff utility** — identify added, removed and changed top-level object members.

## Evaluation design

The verifier builds the pinned project and runs the upstream CTest suite first. It then compiles and runs a task-specific regression test and a feature acceptance test.

- **NOP trial:** the feature is absent, so the feature test should fail; the existing regression test must pass. Expected reward: `0.0`.
- **Oracle trial:** Harbor applies `solution/solution.patch`; both regression and feature tests should pass. Expected reward: `1.0`.

A null/missing reward is an infrastructure or verifier failure, not a valid score. A NOP score of zero alone is insufficient evidence if the regression suite also failed; inspect the test log.

## Factory utility

`task_factory/factory.py` reads a JSON manifest, verifies the pinned commit and exactly five task definitions, checks patch applicability, and writes the standard task directory layout. Required test assets include the feature and regression C++ files, the two test-list JSON files, and an executable `tests/test.sh`.

## Limitations and quality considerations

JSONCpp describes itself as a mature project in maintenance mode, with major new APIs generally outside its normal upstream scope. The proposed utilities are therefore hackathon task proposals, not claims about accepted upstream roadmap work. Each API's edge cases and public naming should be reviewed carefully before final submission.

## Validation status

The task packages and automation are committed. Harbor/Docker reward outcomes must be taken from the GitHub Actions run artifacts; no pass is claimed until the 10 expected trial results have actually been recorded.
