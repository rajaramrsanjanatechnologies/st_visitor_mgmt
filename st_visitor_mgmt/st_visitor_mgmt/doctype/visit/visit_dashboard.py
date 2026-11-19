from frappe import _


def get_data():
	return {
		"fieldname": "visit",
		"non_standard_fieldnames": {
			"Visitor Approval": "visit",
			"Visitor Notification Log": "visit",
			"Visitor Policy Acceptance": "visit",
		},
		"transactions": [
			{
				"label": _("Visit Operations"),
				"items": [
					"Visitor Approval",
					"Visitor Notification Log", "Visitor Policy Acceptance",
				],
			},
		],
	}
