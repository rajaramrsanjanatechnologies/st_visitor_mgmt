import frappe


def after_install():
	setup_visitor_management(reset_password=True)


def after_migrate():
	setup_visitor_management(reset_password=False)


def setup_visitor_management(reset_password=False):
	ensure_roles()
	ensure_employee_lookup_permission()
	ensure_workflow_masters()
	ensure_workflow()
	ensure_email_template()
	ensure_print_format()
	frappe.db.commit()


def ensure_roles():
	for role_name in ("Security", "Receptionist", "Visitor Administrator", "Visitor Manager", "Security Officer", "Security Manager", "Visitor Auditor"):
		if frappe.db.exists("Role", role_name):
			role = frappe.get_doc("Role", role_name)
			role.desk_access = 1
			role.save(ignore_permissions=True)
		else:
			role = frappe.new_doc("Role")
			role.role_name = role_name
			role.desk_access = 1
			role.insert(ignore_permissions=True)


def ensure_employee_lookup_permission():
	if not frappe.db.exists("DocType", "Employee") or not frappe.db.exists("DocType", "Custom DocPerm"):
		return

	values = {
		"parent": "Employee",
		"parenttype": "DocType",
		"parentfield": "permissions",
		"role": "Security",
		"permlevel": 0,
		"read": 1,
		"select": 1,
		"write": 0,
		"create": 0,
		"delete": 0,
		"submit": 0,
		"cancel": 0,
		"amend": 0,
		"report": 0,
		"export": 0,
		"print": 0,
		"email": 0,
	}
	names = frappe.get_all(
		"Custom DocPerm",
		filters={"parent": "Employee", "role": "Security", "permlevel": 0},
		pluck="name",
	)
	doc = frappe.get_doc("Custom DocPerm", names[0]) if names else frappe.new_doc("Custom DocPerm")
	doc.update(values)
	if doc.name:
		doc.save(ignore_permissions=True)
	else:
		doc.insert(ignore_permissions=True)


def ensure_workflow_masters():
	for state_name, style in {"Arrived": "Primary", "Action Taken": "Warning", "Exited": "Success"}.items():
		if not frappe.db.exists("Workflow State", state_name):
			state = frappe.new_doc("Workflow State")
			state.workflow_state_name = state_name
			state.style = style
			state.insert(ignore_permissions=True)

	if frappe.db.exists("DocType", "Workflow Action Master"):
		for action_name in ("Record Action", "Mark Exit"):
			if not frappe.db.exists("Workflow Action Master", action_name):
				action = frappe.new_doc("Workflow Action Master")
				action.workflow_action_name = action_name
				action.insert(ignore_permissions=True)


def ensure_workflow():
	if frappe.db.exists("Workflow", "Visitor Workflow"):
		workflow = frappe.get_doc("Workflow", "Visitor Workflow")
	else:
		workflow = frappe.new_doc("Workflow")
		workflow.workflow_name = "Visitor Workflow"

	workflow.document_type = "Visitor"
	workflow.workflow_state_field = "status"
	workflow.is_active = 1
	workflow.send_email_alert = 0
	workflow.override_status = 0
	workflow.states = []
	workflow.transitions = []
	for role_name in ("System Manager", "Security", "Receptionist"):
		for state_name in ("Arrived", "Action Taken", "Exited"):
			workflow.append("states", {"state": state_name, "doc_status": 0, "allow_edit": role_name})
		for state, action, next_state in (
			("Arrived", "Record Action", "Action Taken"),
			("Arrived", "Mark Exit", "Exited"),
			("Action Taken", "Mark Exit", "Exited"),
		):
			workflow.append(
				"transitions",
				{
					"state": state,
					"action": action,
					"next_state": next_state,
					"allowed": role_name,
					"allow_self_approval": 1,
				},
			)
	if workflow.name:
		workflow.save(ignore_permissions=True)
	else:
		workflow.insert(ignore_permissions=True)


def ensure_email_template():
	if frappe.db.exists("Email Template", "Visitor Arrival Notification"):
		template = frappe.get_doc("Email Template", "Visitor Arrival Notification")
	else:
		template = frappe.new_doc("Email Template")
		template.email_template_name = "Visitor Arrival Notification"
	template.name = "Visitor Arrival Notification"
	template.subject = "Visitor arrived: {{ doc.visitor_name }}"
	response = """
<div style="font-family:Arial,sans-serif;font-size:13px;color:#111;max-width:620px;">
<h3 style="margin:0 0 6px;text-align:center;">Visitor Arrival</h3>
<p>Hello {{ doc.employee_name or 'Employee' }},</p>
<p>A visitor has arrived for you.</p>
{% if doc.visitor_photo %}<p><img src="{{ frappe.utils.get_url(doc.visitor_photo) }}" style="width:120px;height:90px;object-fit:cover;border:1px solid #ddd;"></p>{% endif %}
<table style="border-collapse:collapse;font-size:13px;">
<tr><td><b>Name</b></td><td>{{ doc.visitor_name }}</td></tr><tr><td><b>Contact</b></td><td>{{ doc.contact_number }}</td></tr>
<tr><td><b>Company</b></td><td>{{ doc.company or '-' }}</td></tr><tr><td><b>Purpose</b></td><td>{{ doc.purpose or '-' }}</td></tr>
</table><p>Please attend to the visitor and update the action taken in ERPNext.</p></div>
"""
	if template.meta.has_field("response_html"):
		template.response_html = response
	if template.meta.has_field("response"):
		template.response = response
	template.use_html = 1
	if template.name:
		template.save(ignore_permissions=True)
	else:
		template.insert(ignore_permissions=True)


def ensure_print_format():
	if frappe.db.exists("Print Format", "Visitor Slip"):
		print_format = frappe.get_doc("Print Format", "Visitor Slip")
	else:
		print_format = frappe.new_doc("Print Format")
		print_format.print_format_name = "Visitor Slip"
	print_format.doc_type = "Visitor"
	print_format.print_format_type = "Jinja"
	print_format.standard = "No"
	print_format.disabled = 0
	print_format.html = """
<div class="visitor-slip"><div class="head"><b>{{ frappe.defaults.get_user_default('Company') or 'VISITOR MANAGEMENT' }}</b><br>VISITOR SLIP</div><div class="rule"></div>
<div class="top"><table><tr><td>Slip</td><td>{{ doc.name }}</td></tr><tr><td>Name</td><td>{{ doc.visitor_name }}</td></tr><tr><td>Mobile</td><td>{{ doc.contact_number }}</td></tr><tr><td>Company</td><td>{{ doc.company or '-' }}</td></tr><tr><td>ID</td><td>{{ doc.aadhar_no or '-' }}</td></tr><tr><td>Vehicle</td><td>{{ doc.vehicle_no or '-' }}</td></tr><tr><td>Employee</td><td>{{ doc.employee_name or doc.assigned_employee }}</td></tr><tr><td>In</td><td>{{ frappe.utils.format_datetime(doc.arrival_time) if doc.arrival_time else '-' }}</td></tr><tr><td>Out</td><td>{{ frappe.utils.format_datetime(doc.exit_time) if doc.exit_time else '-' }}</td></tr></table>{% if doc.visitor_photo %}<img src="{{ doc.visitor_photo }}">{% endif %}</div><p><b>Purpose:</b> {{ doc.purpose or '-' }}</p><div class="rule"></div><div class="sign"><b>Visitor</b><b>Security</b><b>Approver</b></div><div class="lines"><span></span><span></span><span></span></div><small>Return this slip at exit</small></div>
<style>@page{size:80mm auto;margin:2mm}.visitor-slip{width:72mm;font:11px Arial;margin:auto}.head{text-align:center;font-size:12px}.rule{border-top:1px dashed #000;margin:5px 0}.top{display:flex;gap:4px}.top table{width:100%;border-collapse:collapse}.top td{padding:2px;vertical-align:top}.top td:first-child{font-weight:bold;width:19mm}.top img{width:22mm;height:18mm;object-fit:cover;border:1px solid #000}.sign,.lines{display:grid;grid-template-columns:1fr 1fr 1fr;text-align:center;gap:4px}.sign{margin-top:14px}.lines{margin-top:16px}.lines span{border-top:1px solid #000}.visitor-slip small{display:block;text-align:center;margin-top:5px}</style>
"""
	print_format.name = "Visitor Slip"
	if print_format.name:
		print_format.save(ignore_permissions=True)
	else:
		print_format.insert(ignore_permissions=True)
