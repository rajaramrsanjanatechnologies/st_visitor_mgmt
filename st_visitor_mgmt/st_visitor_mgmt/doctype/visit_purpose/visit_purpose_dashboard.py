from frappe import _


def get_data():
	return {
		"fieldname": "visit_purpose",
		"transactions": [
			{"label": _("Visitor Records"), "items": ["Visit", "Visitor Invitation", "Visitor"]},
		],
	}
