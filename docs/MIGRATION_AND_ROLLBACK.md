# Legacy Migration and Rollback

## Status

No legacy Visitor data has been converted automatically. A full local backup was created before schema changes on 18 November 2026.

## Dry run

An authorized System Manager can call `preview_legacy_migration` from the migration service. It reports one of three actions for every legacy Visitor record:

- `reuse`: one unambiguous Visitor Identity match.
- `create`: no match; a new identity may be created.
- `manual_review`: multiple matches; no automatic conversion.

## Conversion

`migrate_legacy_visitors` is idempotent by the `legacy_visitor` link on Visit. Its default mode is dry-run. Run the conversion only on a staging copy first and reconcile record counts, attachments and manually reviewed matches.

## Rollback

Do not use destructive SQL. Restore the site from its verified Frappe backup if a staging or approved production migration must be rolled back. The legacy Visitor records are retained unchanged, so they remain operational during the migration window.
