# Repository Audit - 18 November 2026

## Environment

- Frappe: 16.33.1
- ERPNext: 16.32.3
- App: `st_visitor_mgmt` 0.0.1
- Development site: `visitor.localhost`
- Target: Frappe Cloud compatible custom app

## Existing state

The repository began as a generated Frappe app with one operational `Visitor` DocType. That DocType is a visit transaction: it holds arrival/exit times, host assignment, purpose, photo, notification flags and a thermal slip. It is already installed on the development site and existing records must be retained.

The working tree contains uncommitted Visitor Management changes, including visitor workflow, notification behavior, roles, workspace, configuration masters and security records. These changes are preserved; no unrelated work was reverted.

## Risks and decisions

1. **Identity-model conflict:** the Release 1 specification requires `Visitor` to be the permanent identity master and `Visit` to be the transaction. The existing `Visitor` is already a transaction. Renaming or changing its meaning would risk live historical data and links.
2. **Safe strategy:** retain legacy `Visitor` as the compatibility transaction during this release; introduce a separate identity layer only through a staged, dry-run, reconciled migration approved after a backup and staging test.
3. **External delivery:** no default outgoing email account is configured. No provider credentials are available for WhatsApp or SMS. Code must fail safely and cannot claim live delivery.
4. **Testing:** Frappe tests are disabled on the active site. Test execution must occur on a disposable test site, not by enabling test mode on an operational site.

## Current implemented baseline

- Existing arrival/action/exit workflow, thermal slip and employee lookup.
- Native ERPNext connections, email retry behavior and assisted WhatsApp action.
- Category, purpose, location, gate, invitation, pass, blacklist, incident and checkpoint records.
- Roles, workspace and migration hooks.

## Migration gate

No semantic conversion of legacy Visitor records to a new identity/Visit schema will run until:

1. A backup is verified.
2. A disposable staging site runs the dry-run migration.
3. Identity-match exceptions and record counts are reconciled.
4. A cutover decision is approved.
