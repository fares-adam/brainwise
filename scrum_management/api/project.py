
import frappe

@frappe.whitelist(methods=['GET'])
def get_project(name=None):
    if name:
        return frappe.get_doc("Project", name).as_dict()
    else:
        return frappe.get_all("Project", fields=["name", "company", "department", "project_name", "expected_start_date", "expected_end_date"])

@frappe.whitelist(methods=['POST'])
def create_project(**kwargs):
    proj = frappe.get_doc({"doctype": "Project", **kwargs})
    proj.insert()
    frappe.db.commit()
    return proj.as_dict()

@frappe.whitelist(methods=[ 'PATCH'])
def update_project(name, **kwargs):
    proj = frappe.get_doc("Project", name)
    proj.update(kwargs)
    proj.save()
    frappe.db.commit()
    return proj.as_dict()

@frappe.whitelist(methods=['DELETE'])
def delete_project(name):
    frappe.delete_doc("Project", name)
    frappe.db.commit()
    return {"status": "success", "message": f"Project {name} deleted."}
