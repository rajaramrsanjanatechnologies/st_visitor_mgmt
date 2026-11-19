# DocType Catalog

| DocType | Purpose | Release |
|---|---|---|
| Visitor | Existing arrival/check-out transaction, retained for compatibility | Legacy/current |
| Visitor Identity | Permanent identity master for all newly designed Visit records | R1 compatibility layer |
| Visit | New transactional visit with historical host snapshots | R1 compatibility layer |
| Visitor Category | Configurable classification and approval requirement | R1 |
| Visit Purpose | Configurable reason for access | R1 |
| Visitor Location | Company/branch/factory/office location | R1 |
| Visitor Gate | Entry and exit checkpoint configuration | R1 |
| Visitor Blacklist | Controlled access restrictions | R1 |
| Visitor Incident | Security incident register linked to Visitor | R1 |
| Visitor Invitation | Pre-registration and self-service basis | R1 foundation |
| Visitor Pass | Revocable QR pass basis | R1 foundation |
| Visitor Checkpoint Log | Append-only gate events | R1 foundation |
| Visitor Approval Rule | Configurable approval routing | R2 |
| Visitor Notification Rule | Provider-backed notifications | R2 |
| Visitor Consent | Policy acceptance records | R2 |

The planned separate permanent identity `Visitor` plus transactional `Visit` model is an explicit migration release, not a destructive change to the current operational database.
