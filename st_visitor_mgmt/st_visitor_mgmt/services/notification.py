import frappe
from frappe.utils import now_datetime


def _recipient(rule, visit):
	if rule.recipient_type == "Configured Recipient":
		return rule.configured_recipient
	if rule.recipient_type == "Host":
		return visit.host_email
	if rule.recipient_type == "Host Manager":
		manager = frappe.db.get_value("Employee", visit.host_employee, "reports_to")
		return frappe.db.get_value("Employee", manager, "company_email") if manager else None
	if rule.recipient_type == "Visitor":
		return frappe.db.get_value("Visitor Identity", visit.visitor_identity, "email")
	return None


def dispatch(event, visit_name):
	"""Queue/log notifications. Email uses Frappe; other channels remain safely unconfigured until adapters are supplied."""
	visit = frappe.get_doc("Visit", visit_name)
	rules = frappe.get_all("Visitor Notification Rule", filters={"enabled": 1, "event": event}, pluck="name", order_by="priority asc")
	for rule_name in rules:
		rule = frappe.get_doc("Visitor Notification Rule", rule_name)
		if any(rule.get(field) and rule.get(field) != value for field, value in (("visitor_location", visit.visitor_location), ("visitor_category", visit.visitor_category), ("visit_purpose", visit.visit_purpose))):
			continue
		recipient = _recipient(rule, visit)
		if not recipient:
			continue
		log = frappe.get_doc({"doctype": "Visitor Notification Log", "event": event, "visit": visit.name, "channel": rule.channel, "recipient": recipient, "template": rule.template})
		log.insert(ignore_permissions=True)
		_send(log, visit)


def _send(log, visit):
	template = frappe.get_doc("Visitor Notification Template", log.template)
	if log.channel != "Email":
		log.update({"status": "Skipped", "failure_reason": f"{log.channel} provider is not configured."})
		log.save(ignore_permissions=True)
		return
	account = frappe.db.get_value("Email Account", {"default_outgoing": 1, "enable_outgoing": 1}, "name")
	if not account:
		log.update({"status": "Queued", "failure_reason": "Default outgoing Email Account is not configured."})
		log.save(ignore_permissions=True)
		return
	try:
		visitor_doc = frappe.get_doc("Visitor Identity", visit.visitor_identity) if visit.visitor_identity else None
		context = {
			"visit": visit.as_dict(),
			"visitor": visitor_doc.as_dict() if visitor_doc else {},
		}
		frappe.sendmail(
			recipients=[log.recipient],
			subject=frappe.render_template(template.subject or "Visitor Update", context),
			message=frappe.render_template(template.message, context),
			now=False,
		)
		log.update({"status": "Submitted", "provider": "Frappe Email", "attempt_count": log.attempt_count + 1, "last_attempt": now_datetime()})
	except Exception:
		log.update({"status": "Failed", "attempt_count": log.attempt_count + 1, "last_attempt": now_datetime(), "failure_reason": "Email submission failed. See Error Log."})
		frappe.log_error(frappe.get_traceback(), "Visitor notification submission failed")
	log.save(ignore_permissions=True)


def retry_queued_email_notifications():
	for name in frappe.get_all("Visitor Notification Log", filters={"channel": "Email", "status": "Queued"}, pluck="name", limit_page_length=100):
		log = frappe.get_doc("Visitor Notification Log", name)
		if log.attempt_count >= 3 or not log.visit:
			continue
		_send(log, frappe.get_doc("Visit", log.visit))