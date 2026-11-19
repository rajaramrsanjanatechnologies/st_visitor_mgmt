import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime


class VisitorIncident(Document):
	def validate(self):
		self.reported_by = self.reported_by or frappe.session.user
		self.incident_datetime = self.incident_datetime or now_datetime()
