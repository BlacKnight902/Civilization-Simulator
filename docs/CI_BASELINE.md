# Repository CI Baseline

**Workflow:** `.github/workflows/repository-validation.yml`  
**Verifier:** `scripts/verify_repository.py`  
**Runner:** GitHub-hosted Ubuntu  
**Python:** 3.11  
**Triggers:** pushes to `main`, pull requests targeting `main`, and manual workflow dispatch.

## Checks

The current verifier checks that the required governance and workflow files exist and that relative links in the README resolve inside the repository.

It intentionally has no third-party Python dependencies.

## What this proves

A passing run proves that the repository's bootstrap scaffold is present and that the checked README links resolve for the tested commit.

## What this does not prove

- The repository is a valid or runnable Godot project.
- Simulation code, scientific models, or game behavior are correct.
- Performance, determinism, save/load, or platform compatibility.
- Architecture completeness, milestone readiness, release readiness, or owner acceptance.

When the approved Godot project and product-specific test commands exist, extend CI in a separate scoped issue. Preserve a clear distinction between fast repository hygiene checks and engine/simulation verification.
