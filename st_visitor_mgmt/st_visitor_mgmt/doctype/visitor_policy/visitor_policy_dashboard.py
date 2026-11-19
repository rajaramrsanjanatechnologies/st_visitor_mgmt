from frappe import _


def get_data():
	return {
		"fieldname": "visitor_policy",
		"transactions": [
			{"label": _("Consent Records"), "items": ["Visitor Policy Acceptance"]},
		],
	}
