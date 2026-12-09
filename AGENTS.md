# Repository Instructions

## Project identity and authority

This repository is for Civilization Consciousness Simulator (CCS), also referred to by the repository name Civilization-Simulator.

The repository bootstrap establishes engineering governance and verification scaffolding. It does not establish or accept gameplay architecture, simulation mechanics, scientific models, or release scope.

## Source-of-truth hierarchy

1. Explicit user decisions and current project authorization.
2. Approved, versioned CCS specifications and architecture decision records.
3. Linear issues for execution scope, dependencies, and status.
4. Repository code and tests as implementation evidence.
5. Agent proposals and derived notes, which are not decisions unless adopted.

When sources conflict, stop the affected change, document the conflict, and continue independent work.

## Required work discipline

- Every substantive change must map to a Linear issue.
- Use one primary implementer per task and branch.
- Keep changes small, reviewable, and independently verifiable.
- Link branches and pull requests to their Linear issues.
- Record exact commands, runtime versions, configurations, and evidence.
- Distinguish proposed, decided, authorized, implemented, tested, architecturally validated, and owner-accepted states.
- Test completion is not architectural validation or owner acceptance.
- Never invent missing requirements. Record assumptions and unresolved questions.

## Engineering constraints

- Godot 4.x is the intended engine family, but no exact engine version is locked by this bootstrap.
- Do not add a playable project, simulation code, dependencies, assets, or data schemas until the relevant CCS specification and task authorization identify them.
- Prefer reproducible tests and deterministic evidence where applicable.
- Keep the initial CI workflow limited to repository scaffolding checks until a runnable project and approved test commands exist.
- Do not add telemetry, secrets, credentials, or user-identifying analytics.
- Do not modify repository settings, branch protections, app permissions, or unrelated repositories under routine issue work.

## Before changing files

1. Read this file and the linked source requirement/ADR.
2. Inspect the current branch and working tree.
3. Confirm the Linear issue's scope and acceptance criteria.
4. Identify the smallest change that satisfies the issue.
5. Add or update tests appropriate to the changed behavior.
6. Run checks locally where possible and record limitations.
7. Summarize changed files, commit/PR, test results, and remaining uncertainty.

## Review and acceptance

A reviewer checks correctness, scope, regressions, and evidence. A merge or passing CI result does not constitute CCS milestone acceptance. Final acceptance remains with the designated project owner.
