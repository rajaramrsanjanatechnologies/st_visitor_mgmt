from frappe import _


def get_data():
	return {
		"fieldname": "visitor_category",
		"transactions": [
			{"label": _("Visitor Records"), "items": ["Visitor Identity", "Visit", "Visitor Invitation", "Visitor"]},
		],
	}
