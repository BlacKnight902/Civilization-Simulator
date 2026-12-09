# Development Workflow

## Work lifecycle

Use the existing Linear team workflow:

- Backlog: known work not yet prepared.
- Todo: ready to be selected.
- In Progress: one primary implementer is actively working.
- Review: implementation is complete and awaiting review.
- Done: this issue's own acceptance criteria have been met.
- Blocked: use the available blocker mechanism and explain the dependency.

Do not mark a milestone, architecture gate, or release accepted merely because an issue is Done.

## Branches and commits

- Use one branch per issue: `<issue-id>-<short-description>`.
- Include the Linear issue identifier in commit messages, for example `feat: add deterministic tick scheduler (CCS-123)`.
- Keep unrelated work out of the branch.
- Prefer pull requests for changes that affect project architecture, runtime behavior, tests, CI, or shared documentation.
- Do not merge a PR solely because CI is green. Complete review and verify the issue's acceptance criteria.

## Pull request checklist

- [ ] Linked Linear issue and source specification/ADR.
- [ ] Scope and exclusions are respected.
- [ ] Tests and exact commands are recorded.
- [ ] Relevant checks pass, or failures are explained.
- [ ] No secrets, unrelated files, or unapproved dependencies.
- [ ] Documentation and decision records updated where necessary.
- [ ] Remaining uncertainty and limitations stated.

## Evidence

For each meaningful change, retain:

- repository and branch;
- commit and pull request links;
- engine/runtime and tool versions;
- exact test commands and results;
- deterministic seeds/configuration where relevant;
- CI run and artifact links;
- known failures and untested areas.

## Current bootstrap boundary

The repository currently contains engineering scaffolding only. The Godot project runtime, simulation architecture, product-specific test suite, and gameplay implementation are not established by this bootstrap. The initial CI job checks repository structure and selected documentation links only.
