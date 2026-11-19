import hashlib
import io
import secrets

import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, now_datetime
from frappe.utils.file_manager import save_file

import qrcode


class VisitorPass(Document):
	def validate(self):
		if get_datetime(self.valid_to) <= get_datetime(self.valid_from):
			frappe.throw("Valid To must be later than Valid From.")
		self.issued_by = self.issued_by or frappe.session.user
		if self.status == "Active" and get_datetime(self.valid_to) < now_datetime():
			self.status = "Expired"

	def before_insert(self):
		self._raw_token = secrets.token_urlsafe(32)
		self.token_hash = hashlib.sha256(self._raw_token.encode()).hexdigest()

	def after_insert(self):
		image = qrcode.make(self._raw_token)
		buffer = io.BytesIO()
		image.save(buffer, format="PNG")
		file_doc = save_file(f"{self.name}.png", buffer.getvalue(), self.doctype, self.name, is_private=True)
		self.qr_image = file_doc.file_url
		frappe.db.set_value(self.doctype, self.name, "qr_image", file_doc.file_url, update_modified=False)
