#!/usr/bin/env python3
"""Export checked-in Harbor tasks into a reproducible factory manifest."""
import argparse,json,tomllib
from pathlib import Path
ASSETS=("tests/fail_to_pass.json","tests/pass_to_pass.json","tests/test_feature.cpp","tests/test_regression.cpp","tests/test.sh")
def main():
 p=argparse.ArgumentParser();p.add_argument("--tasks-dir",type=Path,default=Path("task_factory/tasks"));p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 tasks=[];base=None
 for d in sorted(x for x in a.tasks_dir.iterdir() if x.is_dir()):
  m=tomllib.loads((d/"task.toml").read_text());b=m["metadata"]["base_commit"]
  if base is not None and b!=base:raise SystemExit("task base commits differ")
  base=b;tasks.append({"id":d.name,"title":m["task"]["description"],"instruction":(d/"instruction.md").read_text(),"patch":(d/"solution/solution.patch").read_text(),"dockerfile":(d/"environment/Dockerfile").read_text(),"files":{n:(d/n).read_text() for n in ASSETS}})
 if len(tasks)!=5:raise SystemExit(f"expected 5 task packages, found {len(tasks)}")
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps({"base_commit":base,"tasks":tasks},indent=2)+"\n");print(f"Exported {len(tasks)} tasks")
if __name__=="__main__":main()
