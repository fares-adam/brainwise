
import frappe

@frappe.whitelist(methods=['GET'])
def get_employee(name=None):
    if name:
        return frappe.get_doc("Employee", name).as_dict()
    else:
        return frappe.get_all("Employee", fields=["name", "company", "department", "employee_name", "custom_role_type", "date_of_joining"])

@frappe.whitelist(methods=['POST'])
def create_employee(**kwargs):
    emp = frappe.get_doc({"doctype": "Employee", **kwargs})
    emp.insert()
    frappe.db.commit()
    return emp.as_dict()

@frappe.whitelist(methods=['PUT', 'PATCH'])
def update_employee(name, **kwargs):
    emp = frappe.get_doc("Employee", name)
    emp.update(kwargs)
    emp.save()
    frappe.db.commit()
    return emp.as_dict()

@frappe.whitelist(methods=['DELETE'])
def delete_employee(name):
    frappe.delete_doc("Employee", name)
    frappe.db.commit()
    return {"status": "success", "message": f"Employee {name} deleted."}
