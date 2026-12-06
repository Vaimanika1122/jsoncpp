#!/usr/bin/env python3
"""Check package completeness, pinned baseline and reference patch applicability."""
import argparse,json,subprocess,tomllib
from pathlib import Path
EXPECTED={"array-filter-utility","flatten-nested-object","json-path-lookup","object-diff-utility","recursive-object-merge"}
REQUIRED=("instruction.md","task.toml","environment/Dockerfile","solution/solution.patch","solution/solve.sh","tests/test.sh","tests/test_feature.cpp","tests/test_regression.cpp","tests/fail_to_pass.json","tests/pass_to_pass.json")
def run(cmd,cwd):
 r=subprocess.run(cmd,cwd=cwd,text=True,capture_output=True)
 if r.returncode:raise SystemExit(r.stdout+"\n"+r.stderr)
 return r.stdout.strip()
def main():
 p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--tasks-dir",type=Path,default=Path("task_factory/tasks"));a=p.parse_args();repo=a.repo.resolve();td=a.tasks_dir.resolve();head=run(["git","rev-parse","HEAD"],repo);folders=sorted(x for x in td.iterdir() if x.is_dir())
 if {x.name for x in folders}!=EXPECTED:raise SystemExit("task set must contain exactly five expected packages")
 bases=set()
 for d in folders:
  for f in REQUIRED:
   if not (d/f).is_file():raise SystemExit(f"{d.name}: missing {f}")
  base=tomllib.loads((d/"task.toml").read_text())["metadata"]["base_commit"];bases.add(base)
  if base!=head:raise SystemExit(f"{d.name}: base commit mismatch")
  for f in ("tests/test.sh","solution/solve.sh"):
   if not (d/f).stat().st_mode&0o111:raise SystemExit(f"{d.name}: {f} not executable")
  for f in ("tests/fail_to_pass.json","tests/pass_to_pass.json"):
   v=json.loads((d/f).read_text())
   if not isinstance(v,list) or not v or not all(isinstance(x,str) for x in v):raise SystemExit(f"{d.name}: invalid {f}")
  patch=(d/"solution/solution.patch").read_text();r=subprocess.run(["git","apply","--check","--"],cwd=repo,input=patch,text=True,capture_output=True)
  if r.returncode:raise SystemExit(f"{d.name}: patch does not apply: {r.stderr}")
  if base not in (d/"environment/Dockerfile").read_text():raise SystemExit(f"{d.name}: Dockerfile not pinned")
  print("PASS",d.name)
 if len(bases)!=1:raise SystemExit("packages must share one base commit")
 print("PASS all packages against clean baseline",head)
if __name__=="__main__":main()
