from frappe import _


def get_data():
	return {
		"fieldname": "invitation",
		"transactions": [
			{"label": _("Visitor Access"), "items": ["Visitor Pass"]},
		],
	}
