# Civilization Simulator

Civilization Simulator (CCS) is the repository for the Civilization Consciousness Simulator project.

The project is intended to explore scientifically grounded civilization and ecosystem simulation. Its detailed product scope, architecture, requirements, and acceptance criteria are maintained in the project's approved source documents and linked engineering records.

## Repository status

This repository is being initialized with engineering governance and verification scaffolding. The initial bootstrap does not constitute a playable build or acceptance of any simulation architecture.

- Engine/runtime: Godot 4.x is the intended development environment; the exact project baseline will be recorded when the project specification and runtime configuration are established.
- Primary source of truth for work tracking: [Linear Development Ecosystem Implementation](https://linear.app/delroys-workspace/project/development-ecosystem-implementation-faafb9dd3ce4).
- Repository instructions: [AGENTS.md](AGENTS.md).
- Engineering workflow: [docs/DEVELOPMENT_WORKFLOW.md](docs/DEVELOPMENT_WORKFLOW.md).

## Development principles

- Preserve reproducibility, deterministic test evidence where applicable, and explicit uncertainty.
- Keep simulation architecture, implementation readiness, test completion, architectural validation, and owner acceptance distinct.
- Use one primary implementer per task/branch and link work to its Linear issue.
- Do not treat a passing CI workflow as proof of scientific validity or product readiness.

## Getting started

The project runtime and playable application are not initialized yet. Do not attempt to open this repository as a complete Godot project until a `project.godot` file and the approved runtime baseline have been added.

See [AGENTS.md](AGENTS.md) before making changes.
