from frappe import _


def get_data():
	return {
		"fieldname": "gate",
		"transactions": [
			{"label": _("Gate Activity"), "items": ["Visitor Checkpoint Log", "Visitor Incident"]},
		],
	}
