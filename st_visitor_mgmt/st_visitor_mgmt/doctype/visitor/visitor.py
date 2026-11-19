import hashlib

import frappe
from frappe.model.document import Document
from frappe.utils import add_to_date, format_datetime, get_datetime, get_url, now_datetime, today


class Visitor(Document):
	pass


def set_defaults(doc, method=None):
	if not doc.arrival_time:
		doc.arrival_time = now_datetime()
	if not doc.status:
		doc.status = "Arrived"
	if not doc.management_email and frappe.db.exists("DocType", "Visitor Settings"):
		doc.management_email = frappe.get_single_value("Visitor Settings", "management_email") or ""


def validate_visit(doc, method=None):
	set_defaults(doc)
	set_employee_details(doc)
	validate_blacklist(doc)
	settings = frappe.get_single("Visitor Settings")
	if settings.require_photo and not doc.visitor_photo:
		frappe.throw("Visitor Photo is required by Visitor Settings.")
	if settings.require_policy_consent and not doc.policy_consent:
		frappe.throw("Visitor policy consent is required by Visitor Settings.")
	if doc.status == "Exited" and not doc.exit_time:
		doc.exit_time = now_datetime()
	if doc.exit_time and doc.arrival_time and get_datetime(doc.exit_time) < get_datetime(doc.arrival_time):
		frappe.throw("Exit Time cannot be before Arrival Time.")


def validate_blacklist(doc):
	filters = {"is_active": 1}
	match_filters = []
	if doc.contact_number:
		match_filters.append(["contact_number", "=", doc.contact_number])
	if doc.email:
		match_filters.append(["email", "=", doc.email])
	if not match_filters:
		return
	blacklisted = frappe.get_all(
		"Visitor Blacklist",
		filters=filters,
		or_filters=match_filters,
		fields=["name", "visitor_name", "valid_from", "valid_upto"],
		limit_page_length=20,
	)
	for entry in blacklisted:
		valid_from = entry.valid_from
		valid_upto = entry.valid_upto
		if (not valid_from or valid_from <= frappe.utils.today()) and (not valid_upto or valid_upto >= frappe.utils.today()):
			frappe.throw(f"Visitor check-in is blocked by active security restriction {entry.name}.")


def set_employee_details(doc):
	if not doc.assigned_employee:
		return

	employee = frappe.db.get_value(
		"Employee",
		doc.assigned_employee,
		[
			"employee_name",
			"company_email",
			"prefered_email",
			"personal_email",
			"cell_number",
			"reports_to",
		],
		as_dict=True,
	)
	if not employee:
		return

	doc.employee_name = employee.employee_name
	doc.employee_email = employee.company_email or employee.prefered_email or employee.personal_email or ""
	doc.employee_whatsapp = employee.cell_number or ""
	doc.reporting_manager = employee.reports_to or ""

	if employee.reports_to:
		manager = frappe.db.get_value(
			"Employee",
			employee.reports_to,
			["company_email", "prefered_email", "personal_email"],
			as_dict=True,
		)
		if manager:
			doc.reporting_manager_email = (
				manager.company_email or manager.prefered_email or manager.personal_email or ""
			)


def notify_employee_on_arrival(doc, method=None):
	if doc.status != "Arrived" or doc.notification_sent:
		return False

	recipients = [doc.employee_email] if doc.employee_email else [doc.reporting_manager_email]
	recipients = [recipient for recipient in recipients if recipient]
	if not recipients:
		frappe.log_error(
			f"Visitor {doc.name}: the employee and reporting manager do not have an email address.",
			"Visitor arrival email not sent",
		)
		return False

	if not get_default_outgoing_account():
		frappe.log_error(
			f"Visitor {doc.name}: no default outgoing Email Account is configured.",
			"Visitor arrival email pending",
		)
		return False

	try:
		frappe.sendmail(
			recipients=recipients,
			subject=f"Visitor arrived: {doc.visitor_name}",
			message=build_arrival_email(doc),
			reference_doctype=doc.doctype,
			reference_name=doc.name,
			now=False,
		)
		frappe.db.set_value(doc.doctype, doc.name, "notification_sent", 1, update_modified=False)
		return True
	except Exception:
		frappe.log_error(frappe.get_traceback(), "Visitor arrival email failed")
		return False


def get_default_outgoing_account():
	return frappe.db.get_value(
		"Email Account",
		{"default_outgoing": 1, "enable_outgoing": 1},
		"name",
	)


@frappe.whitelist()
def send_arrival_notification(visitor):
	doc = frappe.get_doc("Visitor", visitor)
	doc.check_permission("write")
	sent = notify_employee_on_arrival(doc)
	if sent:
		return {"sent": True, "message": "Arrival email queued for delivery."}
	if not get_default_outgoing_account():
		return {
			"sent": False,
			"message": "No default outgoing Email Account is configured. The visitor is saved and the email will retry automatically after it is configured.",
		}
	return {"sent": False, "message": "Email is pending. Confirm the employee or reporting manager has a valid email address."}


def retry_pending_arrival_emails():
	if not get_default_outgoing_account():
		return
	for visitor_name in frappe.get_all(
		"Visitor",
		filters={"status": ["in", ["Arrived", "Action Taken"]], "notification_sent": 0},
		pluck="name",
		limit_page_length=500,
	):
		notify_employee_on_arrival(frappe.get_doc("Visitor", visitor_name))


def build_arrival_email(doc):
	photo_html = ""
	if doc.visitor_photo:
		photo_html = (
			f"<p><img src='{get_url(doc.visitor_photo)}' "
			"style='width:120px;height:90px;object-fit:cover;border:1px solid #ddd;'></p>"
		)

	rows = [
		("Name", doc.visitor_name),
		("Contact", doc.contact_number),
		("Email", doc.email or "-"),
		("Company", doc.company or "-"),
		("ID", doc.aadhar_no or "-"),
		("Vehicle", doc.vehicle_no or "-"),
		("Purpose", doc.purpose or "-"),
		("Arrival Time", format_datetime(doc.arrival_time)),
	]
	row_html = "".join(
		"<tr><td style='font-weight:bold;padding:3px 12px 3px 0;'>{}</td><td>{}</td></tr>".format(
			frappe.utils.escape_html(label), frappe.utils.escape_html(value or "")
		)
		for label, value in rows
	)
	return f"""
<div style='font-family:Arial,sans-serif;font-size:13px;color:#111;max-width:620px;'>
  <h3 style='text-align:center;margin:0 0 8px;'>Visitor Arrival</h3>
  <p>Hello {frappe.utils.escape_html(doc.employee_name or "Employee")},</p>
  <p>A visitor has arrived for you.</p>
  {photo_html}
  <table style='border-collapse:collapse;font-size:13px;'>{row_html}</table>
  <p>Please attend to the visitor and update the action taken in ERPNext.</p>
</div>
"""


@frappe.whitelist()
def mark_exit(visitor):
	doc = frappe.get_doc("Visitor", visitor)
	doc.check_permission("write")
	if doc.status != "Exited":
		doc.status = "Exited"
		doc.exit_time = now_datetime()
		doc.save()
	return {"status": doc.status, "exit_time": doc.exit_time}


@frappe.whitelist()
def record_action(visitor, action_taken):
	doc = frappe.get_doc("Visitor", visitor)
	doc.check_permission("write")
	doc.action_taken = action_taken
	doc.status = "Action Taken"
	doc.save()
	return {"status": doc.status, "action_taken": doc.action_taken}


@frappe.whitelist()
def record_checkpoint(visitor, gate, event_type, visitor_pass=None, notes=None):
	if event_type not in ("Entry", "Exit", "Denied", "Verification"):
		frappe.throw("Invalid checkpoint event type.")
	visitor_doc = frappe.get_doc("Visitor", visitor)
	visitor_doc.check_permission("write")
	validate_blacklist(visitor_doc)
	gate_doc = frappe.get_doc("Visitor Gate", gate)
	if not gate_doc.is_active:
		frappe.throw("This gate is inactive.")
	if event_type == "Entry" and not gate_doc.allows_entry:
		frappe.throw("This gate does not allow entry.")
	if event_type == "Exit" and not gate_doc.allows_exit:
		frappe.throw("This gate does not allow exit.")
	if visitor_doc.visitor_location and visitor_doc.visitor_location != gate_doc.location:
		frappe.throw("Gate does not belong to the visitor location.")
	if visitor_pass:
		validate_pass(visitor_pass, visitor_doc.name, gate_doc.location)
	frappe.get_doc({
		"doctype": "Visitor Checkpoint Log", "visitor": visitor_doc.name, "visitor_pass": visitor_pass,
		"gate": gate, "event_type": event_type, "notes": notes,
	}).insert(ignore_permissions=True)
	if event_type == "Exit":
		visitor_doc.exit_gate = gate
		visitor_doc.status = "Exited"
		visitor_doc.exit_time = now_datetime()
		visitor_doc.save()
	return {"visitor": visitor_doc.name, "event_type": event_type}


@frappe.whitelist()
def validate_pass(token, visitor=None, location=None):
	pass_name = frappe.db.get_value("Visitor Pass", {"token_hash": hashlib.sha256(token.encode()).hexdigest()}, "name") or frappe.db.exists("Visitor Pass", token)
	if not pass_name:
		frappe.throw("Pass token is invalid.")
	pass_doc = frappe.get_doc("Visitor Pass", pass_name)
	if pass_doc.status != "Active":
		frappe.throw(f"Pass is {pass_doc.status.lower()}.")
	if get_datetime(pass_doc.valid_from) > now_datetime() or get_datetime(pass_doc.valid_to) < now_datetime():
		pass_doc.status = "Expired"
		pass_doc.save(ignore_permissions=True)
		frappe.throw("Pass is outside its validity period.")
	if visitor and pass_doc.visitor != visitor:
		frappe.throw("Pass does not belong to this visitor.")
	if location and pass_doc.visitor_location and pass_doc.visitor_location != location:
		frappe.throw("Pass is not valid at this location.")
	return {"valid": True, "pass": pass_doc.name, "visitor": pass_doc.visitor}


@frappe.whitelist()
def issue_visitor_pass(visitor, valid_to, valid_from=None):
	visitor_doc = frappe.get_doc("Visitor", visitor)
	visitor_doc.check_permission("write")
	pass_doc = frappe.get_doc({
		"doctype": "Visitor Pass", "visitor": visitor_doc.name,
		"visitor_location": visitor_doc.visitor_location,
		"valid_from": valid_from or now_datetime(), "valid_to": valid_to,
		"invitation": visitor_doc.invitation,
	})
	pass_doc.insert()
	frappe.db.set_value("Visitor", visitor_doc.name, "visitor_pass", pass_doc.name, update_modified=False)
	return {"pass": pass_doc.name, "token": pass_doc._raw_token, "qr_image": pass_doc.qr_image}


@frappe.whitelist()
def convert_invitation(invitation):
	invitation_doc = frappe.get_doc("Visitor Invitation", invitation)
	invitation_doc.check_permission("write")
	if invitation_doc.status not in ("Approved", "Draft"):
		frappe.throw("Only an approved or draft invitation can be checked in.")
	if get_datetime(invitation_doc.scheduled_to) < now_datetime():
		invitation_doc.status = "Expired"
		invitation_doc.save()
		frappe.throw("Invitation has expired.")
	visitor = frappe.get_doc({
		"doctype": "Visitor", "visitor_name": invitation_doc.visitor_name,
		"contact_number": invitation_doc.contact_number, "email": invitation_doc.email,
		"company": invitation_doc.company, "purpose": invitation_doc.visit_purpose or "Pre-registered visit",
		"visit_purpose": invitation_doc.visit_purpose, "visitor_category": invitation_doc.visitor_category,
		"visitor_location": invitation_doc.visitor_location, "entry_gate": invitation_doc.entry_gate,
		"assigned_employee": invitation_doc.assigned_employee, "invitation": invitation_doc.name,
	})
	visitor.insert()
	invitation_doc.visitor = visitor.name
	invitation_doc.status = "Converted"
	invitation_doc.save()
	return visitor.name


def send_overdue_visitor_alerts():
	if not get_default_outgoing_account():
		return
	now_dt = now_datetime()
	today_date = today()
	visitors = frappe.get_all(
		"Visitor",
		filters={"status": ["in", ["Arrived", "Action Taken"]], "exit_time": ["is", "not set"]},
		fields=[
			"name", "visitor_name", "company", "purpose", "assigned_employee", "employee_name",
			"employee_email", "reporting_manager_email", "management_email", "arrival_time",
		],
		limit_page_length=500,
	)

	overdue = []
	for visitor in visitors:
		if not visitor.arrival_time:
			continue
		after_six_hours = now_dt >= add_to_date(visitor.arrival_time, hours=6)
		after_730_same_day = str(visitor.arrival_time)[0:10] == today_date and int(now_dt.strftime("%H%M")) >= 1930
		if after_six_hours or after_730_same_day:
			overdue.append(visitor)

	if not overdue:
		return

	recipients = set()
	for visitor in overdue:
		for recipient in (visitor.employee_email, visitor.reporting_manager_email, visitor.management_email):
			if recipient:
				recipients.add(recipient)
	if recipients:
		try:
			frappe.sendmail(
				recipients=list(recipients),
				subject="Visitor Overdue / Not Exited Alert",
				message=build_overdue_email(overdue),
				now=False,
			)
		except Exception:
			frappe.log_error(frappe.get_traceback(), "Visitor overdue email failed")
			return
	for visitor in overdue:
		frappe.db.set_value("Visitor", visitor.name, "overdue_alert_sent", 1, update_modified=False)


def expire_visitor_credentials():
	frappe.db.sql(
		"""update `tabVisitor Pass` set status = 'Expired'
		where status = 'Active' and valid_to < %(now)s""",
		{"now": now_datetime()},
	)
	frappe.db.sql(
		"""update `tabVisitor Invitation` set status = 'Expired'
		where status in ('Draft', 'Pending Approval', 'Approved') and scheduled_to < %(now)s""",
		{"now": now_datetime()},
	)


def build_overdue_email(visitors):
	rows = ""
	for visitor in visitors:
		rows += """
<tr><td>{name}</td><td>{visitor}</td><td>{company}</td><td>{employee}</td><td>{arrival}</td><td>{purpose}</td></tr>
""".format(
			name=frappe.utils.escape_html(visitor.name),
			visitor=frappe.utils.escape_html(visitor.visitor_name or ""),
			company=frappe.utils.escape_html(visitor.company or ""),
			employee=frappe.utils.escape_html(visitor.employee_name or visitor.assigned_employee or ""),
			arrival=frappe.utils.escape_html(format_datetime(visitor.arrival_time)),
			purpose=frappe.utils.escape_html(visitor.purpose or ""),
		)
	return f"""
<p>The following visitors have not exited.</p>
<table border="1" cellpadding="4" cellspacing="0" style="border-collapse:collapse;font-size:12px;">
  <tr><th>Slip</th><th>Visitor</th><th>Company</th><th>Employee</th><th>Arrival</th><th>Purpose</th></tr>
  {rows}
</table>
"""
