import frappe
from frappe.utils import add_days, getdate


def get_active_policy():
	"""Return the current visitor policy, preferring the most recently effective policy."""
	today = getdate()
	policies = frappe.get_all(
		"Visitor Policy",
		filters={"is_active": 1},
		fields=["name", "version", "effective_from"],
		order_by="effective_from desc, modified desc",
	)
	return next((policy for policy in policies if not policy.effective_from or policy.effective_from <= today), None)


def record_policy_acceptance(visit):
	if not visit.policy_accepted:
		return None
	if frappe.db.exists("Visitor Policy Acceptance", {"visit": visit.name}):
		return None
	policy = get_active_policy()
	if not policy:
		frappe.throw("Visitor policy consent is required, but no active Visitor Policy is configured.")
	return frappe.get_doc({
		"doctype": "Visitor Policy Acceptance",
		"visit": visit.name,
		"visitor_identity": visit.visitor_identity,
		"visitor_policy": policy.name,
		"policy_version": policy.version,
		"accepted_on": frappe.utils.now_datetime(),
		"accepted_by": frappe.session.user,
		"acceptance_method": "Desk",
	}).insert(ignore_permissions=True)


def anonymize_expired_identities():
	"""Anonymize completed visitor identities only when the opt-in retention job is enabled."""
	settings = frappe.get_single("Visitor Settings")
	if not settings.enable_retention_job or not settings.retention_days:
		return 0
	cutoff = add_days(getdate(), -settings.retention_days)
	candidates = frappe.db.sql(
		"""
		SELECT vi.name
		FROM `tabVisitor Identity` vi
		INNER JOIN `tabVisit` v ON v.visitor_identity = vi.name
		WHERE vi.privacy_status = 'Active'
		GROUP BY vi.name
		HAVING MAX(COALESCE(v.actual_departure, v.modified)) < %(cutoff)s
		   AND SUM(v.visit_status IN ('Checked In', 'Pending Approval', 'Approved', 'Draft')) = 0
		""",
		{"cutoff": cutoff},
		as_dict=True,
	)
	for row in candidates:
		frappe.db.set_value(
			"Visitor Identity",
			row.name,
			{
				"visitor_name": "Retained Visitor",
				"contact_number": None,
				"email": None,
				"company": None,
				"visitor_photo": None,
				"normalized_mobile": None,
				"normalized_email": None,
				"privacy_status": "Anonymized",
				"is_active": 0,
			},
			update_modified=False,
		)
	frappe.db.commit()
	return len(candidates)
