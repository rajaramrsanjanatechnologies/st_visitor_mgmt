from frappe import _


def get_data():
	return {
		"fieldname": "template",
		"transactions": [
			{"label": _("Notification Configuration"), "items": ["Visitor Notification Rule"]},
			{"label": _("Delivery History"), "items": ["Visitor Notification Log"]},
		],
	}
