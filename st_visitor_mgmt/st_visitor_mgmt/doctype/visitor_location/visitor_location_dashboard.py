from frappe import _


def get_data():
	return {
		"fieldname": "visitor_location",
		"transactions": [
			{"label": _("Planning"), "items": ["Visit", "Visitor Invitation"]},
			{"label": _("Security"), "items": ["Visitor Gate", "Visitor Pass", "Visitor Incident"]},
		],
	}
