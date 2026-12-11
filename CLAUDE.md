# Civilization Simulator (CCS)

Civilization Consciousness Simulator. Currently only governance and verification scaffolding:
no `project.godot`, no game code, no engine version locked (Godot 4.x is the intended family).
Read `AGENTS.md` first; it is the authoritative rule set for this repo.

## Layout
- `AGENTS.md` repository rules and source-of-truth hierarchy.
- `docs/` workflow, architecture status, CI baseline, telemetry policy, design handoff, `DECISIONS/` (ADRs).
- `scripts/verify_repository.py` checks required files and README links.
- `.github/workflows/repository-validation.yml` runs that script on push/PR to `main`.

## Run / test
Nothing to run yet. The only check:
```
python3 scripts/verify_repository.py
```

## Rules that bite
- Work maps to a Linear issue; one branch per issue (`<issue-id>-<short-description>`),
  issue id in commit messages.
- Do not add a playable project, simulation code, dependencies, assets or data schemas until
  a spec and task authorization call for them.
- No telemetry, secrets or analytics. Do not change repo settings or branch protection.
- Never invent requirements; record assumptions. Passing CI is not scientific or product validity.
- Keep proposed, implemented, tested, validated and owner-accepted as separate states.
- Update `scripts/verify_repository.py` REQUIRED list if you add or move required docs.
