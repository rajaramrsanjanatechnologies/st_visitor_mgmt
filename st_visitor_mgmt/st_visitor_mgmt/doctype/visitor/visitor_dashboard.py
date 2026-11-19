from frappe import _


def get_data():
	return {
		"fieldname": "visitor",
		"non_standard_fieldnames": {
			"Communication": "reference_name",
			"ToDo": "reference_name",
			"File": "attached_to_name",
		},
		"dynamic_links": {
			"reference_name": ["Visitor", "reference_doctype"],
			"attached_to_name": ["Visitor", "attached_to_doctype"],
		},
		"transactions": [
			{"label": _("Connections"), "items": ["Communication", "ToDo", "File"]},
			{
				"label": _("Visitor Operations"),
				"items": ["Visitor Pass", "Visitor Incident", "Visitor Checkpoint Log"],
			},
		],
	}
