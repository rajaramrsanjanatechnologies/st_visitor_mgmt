frappe.ui.form.on("Visitor Invitation", {
	refresh(frm) {
		if (!frm.is_new() && !frm.doc.visitor && ["Draft", "Approved"].includes(frm.doc.status)) {
			frm.add_custom_button(__("Check In Visitor"), () => {
				frappe.call({
					method: "st_visitor_mgmt.st_visitor_mgmt.doctype.visitor.visitor.convert_invitation",
					args: { invitation: frm.doc.name },
					freeze: true,
					callback(r) { frappe.set_route("Form", "Visitor", r.message); },
				});
			});
		}
	},
});
