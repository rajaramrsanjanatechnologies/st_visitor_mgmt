# Release 1 Implementation Plan

1. Preserve and harden the legacy Visitor workflow; remove hardcoded organization configuration.
2. Complete configuration, location/gate, security and notification foundations.
3. Build the permanent identity plus `Visit` transaction schema in a migration-safe module.
4. Add identity matching, approval rules, policy acceptance, passes and secure notification adapters.
5. Add protected public registration, kiosk and scanner interfaces.
6. Add branch permissions, reports, retention, tests and staging migration tooling.

The identity-model migration is intentionally gated by the audit conditions in `REPOSITORY_AUDIT.md`.
