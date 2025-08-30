
import frappe

@frappe.whitelist(methods=['GET'])
def get_department(name=None):
    if name:
        return frappe.get_doc("Department", name).as_dict()
    else:
        return frappe.get_all("Department", fields=["name", "company", "department_name", "custom_number_of_employees", "custom_number_of_projects"])

@frappe.whitelist(methods=['POST'])
def create_department(**kwargs):
    dept = frappe.get_doc({"doctype": "Department", **kwargs})
    dept.insert()
    frappe.db.commit()
    return dept.as_dict()

@frappe.whitelist(methods=['PUT', 'PATCH'])
def update_department(name, **kwargs):
    dept = frappe.get_doc("Department", name)
    dept.update(kwargs)
    dept.save()
    frappe.db.commit()
    return dept.as_dict()

@frappe.whitelist(methods=['DELETE'])
def delete_department(name):
    frappe.delete_doc("Department", name)
    frappe.db.commit()
    return {"status": "success", "message": f"Department {name} deleted."}
