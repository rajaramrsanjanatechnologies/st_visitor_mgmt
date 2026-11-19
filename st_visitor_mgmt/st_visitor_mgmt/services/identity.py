import re

import frappe


def normalize_mobile(value):
	return re.sub(r"\D", "", value or "")[-10:]


def normalize_email(value):
	return (value or "").strip().lower()


def find_matches(mobile=None, email=None):
	"""Return possible identity matches without silently merging ambiguous people."""
	mobile = normalize_mobile(mobile)
	email = normalize_email(email)
	filters = []
	if mobile:
		filters.append(["normalized_mobile", "=", mobile])
	if email:
		filters.append(["normalized_email", "=", email])
	if not filters:
		return []
	return frappe.get_all(
		"Visitor Identity",
		or_filters=filters,
		fields=["name", "visitor_name", "company", "normalized_mobile", "normalized_email", "identity_status"],
		limit_page_length=10,
	)


def match_or_create(visitor_name, mobile=None, email=None, company=None):
	"""Reuse only an unambiguous matching identity; otherwise return candidates for review."""
	matches = find_matches(mobile, email)
	if len(matches) == 1:
		return {"identity": matches[0].name, "created": False, "candidates": matches}
	if len(matches) > 1:
		return {"identity": None, "created": False, "candidates": matches}
	doc = frappe.get_doc(
		{
			"doctype": "Visitor Identity",
			"visitor_name": visitor_name,
			"contact_number": mobile,
			"email": email,
			"company": company,
		}
	)
	doc.insert()
	return {"identity": doc.name, "created": True, "candidates": []}
