# Visitor Operations

## Simple daily flow

1. Reception creates or selects a **Visitor Identity**, then creates a **Visit**.
2. The host, location, purpose and expected time are recorded. Submit for approval when a matching approval rule exists.
3. Security uses **Check In** after verifying the policy requirement and identity evidence. A policy acceptance audit record is created when consent is required.
4. Security issues or scans a pass where the location operates passes, prints the legacy thermal slip when needed, and records the visitor exit with **Check Out**.
5. Security monitors **Visitors Currently Inside**. During an incident, use **Emergency Evacuation List** as the operational roll-call list.

## Administration

- **Visitor Settings**: company, overdue thresholds, photo/policy requirements, management alert address and the opt-in retention switch.
- **Approval Rules**: use narrow rules first; lower priority number wins. Test a sample visit before activating a rule.
- **Notification Templates and Rules**: start with one email rule per event. Review Notification Log before enabling additional channels.
- **Locations and Gates**: create the site hierarchy before granting security user access. Apply standard Frappe User Permissions to limit an operator to their assigned location when required.
- **Policies**: publish the versioned policy first, then enable mandatory consent.

## Incident and emergency controls

- Record security issues in **Visitor Incident**; do not put security-sensitive details in general remarks.
- Blacklist actions are server-validated during gate operations.
- Review every open incident and every visitor still inside at shift handover.

## Privacy controls

- Do not store Aadhaar numbers or other full government identity numbers in Visitor Identity. Use only a masked reference.
- `Enable Identity Anonymization` is disabled by default. When enabled, the daily task anonymizes only completed, inactive visitor identities past the configured retention window. It retains the visit record for audit continuity.
- Back up and test restoration before enabling retention automation.
