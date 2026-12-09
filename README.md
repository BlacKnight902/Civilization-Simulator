# Civilization Simulator

Civilization Simulator (CCS) is the repository for the Civilization Consciousness Simulator project.

The project is intended to explore scientifically grounded civilization and ecosystem simulation. Its detailed product scope, architecture, requirements, and acceptance criteria are maintained in the project's approved source documents and linked engineering records.

## Repository status

The repository bootstrap is complete: engineering governance and repository-scaffolding verification are in place. This is not a playable build and does not constitute acceptance of any simulation architecture.

- Engine/runtime: Godot 4.x is the intended development environment; the exact project baseline will be recorded when the project specification and runtime configuration are established.
- Primary source of truth for work tracking: [Linear Development Ecosystem Implementation](https://linear.app/delroys-workspace/project/development-ecosystem-implementation-faafb9dd3ce4).
- Repository instructions: [AGENTS.md](AGENTS.md).
- Engineering workflow: [docs/DEVELOPMENT_WORKFLOW.md](docs/DEVELOPMENT_WORKFLOW.md).
- Architecture boundary: [docs/ARCHITECTURE_STATUS.md](docs/ARCHITECTURE_STATUS.md).

## Verification

The [Repository validation workflow](.github/workflows/repository-validation.yml) checks required governance files and README relative links. It does not validate a Godot project, simulation behavior, scientific validity, or product readiness.

Run locally with Python 3.11 or later:

```sh
python scripts/verify_repository.py
```

## Getting started

The Godot project runtime and playable application are not initialized yet. Do not attempt to open this repository as a complete Godot project until a `project.godot` file and the approved runtime baseline have been added.

See [AGENTS.md](AGENTS.md) before making changes.
