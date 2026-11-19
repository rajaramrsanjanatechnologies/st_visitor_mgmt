import frappe
from frappe.model.document import Document


class VisitorApprovalRule(Document):
	def validate(self):
		if not self.steps:
			frappe.throw("At least one approval step is required.")
		sequences = [row.sequence for row in self.steps]
		if len(sequences) != len(set(sequences)):
			frappe.throw("Approval step sequence numbers must be unique.")
		for row in self.steps:
			if row.approver_type == "Specific User" and not row.approver_user:
				frappe.throw("A Specific User step requires an Approver User.")
			if row.approver_type == "Role" and not row.approver_role:
				frappe.throw("A Role step requires an Approver Role.")
