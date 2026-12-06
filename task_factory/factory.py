#!/usr/bin/env python3
"""Generate five Harbor task packages from a pinned Git checkout and manifest."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

REQUIRED_FILES = {
    "tests/fail_to_pass.json",
    "tests/pass_to_pass.json",
    "tests/test_feature.cpp",
    "tests/test_regression.cpp",
    "tests/test.sh",
}
TASK_ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,47}$")


class FactoryError(Exception):
    """An invalid repository, manifest, or task package."""


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if result.returncode:
        raise FactoryError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise FactoryError(f"cannot read manifest {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise FactoryError("manifest root must be a JSON object")
    return value


def validate_manifest(manifest: dict[str, Any], repo: Path) -> tuple[str, list[dict[str, Any]]]:
    base = manifest.get("base_commit")
    if not isinstance(base, str) or not re.fullmatch(r"[0-9a-f]{40}", base):
        raise FactoryError("base_commit must be a full 40-character lowercase Git SHA")
    git(repo, "cat-file", "-e", f"{base}^{{commit}}")
    tasks = manifest.get("tasks")
    if not isinstance(tasks, list) or len(tasks) != 5:
        raise FactoryError("the manifest must contain exactly five tasks")
    seen: set[str] = set()
    for index, task in enumerate(tasks, start=1):
        if not isinstance(task, dict):
            raise FactoryError(f"task {index} must be an object")
        task_id = task.get("id")
        if not isinstance(task_id, str) or not TASK_ID.fullmatch(task_id):
            raise FactoryError(f"task {index} has an invalid id")
        if task_id in seen:
            raise FactoryError(f"duplicate task id: {task_id}")
        seen.add(task_id)
        for field in ("title", "instruction", "patch", "dockerfile"):
            if not isinstance(task.get(field), str) or not task[field].strip():
                raise FactoryError(f"{task_id}: {field} must be a non-empty string")
        files = task.get("files")
        if not isinstance(files, dict):
            raise FactoryError(f"{task_id}: files must map relative paths to text")
        missing = REQUIRED_FILES - set(files)
        if missing:
            raise FactoryError(f"{task_id}: missing required files: {', '.join(sorted(missing))}")
        for name, content in files.items():
            rel = Path(name)
            if rel.is_absolute() or ".." in rel.parts or not isinstance(content, str):
                raise FactoryError(f"{task_id}: unsafe path or non-text content: {name}")
        for name in ("tests/fail_to_pass.json", "tests/pass_to_pass.json"):
            try:
                names = json.loads(files[name])
            except json.JSONDecodeError as exc:
                raise FactoryError(f"{task_id}: invalid JSON in {name}: {exc}") from exc
            if not isinstance(names, list) or not names or not all(isinstance(x, str) for x in names):
                raise FactoryError(f"{task_id}: {name} must be a non-empty JSON string array")
        if set(json.loads(files["tests/fail_to_pass.json"])) & set(
            json.loads(files["tests/pass_to_pass.json"])
        ):
            raise FactoryError(f"{task_id}: feature and regression test lists overlap")
    return base, tasks


def check_patch(repo: Path, base: str, patch: str, task_id: str) -> None:
    head = git(repo, "rev-parse", "HEAD")
    if head != base:
        raise FactoryError(f"checkout HEAD is {head}; expected base_commit {base}")
    result = subprocess.run(
        ["git", "-C", str(repo), "apply", "--check", "--"],
        input=patch, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if result.returncode:
        raise FactoryError(f"{task_id}: solution patch does not apply: {result.stderr.strip()}")


def write_task(output: Path, base: str, task: dict[str, Any], repo: Path) -> Path:
    task_dir = output / task["id"]
    task_dir.mkdir(parents=True, exist_ok=False)
    try:
        check_patch(repo, base, task["patch"], task["id"])
        (task_dir / "instruction.md").write_text(task["instruction"].rstrip() + "\n", encoding="utf-8")
        solution = task_dir / "solution"
        solution.mkdir()
        (solution / "solution.patch").write_text(task["patch"].rstrip() + "\n", encoding="utf-8")
        (solution / "solve.sh").write_text(
            "#!/bin/bash\nset -euo pipefail\ncd /app\ngit apply --check /solution/solution.patch\ngit apply /solution/solution.patch\n",
            encoding="utf-8",
        )
        for name, content in task["files"].items():
            destination = task_dir / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")
        test_script = task_dir / "tests/test.sh"
        test_script.chmod(0o755)
        (task_dir / "environment").mkdir()
        (task_dir / "environment/Dockerfile").write_text(
            task["dockerfile"].rstrip() + "\n", encoding="utf-8"
        )
        toml = (
            'schema_version = "1.1"\n\n'
            '[task]\n'
            f'name = "vaimanika1122/jsoncpp-{task["id"]}"\n'
            f'description = "{task["title"].replace(chr(34), chr(39))}"\n'
            'authors = [{ name = "Task Factory" }]\n'
            'keywords = ["cpp", "jsoncpp", "feature-development"]\n\n'
            '[metadata]\n'
            'category = "feature_request"\n'
            'language = "cpp"\n'
            'repository_url = "https://github.com/open-source-parsers/jsoncpp"\n'
            f'base_commit = "{base}"\n'
            'license = "MIT"\n\n'
            '[environment]\nnetwork_mode = "public"\nbuild_timeout_sec = 1200.0\n'
            '[agent]\ntimeout_sec = 900.0\nnetwork_mode = "no-network"\n'
            '[verifier]\ntimeout_sec = 900.0\nnetwork_mode = "no-network"\n'
        )
        (task_dir / "task.toml").write_text(toml, encoding="utf-8")
        (solution / "solve.sh").chmod(0o755)
        return task_dir
    except Exception:
        shutil.rmtree(task_dir, ignore_errors=True)
        raise


def generate(repo: Path, manifest_path: Path, output: Path) -> list[Path]:
    repo = repo.resolve()
    if not (repo / ".git").exists():
        raise FactoryError(f"{repo} is not a Git checkout")
    base, tasks = validate_manifest(load_manifest(manifest_path), repo)
    if git(repo, "rev-parse", "HEAD") != base:
        raise FactoryError(f"checkout HEAD must equal base_commit {base}")
    if output.exists() and any(output.iterdir()):
        raise FactoryError(f"output directory is not empty: {output}")
    output.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    try:
        for task in tasks:
            written.append(write_task(output, base, task, repo))
    except Exception:
        for path in written:
            shutil.rmtree(path, ignore_errors=True)
        raise
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    command = sub.add_parser("generate", help="generate exactly five Harbor task packages")
    command.add_argument("--repo", type=Path, required=True)
    command.add_argument("--manifest", type=Path, required=True)
    command.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = generate(args.repo, args.manifest, args.output)
    except (FactoryError, OSError) as exc:
        print(f"task-factory: error: {exc}", file=sys.stderr)
        return 2
    print(f"Generated {len(result)} Harbor task packages:")
    for path in result:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
