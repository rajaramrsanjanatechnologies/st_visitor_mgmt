from frappe import _


def get_data():
	return {
		"fieldname": "visitor_identity",
		"transactions": [
			{
				"label": _("Visitor History"),
				"items": ["Visit"],
			},
		],
	}
