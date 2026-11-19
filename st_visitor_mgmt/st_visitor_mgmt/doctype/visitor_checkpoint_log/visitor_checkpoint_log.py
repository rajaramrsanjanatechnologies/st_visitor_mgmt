import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime


class VisitorCheckpointLog(Document):
	def before_insert(self):
		self.operator = frappe.session.user
		self.event_time = self.event_time or now_datetime()
