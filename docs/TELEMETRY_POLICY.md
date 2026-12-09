# Privacy-First Telemetry Policy

**Status:** Adopted as the default ecosystem baseline on 2026-12-09.  
**Default:** No product telemetry is collected until a product-specific purpose, owner, event taxonomy, and authorization are recorded.

## Product isolation

- Select a separate PostHog project for each actively authorized product when analytics are justified.
- Do not combine unrelated products or development environments into one analytics project merely for convenience.
- Development, test, staging, and production data must be distinguishable; prefer separate projects or clearly governed environment properties.
- A project is not created or switched to solely because the PostHog connector is available.

## Data minimization

Every proposed event must document:

- product decision or operational purpose it supports;
- event name, trigger, and lifecycle point;
- properties and why each is necessary;
- whether the data can identify or single out a person/device;
- consent and opt-out behavior;
- retention period and access roles;
- test strategy and deletion/correction path.

Collect the least data needed to answer a defined question. Avoid free-text capture and do not collect credentials, secrets, direct personal identifiers, precise location, or sensitive personal data. Do not add user/person identity stitching by default.

## Disabled by default

Unless a separate product-specific decision authorizes them:

- SDK installation and event capture are disabled.
- Automatic event capture is disabled.
- Session replay, screen capture, heatmaps, and autocapture are disabled.
- User/person identification and cross-device stitching are disabled.
- Warehouse connections, imports, surveys, feature flags, and experiments are not enabled.
- AI traces and prompt/response payloads are not collected.
- Error telemetry must redact secrets and personal data before any future enablement.

## Simulation integrity

Telemetry must not alter simulation state, random-number streams, scheduling, deterministic replay, save files, or gameplay outcomes. Instrumentation is observational and must be isolated from authoritative simulation logic.

## Consent, access, and retention

Before collection begins, the product owner must approve a purpose-specific consent model, applicable legal/privacy requirements, retention schedule, access roles, and deletion process. Use least-privilege access. Do not assume that pseudonymization makes sensitive data harmless.

## CCS-specific status

No CCS PostHog project has been selected or created. No SDK, events, session replay, user identification, data warehouse, or analytics dashboard has been enabled. A CCS-specific event taxonomy is deferred until product requirements identify concrete decisions that analytics must support and the owner approves collection.
