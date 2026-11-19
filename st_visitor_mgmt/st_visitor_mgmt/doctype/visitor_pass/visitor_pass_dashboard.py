from frappe import _


def get_data():
	return {
		"fieldname": "visitor_pass",
		"transactions": [
			{"label": _("Gate History"), "items": ["Visitor Checkpoint Log"]},
		],
	}
