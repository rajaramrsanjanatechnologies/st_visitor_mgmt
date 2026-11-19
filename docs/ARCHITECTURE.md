# ST Visitor Management Architecture

## Release 1 boundary

The existing `Visitor` DocType remains the live visit transaction for backwards compatibility. No historic entry is deleted or reinterpreted. New configuration and security records extend it, while the future `Visit` transaction is introduced only through a tested migration release.

## Components

- Native Frappe Desk: administration, reception and reporting.
- Visitor: current check-in/out transaction, host, photo, consent and notifications.
- Configuration: categories, purposes, locations, gates and policies.
- Security: blacklist, incidents, audit trail and controlled checkpoint operations.
- Integrations: ERPNext Employee, Company, Branch, Contact, Address and Customer.
- Services: server-side validation, notifications, overdue monitoring and QR validation. Browser buttons are never relied on for authorization.

## Data and privacy

Identity numbers are masked in screens and must not be put in QR payloads or notification text. QR passes use random revocable tokens. Sensitive documents are permission-protected and changes are tracked. Retention will be implemented as a scheduled, configurable policy after historical-data signoff.

## Deployment

The app is Frappe Cloud compatible: standard DocTypes, hooks, scheduler jobs, print formats and native Desk UI only. Outbound email requires a configured default outgoing Email Account. WhatsApp URL actions are operator-assisted; automatic delivery requires an approved provider adapter and delivery callbacks.
