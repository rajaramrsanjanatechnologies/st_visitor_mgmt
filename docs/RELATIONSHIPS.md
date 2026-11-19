# Relationships

- Visitor links to Employee host, Contact, Address, Customer, Category, Purpose, Location and entry/exit Gate.
- Visitor Invitation creates or references one Visitor and can issue one Visitor Pass.
- Visitor Pass carries an opaque token only; it links to a Visitor and a permitted location.
- Visitor Checkpoint Log is append-only and links to Visitor, Gate and operator.
- Visitor Incident links to Visitor, Location and reporting security user.
- Visitor Blacklist is checked server-side before check-in or pass validation.

All links are validated server-side. Company/branch restrictions will be enforced in permission query hooks when branch assignment is introduced.
