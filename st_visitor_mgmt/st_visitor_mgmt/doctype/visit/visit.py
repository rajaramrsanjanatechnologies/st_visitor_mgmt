import frappe
from frappe.model.document import Document
from frappe.utils import getdate, now_datetime


class Visit(Document):
	def validate(self):
		self.visit_date = self.visit_date or getdate()
		self._set_snapshots()
		if self.expected_departure and self.expected_arrival and self.expected_departure <= self.expected_arrival:
			frappe.throw("Expected Departure must be later than Expected Arrival.")
		if self.actual_departure and self.actual_arrival and self.actual_departure < self.actual_arrival:
			frappe.throw("Actual Departure cannot be before Actual Arrival.")

	def _set_snapshots(self):
		identity = frappe.db.get_value("Visitor Identity", self.visitor_identity, ["company", "visitor_category"], as_dict=True)
		if identity:
			self.visitor_company = identity.company
			self.visitor_category = self.visitor_category or identity.visitor_category
		employee = frappe.db.get_value("Employee", self.host_employee, ["employee_name", "department", "company_email", "prefered_email", "personal_email"], as_dict=True)
		if employee:
			self.host_name = employee.employee_name
			self.host_department = employee.department
			self.host_email = employee.company_email or employee.prefered_email or employee.personal_email

	def check_in(self):
		if self.visit_status not in ("Approved", "Draft"):
			frappe.throw("Only approved or draft visits can be checked in.")
		settings = frappe.get_single("Visitor Settings")
		if settings.require_policy_consent and not self.policy_accepted:
			frappe.throw("Policy acceptance is required before check-in.")
		self.visit_status = "Checked In"
		self.actual_arrival = now_datetime()

	def check_out(self):
		if self.visit_status != "Checked In":
			frappe.throw("Only checked-in visits can be checked out.")
		self.visit_status = "Checked Out"
		self.actual_departure = now_datetime()


@frappe.whitelist()
def check_in(name):
	visit = frappe.get_doc("Visit", name)
	visit.check_permission("write")
	visit.check_in()
	visit.save()
	from st_visitor_mgmt.st_visitor_mgmt.services.privacy import record_policy_acceptance

	record_policy_acceptance(visit)
	from st_visitor_mgmt.st_visitor_mgmt.services.notification import dispatch

	dispatch("Visit Checked In", visit.name)
	return visit.name


@frappe.whitelist()
def check_out(name):
	visit = frappe.get_doc("Visit", name)
	visit.check_permission("write")
	visit.check_out()
	visit.save()
	from st_visitor_mgmt.st_visitor_mgmt.services.notification import dispatch

	dispatch("Visit Checked Out", visit.name)
	return visit.name
