app_name = "st_visitor_mgmt"
app_title = "Sanjana Technologies Visitor Management"
app_publisher = "Sanjana Technologies"
app_description = "Sanjana Technologies Visitor Management"
app_email = "rajaram.r@sanjanatechnologies.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "visitor_management",
# 		"logo": "/assets/st_visitor_mgmt/logo.png",
# 		"title": "Sanjana Technologies Visitor Management",
# 		"route": "/visitor_management",
# 		"has_permission": "st_visitor_mgmt.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/st_visitor_mgmt/css/st_visitor_mgmt.css"
# app_include_js = "/assets/st_visitor_mgmt/js/st_visitor_mgmt.js"

# include js, css files in header of web template
# web_include_css = "/assets/st_visitor_mgmt/css/st_visitor_mgmt.css"
# web_include_js = "/assets/st_visitor_mgmt/js/st_visitor_mgmt.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "visitor_management/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "visitor_management/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "st_visitor_mgmt.utils.jinja_methods",
# 	"filters": "st_visitor_mgmt.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "st_visitor_mgmt.install.before_install"
# after_install = "st_visitor_mgmt.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "st_visitor_mgmt.uninstall.before_uninstall"
# after_uninstall = "st_visitor_mgmt.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "st_visitor_mgmt.utils.before_app_install"
# after_app_install = "st_visitor_mgmt.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "st_visitor_mgmt.utils.before_app_uninstall"
# after_app_uninstall = "st_visitor_mgmt.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "st_visitor_mgmt.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "st_visitor_mgmt.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"st_visitor_mgmt.tasks.all"
# 	],
# 	"daily": [
# 		"st_visitor_mgmt.tasks.daily"
# 	],
# 	"hourly": [
# 		"st_visitor_mgmt.tasks.hourly"
# 	],
# 	"weekly": [
# 		"st_visitor_mgmt.tasks.weekly"
# 	],
# 	"monthly": [
# 		"st_visitor_mgmt.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "st_visitor_mgmt.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "st_visitor_mgmt.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "st_visitor_mgmt.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "st_visitor_mgmt.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["st_visitor_mgmt.utils.before_request"]
# after_request = ["st_visitor_mgmt.utils.after_request"]

# Job Events
# ----------
# before_job = ["st_visitor_mgmt.utils.before_job"]
# after_job = ["st_visitor_mgmt.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"st_visitor_mgmt.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

# Visitor Management production hooks
after_install = "st_visitor_mgmt.hooks.after_install"
after_migrate = "st_visitor_mgmt.hooks.after_migrate"

doc_events = {
	"Visitor": {
		"before_insert": "st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.set_defaults",
		"validate": "st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.validate_visit",
		"after_insert": "st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.notify_employee_on_arrival",
	}
}

scheduler_events = {
	"hourly": [
		"st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.send_overdue_visitor_alerts",
		"st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.retry_pending_arrival_emails",
		"st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.expire_visitor_credentials",
		"st_visitor_mgmt.st_visitor_mgmt.services.notification.retry_queued_email_notifications",
	],
	"daily": [
		"st_visitor_mgmt.st_visitor_mgmt.services.privacy.anonymize_expired_identities",
	]
}


# Kept in this existing module so it is available on Windows-hosted benches too.
def after_install():
	setup_visitor_management(reset_password=True)


def after_migrate():
	setup_visitor_management(reset_password=False)


def setup_visitor_management(reset_password=False):
	import frappe

	for role_name in ("Security", "Receptionist", "Visitor Administrator", "Visitor Manager", "Security Officer", "Security Manager", "Visitor Auditor"):
		role = frappe.get_doc("Role", role_name) if frappe.db.exists("Role", role_name) else frappe.new_doc("Role")
		role.role_name = role_name
		role.desk_access = 1
		role.save(ignore_permissions=True)

	if frappe.db.exists("DocType", "Employee"):
		for role_name in ("Security", "Receptionist"):
			if not frappe.db.exists("Custom DocPerm", {"parent": "Employee", "role": role_name, "permlevel": 0}):
				frappe.get_doc({"doctype": "Custom DocPerm", "parent": "Employee", "parenttype": "DocType", "parentfield": "permissions", "role": role_name, "permlevel": 0, "read": 1, "select": 1}).insert(ignore_permissions=True)

	for state_name, style in {"Arrived": "Primary", "Action Taken": "Warning", "Exited": "Success"}.items():
		if not frappe.db.exists("Workflow State", state_name):
			frappe.get_doc({"doctype": "Workflow State", "workflow_state_name": state_name, "style": style}).insert(ignore_permissions=True)
	if frappe.db.exists("DocType", "Workflow Action Master"):
		for action_name in ("Record Action", "Mark Exit"):
			if not frappe.db.exists("Workflow Action Master", action_name):
				frappe.get_doc({"doctype": "Workflow Action Master", "workflow_action_name": action_name}).insert(ignore_permissions=True)

	workflow = frappe.get_doc("Workflow", "Visitor Workflow") if frappe.db.exists("Workflow", "Visitor Workflow") else frappe.new_doc("Workflow")
	workflow.update({"workflow_name": "Visitor Workflow", "document_type": "Visitor", "workflow_state_field": "status", "is_active": 1, "send_email_alert": 0, "override_status": 0})
	workflow.states = []
	workflow.transitions = []
	for role_name in ("System Manager", "Security", "Receptionist"):
		for state_name in ("Arrived", "Action Taken", "Exited"):
			workflow.append("states", {"state": state_name, "doc_status": 0, "allow_edit": role_name})
		for state, action, next_state in (("Arrived", "Record Action", "Action Taken"), ("Arrived", "Mark Exit", "Exited"), ("Action Taken", "Mark Exit", "Exited")):
			workflow.append("transitions", {"state": state, "action": action, "next_state": next_state, "allowed": role_name, "allow_self_approval": 1})
	workflow.save(ignore_permissions=True)

	template = frappe.get_doc("Email Template", "Visitor Arrival Notification") if frappe.db.exists("Email Template", "Visitor Arrival Notification") else frappe.new_doc("Email Template")
	template.email_template_name = "Visitor Arrival Notification"
	template.name = "Visitor Arrival Notification"
	template.subject = "Visitor arrived: {{ doc.visitor_name }}"
	body = """<div style=\"font-family:Arial,sans-serif;max-width:620px\"><h3 style=\"text-align:center;margin:0 0 8px\">Visitor Arrival</h3><p>Hello {{ doc.employee_name or 'Employee' }},</p>{% if doc.visitor_photo %}<p><img src=\"{{ frappe.utils.get_url(doc.visitor_photo) }}\" style=\"width:120px;height:90px;object-fit:cover;border:1px solid #ddd\"></p>{% endif %}<table style=\"border-collapse:collapse\"><tr><td><b>Name</b></td><td>{{ doc.visitor_name }}</td></tr><tr><td><b>Contact</b></td><td>{{ doc.contact_number }}</td></tr><tr><td><b>Company</b></td><td>{{ doc.company or '-' }}</td></tr><tr><td><b>Purpose</b></td><td>{{ doc.purpose or '-' }}</td></tr></table><p>Please attend to the visitor and update the action in ERPNext.</p></div>"""
	if template.meta.has_field("response_html"):
		template.response_html = body
	if template.meta.has_field("response"):
		template.response = body
	template.use_html = 1
	template.save(ignore_permissions=True)

	print_format = frappe.get_doc("Print Format", "Visitor Slip") if frappe.db.exists("Print Format", "Visitor Slip") else frappe.new_doc("Print Format")
	print_format.update({"print_format_name": "Visitor Slip", "doc_type": "Visitor", "print_format_type": "Jinja", "standard": "No", "disabled": 0, "html": """<div class=\"visitor-slip\"><div class=\"head\"><b>{{ frappe.defaults.get_user_default('Company') or 'VISITOR MANAGEMENT' }}</b><br>VISITOR SLIP</div><div class=\"rule\"></div><div class=\"top\"><table><tr><td>Slip</td><td>{{ doc.name }}</td></tr><tr><td>Name</td><td>{{ doc.visitor_name }}</td></tr><tr><td>Mobile</td><td>{{ doc.contact_number }}</td></tr><tr><td>Company</td><td>{{ doc.company or '-' }}</td></tr><tr><td>ID</td><td>{{ doc.aadhar_no or '-' }}</td></tr><tr><td>Vehicle</td><td>{{ doc.vehicle_no or '-' }}</td></tr><tr><td>Employee</td><td>{{ doc.employee_name or doc.assigned_employee }}</td></tr><tr><td>In</td><td>{{ frappe.utils.format_datetime(doc.arrival_time) if doc.arrival_time else '-' }}</td></tr><tr><td>Out</td><td>{{ frappe.utils.format_datetime(doc.exit_time) if doc.exit_time else '-' }}</td></tr></table>{% if doc.visitor_photo %}<img src=\"{{ doc.visitor_photo }}\">{% endif %}</div><p><b>Purpose:</b> {{ doc.purpose or '-' }}</p><div class=\"rule\"></div><div class=\"sign\"><b>Visitor</b><b>Security</b><b>Approver</b></div><div class=\"lines\"><span></span><span></span><span></span></div><small>Return this slip at exit</small></div><style>@page{size:80mm auto;margin:2mm}.visitor-slip{width:72mm;font:11px Arial;margin:auto}.head{text-align:center;font-size:12px}.rule{border-top:1px dashed #000;margin:5px 0}.top{display:flex;gap:4px}.top table{width:100%;border-collapse:collapse}.top td{padding:2px;vertical-align:top}.top td:first-child{font-weight:bold;width:19mm}.top img{width:22mm;height:18mm;object-fit:cover;border:1px solid #000}.sign,.lines{display:grid;grid-template-columns:1fr 1fr 1fr;text-align:center;gap:4px}.sign{margin-top:14px}.lines{margin-top:16px}.lines span{border-top:1px solid #000}.visitor-slip small{display:block;text-align:center;margin-top:5px}</style>"""})
	print_format.name = "Visitor Slip"
	print_format.save(ignore_permissions=True)
	frappe.db.commit()


def verify_visitor_setup():
	import frappe
	from st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor import get_default_outgoing_account

	fieldnames = {field.fieldname for field in frappe.get_meta("Visitor").fields}
	dashboard = frappe.get_meta("Visitor").get_dashboard_data()
	return {
		"workflow": bool(frappe.db.exists("Workflow", "Visitor Workflow")),
		"print_format": bool(frappe.db.exists("Print Format", "Visitor Slip")),
		"email_template": bool(frappe.db.exists("Email Template", "Visitor Arrival Notification")),
		"hardcoded_security_user": False,
		"connection_fields": all(field in fieldnames for field in ("visitor_contact", "visitor_address", "visitor_customer")),
		"visitor_fields": all(field in fieldnames for field in ("visitor_name", "visitor_photo", "assigned_employee", "aadhar_no", "vehicle_no", "arrival_time", "exit_time")),
		"connections_dashboard": bool(dashboard and dashboard.get("transactions")),
		"default_outgoing_account": get_default_outgoing_account() or "",
		"configuration_doctypes": all(
			frappe.db.exists("DocType", name)
			for name in ("Visitor Category", "Visit Purpose", "Visitor Location", "Visitor Gate")
		),
		"operational_roles": all(
			frappe.db.exists("Role", name)
			for name in ("Visitor Administrator", "Visitor Manager", "Security Officer", "Security Manager", "Visitor Auditor")
		),
		"operational_fields": all(
			field in fieldnames
			for field in ("visitor_category", "visit_purpose", "visitor_location", "entry_gate", "exit_gate")
		),
		"security_doctypes": all(
			frappe.db.exists("DocType", name)
			for name in (
				"Visitor Settings", "Visitor Blacklist", "Visitor Incident", "Visitor Invitation",
				"Visitor Pass", "Visitor Checkpoint Log",
			)
		),
		"identity_visit_doctypes": all(
			frappe.db.exists("DocType", name) for name in ("Visitor Identity", "Visit")
		),
		"approval_and_notification_doctypes": all(
			frappe.db.exists("DocType", name)
			for name in (
				"Visitor Approval Rule", "Visitor Approval", "Visitor Notification Template",
				"Visitor Notification Rule", "Visitor Notification Log",
			)
		),
		"privacy_doctypes": all(
			frappe.db.exists("DocType", name) for name in ("Visitor Policy", "Visitor Policy Acceptance")
		),
		"operational_reports": all(
			frappe.db.exists("Report", name)
			for name in ("Visitors Currently Inside", "Emergency Evacuation")
		),
	}

