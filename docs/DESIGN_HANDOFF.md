# Design-to-Engineering Handoff

**Status:** Adopted workflow convention for the development ecosystem, 2026-12-09.  
**Figma access:** Connected account is authenticated but reports a View seat. The account role being admin does not override the effective seat capability. Authoring has not been verified and is treated as unavailable.

## When a Figma artifact is appropriate

Use Figma for interface layouts, visual systems, interaction flows, presentation states, diagrams, and design assets where visual collaboration adds value.

Do not require Figma for simulation domain models, scientific assumptions, persistence contracts, deterministic algorithms, or backend architecture. Those belong in versioned specifications, ADRs, and code-level documentation.

## Handoff requirements

A Linear issue that depends on a Figma artifact should include:

- Figma file URL and exact page/frame/node link.
- Source revision or last-updated context where available.
- Target platform, viewport, and relevant device assumptions.
- Required states, interactions, transitions, and error/empty/loading cases.
- Design tokens, typography, spacing, assets, and component references.
- Accessibility requirements and keyboard/focus behavior.
- Responsive behavior and scaling assumptions.
- Open questions, known compromises, and items intentionally left to implementation judgment.

The implementation PR links both the Linear issue and the relevant Figma node. If a design changes after implementation starts, record the changed source and assess impact before silently changing implementation.

## Review and acceptance

- Design review checks visual/interaction fidelity and consistency.
- Engineering review checks implementation correctness, maintainability, and tests.
- Neither review alone constitutes product-owner acceptance.
- Design and implementation may be validated independently; record unresolved differences explicitly.

## Current capability and blocker

The connected Figma account reports a View seat. No new file or shared design artifact was created, and no existing file was modified. Authoring requires an effective Figma seat/permission that permits creation or editing. Do not bypass this constraint or alter team sharing/permissions as part of ordinary project work.
