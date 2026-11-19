import frappe
from frappe.utils import getdate, now_datetime


def get_matching_rule(visit):
	"""Choose the first matching enabled rule by priority then name."""
	today = getdate()
	rules = frappe.get_all(
		"Visitor Approval Rule",
		filters={"enabled": 1},
		fields=["name", "priority", "visitor_location", "visitor_category", "visit_purpose", "host_employee", "host_department", "effective_from", "effective_to"],
		order_by="priority asc, name asc",
	)
	for rule in rules:
		if rule.effective_from and rule.effective_from > today:
			continue
		if rule.effective_to and rule.effective_to < today:
			continue
		if any(rule.get(field) and rule.get(field) != value for field, value in (
			("visitor_location", visit.visitor_location), ("visitor_category", visit.visitor_category),
			("visit_purpose", visit.visit_purpose), ("host_employee", visit.host_employee),
			("host_department", visit.host_department),
		)):
			continue
		return frappe.get_doc("Visitor Approval Rule", rule.name)
	return None


def _resolve_approver(step, visit):
	if step.approver_type == "Specific User":
		return step.approver_user, None
	if step.approver_type == "Role":
		return None, step.approver_role
	if step.approver_type == "Host Manager":
		manager = frappe.db.get_value("Employee", visit.host_employee, "reports_to")
		return (frappe.db.get_value("Employee", manager, "user_id"), None) if manager else (None, None)
	return None, None


@frappe.whitelist()
def submit_for_approval(visit_name):
	visit = frappe.get_doc("Visit", visit_name)
	visit.check_permission("write")
	if frappe.db.exists("Visitor Approval", {"visit": visit.name}):
		return {"rule": visit.approval_rule, "created": False}
	rule = get_matching_rule(visit)
	if not rule:
		visit.approval_status = "Not Required"
		visit.visit_status = "Approved"
		visit.save()
		from st_visitor_mgmt.st_visitor_mgmt.services.notification import dispatch

		dispatch("Visit Approved", visit.name)
		return {"rule": None, "created": False}
	steps = sorted(rule.steps, key=lambda row: row.sequence)
	for index, step in enumerate(steps):
		approver_user, approver_role = _resolve_approver(step, visit)
		if not approver_user and not approver_role:
			if step.required:
				frappe.throw(f"Approval step '{step.step_name}' has no resolvable approver.")
			continue
		frappe.get_doc({
			"doctype": "Visitor Approval", "visit": visit.name, "approval_rule": rule.name,
			"sequence": step.sequence, "step_name": step.step_name, "approver_type": step.approver_type,
			"approver_user": approver_user, "approver_role": approver_role,
			"allow_self_approval": step.allow_self_approval,
			"status": "Pending" if rule.approval_strategy == "Parallel" or index == 0 else "Waiting",
		}).insert(ignore_permissions=True)
	visit.approval_rule = rule.name
	visit.approval_status = "Pending"
	visit.visit_status = "Pending Approval"
	visit.save()
	from st_visitor_mgmt.st_visitor_mgmt.services.notification import dispatch

	dispatch("Approval Requested", visit.name)
	return {"rule": rule.name, "created": True}


def _can_decide(approval):
	roles = frappe.get_roles()
	return "System Manager" in roles or "Visitor Administrator" in roles or approval.approver_user == frappe.session.user or (approval.approver_role and approval.approver_role in roles)


@frappe.whitelist()
def decide(approval_name, decision, comments=None):
	if decision not in ("Approved", "Rejected"):
		frappe.throw("Decision must be Approved or Rejected.")
	approval = frappe.get_doc("Visitor Approval", approval_name)
	visit = frappe.get_doc("Visit", approval.visit)
	if approval.status != "Pending":
		frappe.throw("Only pending approvals can be decided.")
	if not _can_decide(approval):
		frappe.throw("You are not authorized to decide this approval.", frappe.PermissionError)
	host_user = frappe.db.get_value("Employee", visit.host_employee, "user_id")
	if host_user and host_user == frappe.session.user and not approval.allow_self_approval:
		frappe.throw("Host self-approval is not allowed for this step.")
	approval.update({"status": decision, "decision_by": frappe.session.user, "decision_on": now_datetime(), "comments": comments})
	approval.save(ignore_permissions=True)
	if decision == "Rejected":
		visit.update({"approval_status": "Rejected", "visit_status": "Rejected"})
		visit.save()
		from st_visitor_mgmt.st_visitor_mgmt.services.notification import dispatch

		dispatch("Visit Rejected", visit.name)
		return {"visit": visit.name, "status": "Rejected"}
	remaining = frappe.get_all("Visitor Approval", filters={"visit": visit.name, "status": ["in", ["Pending", "Waiting"]]}, fields=["name", "status"], order_by="sequence asc")
	if not remaining:
		visit.update({"approval_status": "Approved", "visit_status": "Approved"})
		visit.save()
		from st_visitor_mgmt.st_visitor_mgmt.services.notification import dispatch

		dispatch("Visit Approved", visit.name)
		return {"visit": visit.name, "status": "Approved"}
	if frappe.db.get_value("Visitor Approval Rule", approval.approval_rule, "approval_strategy") == "Sequential" and remaining[0].status == "Waiting":
		frappe.db.set_value("Visitor Approval", remaining[0].name, "status", "Pending")
	return {"visit": visit.name, "status": "Pending"}
