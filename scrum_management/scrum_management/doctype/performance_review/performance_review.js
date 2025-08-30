frappe.ui.form.on('Performance Review', {
    refresh(frm) {
        // Disable save if not new and unchanged
        if(!frm.is_new() && !frm.is_dirty()) {
            frm.disable_save();
        } else {
            frm.enable_save();
        }
         frm.set_query('scrum_manager', () => {
            return {
                filters: {
                    'custom_role_type': 'Scrum Manager'
                }
            };
        });

        // --------- Pending Review → Review Scheduled -------------
        if(!frm.is_new() && frm.doc.status === 'Pending Review' &&
           (frappe.user.has_role('Scrum Manager') || frappe.user.has_role('Administrator'))) {
            frm.add_custom_button(__('Schedule'), () => {
                let d = new frappe.ui.Dialog({
                    title: 'Schedule Review',
                    fields: [
                        {fieldtype: 'Date', label: 'Review Date', fieldname: 'review_date', reqd: 1},
                        {fieldtype: 'Time', label: 'Time Slot', fieldname: 'time_slot', reqd: 1}
                    ],
                    primary_action_label: 'Schedule',
                    primary_action(values) {
                        frm.set_value('review_date', values.review_date + ' ' + values.time_slot);
                        frm.set_value('status', 'Review Scheduled');
                        frm.save().then(() => d.hide());
                    }
                });
                d.show();
            });
        }

        // --------- Review Scheduled → Add Feedback -------------
        if(frm.doc.status === 'Review Scheduled' && 
           (frappe.user.has_role('Scrum Manager') || frappe.user.has_role('Administrator'))) {
            frm.add_custom_button(__('Reschedule'), () => {
                let d = new frappe.ui.Dialog({
                    title: 'Schedule Review',
                    fields: [
                        {fieldtype: 'Date', label: 'Review Date', fieldname: 'review_date', reqd: 1},
                        {fieldtype: 'Time', label: 'Time Slot', fieldname: 'time_slot', reqd: 1}
                    ],
                    primary_action_label: 'Schedule',
                    primary_action(values) {
                        frm.set_value('review_date', values.review_date + ' ' + values.time_slot);
                        frm.set_value('status', 'Review Scheduled');
                        frm.save().then(() => d.hide());
                    }
                });
                d.show();
            });
            frm.add_custom_button(__('Add Feedback'), () => {
                let d = new frappe.ui.Dialog({
                    title: 'Add Feedback',
                    fields: [
                        {fieldtype: 'Text', label: 'Feedback', fieldname: 'feedback', reqd: 1}
                    ],
                    primary_action_label: 'Save Feedback',
                    primary_action(values) {
                        frm.set_value('feedback', values.feedback);
                        frm.set_value('status', 'Feedback Provided'); // status updated here
                        frm.save().then(() => d.hide());
                    }
                });
                d.show();
            });
        }

        // --------- Feedback Provided → Submit to Management -------------
        if(frm.doc.status === 'Feedback Provided' && 
           (frappe.user.has_role('Administrator') || frappe.user.has_role('Scrum Manager'))) {
            if(frm.doc.feedback){
            frm.add_custom_button(__('Edit Feedback'), () => {
                let d = new frappe.ui.Dialog({
                    title: 'Edit Feedback',
                    fields: [
                        {fieldtype: 'Text', label: 'Feedback', fieldname: 'feedback', reqd: 1, default: frm.doc.feedback || ''}
                    ],
                    primary_action_label: 'Submit Feedback',
                    primary_action(values) {
                        frm.set_value('feedback', values.feedback);
                        frm.set_value('status', 'Feedback Provided');
                        frm.save().then(() => d.hide());
                    }
                });
                d.show();
            });
        }
            frm.add_custom_button(__('Submit to Management'), () => {
                if(!frm.doc.scrum_manager) {
                    frappe.msgprint(__('Please assign a Manager before submitting for approval.'));
                    return;
                }
                frm.set_value('status', 'Under Approval');
                frm.save();
            });
        }

        // --------- Under Approval → Review Approved / Rejected -------------
        if(frm.doc.status === 'Under Approval' && 
           (frappe.user.has_role('Administrator') || frappe.user.has_role('Tech Lead'))) {
            frm.add_custom_button(__('Approve'), () => {
                frm.set_value('status', 'Review Approved');
                frm.save();
            });
            
            frm.add_custom_button(__('Reject'), () => {
              let d = new frappe.ui.Dialog({
            title: 'Manager Rejection Notes',
            fields: [
                {fieldtype: 'Small Text', label: "Manager's Notes", fieldname: 'manager_notes', reqd: 1}
            ],
            primary_action_label: 'Submit Rejection',
            primary_action(values) {
                frm.set_value('manager_notes', values.manager_notes);
                frm.set_value('status', 'Review Rejected');
                frm.save().then(() => d.hide());
            }
        });
        d.show();
    });
        }

        // --------- Review Rejected → Feedback Provided -------------
       if(frm.doc.status === 'Review Rejected' && frappe.user.has_role('Scrum Manager')) {
        frm.add_custom_button(__('Edit Feedback'), () => {
        let d = new frappe.ui.Dialog({
            title: 'Edit Feedback',
            fields: [
                {fieldtype: 'Text', label: 'Feedback', fieldname: 'feedback', reqd: 1, default: frm.doc.feedback || ''}
            ],
            primary_action_label: 'Submit Feedback',
            primary_action(values) {
                frm.set_value('feedback', values.feedback);
                frm.set_value('status', 'Feedback Provided');
                frm.save().then(() => d.hide());
            }
        });
        d.show();
    });
}
    }
});
