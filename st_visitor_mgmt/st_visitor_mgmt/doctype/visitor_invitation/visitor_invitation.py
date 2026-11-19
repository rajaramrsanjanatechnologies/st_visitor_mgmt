import secrets

import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, now_datetime


class VisitorInvitation(Document):
	def validate(self):
		if get_datetime(self.scheduled_to) <= get_datetime(self.scheduled_from):
			frappe.throw("Scheduled To must be later than Scheduled From.")
		if not self.token:
			self.token = secrets.token_urlsafe(24)
		if self.status in ("Approved", "Pending Approval") and get_datetime(self.scheduled_to) < now_datetime():
			self.status = "Expired"
