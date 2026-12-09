# ADR-0001: Repository Bootstrap Boundary

- **Status:** Adopted for the repository bootstrap on 2026-12-09.
- **Decision owner:** Project owner.
- **Scope:** Repository governance and verification scaffolding only.

## Context

The repository was created empty. The connected development ecosystem requires durable instructions, issue traceability, and a minimal CI baseline before product implementation begins.

## Decision

Initialize only the following infrastructure:

- repository README and agent instructions;
- development workflow and architecture-status documentation;
- Godot/editor-oriented ignore rules;
- a dependency-free repository structure verifier;
- a GitHub Actions workflow that runs that verifier.

Do not create `project.godot`, gameplay or simulation source, assets, dependencies, scientific models, telemetry, or release configuration as part of this bootstrap.

## Rationale

This creates an auditable and testable engineering foundation without pretending that missing product specifications have been resolved.

## Consequences

- The repository is initialized and can host scoped engineering work.
- CI can validate the governance scaffold.
- A later authorized task must establish the actual Godot runtime and product architecture.
- This ADR does not accept CCS architecture, M0, or a release.
