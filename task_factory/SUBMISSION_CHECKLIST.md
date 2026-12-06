# Submission checklist

- [x] Five Harbor task packages
- [x] Factory generator and manifest exporter
- [x] Clean-checkout package and patch verifier
- [x] Harbor NOP/Oracle validation workflow
- [x] Technical overview, validation guide and task-quality review
- [x] Walkthrough storyboard/script

## Validation record

[Harbor task validation run](https://github.com/Vaimanika1122/jsoncpp/actions/runs/47683085134) — 10/10 jobs succeeded (five NOP and five Oracle) on commit `485c56e5ed499083dc40803de6591069f6db4631`.

## Reproduce the factory

```bash
python3 task_factory/export_manifest.py --tasks-dir task_factory/tasks --output /tmp/jsoncpp-tasks.json
git clone --filter=blob:none --no-checkout https://github.com/open-source-parsers/jsoncpp.git /tmp/jsoncpp-base
git -C /tmp/jsoncpp-base checkout --detach 93acc7b155048f1a66c43235cc205519f1e7a6ea
python3 task_factory/factory.py generate --repo /tmp/jsoncpp-base --manifest /tmp/jsoncpp-tasks.json --output /tmp/generated-harbor-tasks
python3 task_factory/verify_packages.py --repo /tmp/jsoncpp-base --tasks-dir /tmp/generated-harbor-tasks
```

## Human-required item

- [ ] Record and upload a real 3–5 minute screen capture showing factory generation, clean-checkout verification and Harbor results. The storyboard is not a video; a team member must capture the actual screen and upload MP4/WebM to the submission portal.
