from frappe.model.document import Document

from st_visitor_mgmt.st_visitor_mgmt.services.identity import normalize_email, normalize_mobile


class VisitorIdentity(Document):
	def validate(self):
		self.normalized_mobile = normalize_mobile(self.contact_number)
		self.normalized_email = normalize_email(self.email)
