# Production Readiness

## Implemented

- ERPNext/Frappe v16 native data model and Desk workspace.
- Role-based permissions for reception, security, management and auditors.
- Server-side validation for blacklist, expiry, pass validity and gate capability.
- Opaque random pass tokens; no phone, identity number or Aadhaar data is exposed in a token.
- Append-only checkpoint records, audit history on security-sensitive DocTypes and standard Frappe communications/attachments.
- Non-blocking email behavior: a missing email account does not prevent check-in.
- Permanent Visitor Identity records separate from visit transactions, with a non-destructive legacy Visitor migration preview.
- Configurable sequential or parallel approval rules, host-manager and role approvers, and approval audit records.
- Configurable email, WhatsApp and SMS notification rules with delivery-attempt logs. Unsupported channels are logged as skipped; delivery is never falsely reported.
- Active visitor reports for security and emergency evacuation.
- Versioned visitor policy acceptance records and an opt-in, conservative identity-anonymization job.

## Administrator configuration required before go-live

1. Configure the default outgoing Email Account and send a test message.
2. Create the company locations and gates, then assign user roles.
3. Set Visitor Settings, management alert address and policy/photo requirements.
4. Configure a compliant WhatsApp or SMS provider if automatic delivery is required. `wa.me` is intentionally an assisted action and is not a delivery confirmation.
5. Create and activate a Visitor Policy before enabling `Require Policy Consent`.
6. Leave identity anonymization disabled until legal/compliance approves the retention interval and backup/restore test.
7. Perform a site backup and UAT of every gate/location before operating live.

## Deliberate external prerequisites

- Automatic email needs a verified, enabled default outgoing Email Account in ERPNext.
- Automatic WhatsApp and SMS need a provider account, credentials and verified sender. A free `wa.me` link is an assisted handoff only; it cannot confirm delivery or run unattended.
- Public self-registration is intentionally not exposed without a signed-invitation, rate-limiting and anti-abuse design. Use the Receptionist Desk flow until that release is approved.
- Location-level access is configured through standard Frappe User Permissions after locations and employees are created.
