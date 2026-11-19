frappe.ui.form.on("Visit", {
	refresh(frm) {
		if (frm.is_new()) return;
		if (["Draft", "Pending Approval"].includes(frm.doc.visit_status)) {
			frm.add_custom_button(__("Submit for Approval"), () => {
				frappe.call({
					method: "st_visitor_mgmt.st_visitor_mgmt.services.approval.submit_for_approval",
					args: { visit_name: frm.doc.name },
					freeze: true,
					callback() { frm.reload_doc(); },
				});
			});
		}
		if (frm.doc.visit_status === "Approved") {
			frm.add_custom_button(__("Check In"), () => set_visit_status(frm, "check_in"));
		}
		if (frm.doc.visit_status === "Checked In") {
			frm.add_custom_button(__("Check Out"), () => set_visit_status(frm, "check_out"));
		}
	},
});

function set_visit_status(frm, method) {
	frappe.call({
		method: "st_visitor_mgmt.st_visitor_mgmt.doctype.visit.visit." + method,
		args: { name: frm.doc.name },
		freeze: true,
		callback() { frm.reload_doc(); },
	});
}
