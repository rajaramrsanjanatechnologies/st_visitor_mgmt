import frappe
from frappe import _


def execute(filters=None):
	columns = [
		{"label": _("Source"), "fieldname": "source", "fieldtype": "Data", "width": 90},
		{"label": _("Visit"), "fieldname": "visit", "fieldtype": "Dynamic Link", "options": "source_doctype", "width": 160},
		{"label": _("Visitor"), "fieldname": "visitor_name", "fieldtype": "Data", "width": 180},
		{"label": _("Company"), "fieldname": "company", "fieldtype": "Data", "width": 160},
		{"label": _("Host"), "fieldname": "host", "fieldtype": "Data", "width": 160},
		{"label": _("Arrival"), "fieldname": "arrival", "fieldtype": "Datetime", "width": 160},
		{"label": _("Location"), "fieldname": "location", "fieldtype": "Data", "width": 150},
	]
	data = []
	for row in frappe.get_all("Visitor", filters={"status": ["in", ["Arrived", "Action Taken"]], "exit_time": ["is", "not set"]}, fields=["name", "visitor_name", "company", "employee_name", "arrival_time", "visitor_location"]):
		data.append({"source": "Legacy", "source_doctype": "Visitor", "visit": row.name, "visitor_name": row.visitor_name, "company": row.company, "host": row.employee_name, "arrival": row.arrival_time, "location": row.visitor_location})
	for row in frappe.get_all("Visit", filters={"visit_status": "Checked In"}, fields=["name", "visitor_identity", "visitor_company", "host_name", "actual_arrival", "visitor_location"]):
		visitor_name = frappe.db.get_value("Visitor Identity", row.visitor_identity, "visitor_name")
		data.append({"source": "Visit", "source_doctype": "Visit", "visit": row.name, "visitor_name": visitor_name, "company": row.visitor_company, "host": row.host_name, "arrival": row.actual_arrival, "location": row.visitor_location})
	return columns, data
