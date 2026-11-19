import frappe
from frappe.utils import getdate

from st_visitor_mgmt.st_visitor_mgmt.services.identity import find_matches, match_or_create


def _ensure_migration_permission():
	if "System Manager" not in frappe.get_roles():
		frappe.throw("Only a System Manager can run legacy migration tools.", frappe.PermissionError)


@frappe.whitelist()
def preview_legacy_migration(limit=100):
	"""Dry-run analysis only. No documents are created or changed."""
	_ensure_migration_permission()
	limit = min(max(int(limit), 1), 1000)
	rows = frappe.get_all(
		"Visitor",
		fields=["name", "visitor_name", "contact_number", "email", "company", "assigned_employee", "arrival_time", "exit_time", "status"],
		limit_page_length=limit,
	)
	preview = []
	for row in rows:
		matches = find_matches(row.contact_number, row.email)
		preview.append({
			"legacy_visitor": row.name,
			"visitor_name": row.visitor_name,
			"matching_identities": matches,
			"recommended_action": "reuse" if len(matches) == 1 else "create" if not matches else "manual_review",
		})
	return {"dry_run": True, "count": len(preview), "records": preview}


@frappe.whitelist()
def migrate_legacy_visitors(limit=100, dry_run=True):
	"""Idempotently convert legacy Visitor transactions after a reviewed dry-run."""
	_ensure_migration_permission()
	if frappe.utils.cint(dry_run):
		return preview_legacy_migration(limit)
	limit = min(max(int(limit), 1), 1000)
	rows = frappe.get_all(
		"Visitor",
		filters={"name": ["not in", frappe.get_all("Visit", pluck="legacy_visitor") or [""]]},
		fields=["name", "visitor_name", "contact_number", "email", "company", "assigned_employee", "arrival_time", "exit_time", "status", "purpose", "vehicle_no", "visitor_category", "visit_purpose", "visitor_location", "entry_gate", "exit_gate"],
		limit_page_length=limit,
	)
	created, review = [], []
	for row in rows:
		result = match_or_create(row.visitor_name, row.contact_number, row.email, row.company)
		if not result["identity"]:
			review.append(row.name)
			continue
		visit = frappe.get_doc({
			"doctype": "Visit", "visitor_identity": result["identity"], "legacy_visitor": row.name,
			"visit_date": getdate(row.arrival_time) if row.arrival_time else getdate(),
			"host_employee": row.assigned_employee, "visitor_category": row.visitor_category,
			"visit_purpose": row.visit_purpose, "visitor_location": row.visitor_location,
			"entry_gate": row.entry_gate, "exit_gate": row.exit_gate, "vehicle_no": row.vehicle_no,
			"actual_arrival": row.arrival_time, "actual_departure": row.exit_time,
			"visit_status": {"Arrived": "Checked In", "Action Taken": "Checked In", "Exited": "Checked Out"}.get(row.status, "Draft"),
			"remarks": row.purpose,
		})
		visit.insert()
		created.append(visit.name)
	return {"dry_run": False, "created": created, "manual_review": review}
