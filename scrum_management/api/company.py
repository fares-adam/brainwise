
import frappe
from frappe import _

@frappe.whitelist(methods=['GET'])
def get_company(name=None):
    """Retrieve a single company or list all companies"""
    if name:
        return frappe.get_doc("Company", name).as_dict()
    else:
        return frappe.get_all("Company", fields=["name", "company_name", "custom_number_of_departments", "custom_number_of_employees", "custom_number_of_projects"])

@frappe.whitelist(methods=['POST'])
def create_company(**kwargs):
    """Create a new company"""
    company = frappe.get_doc({
        "doctype": "Company",
        **kwargs
    })
    company.insert()
    frappe.db.commit()
    return company.as_dict()

@frappe.whitelist(methods=['PUT', 'PATCH'])
def update_company(name, **kwargs):
    """Update an existing company"""
    company = frappe.get_doc("Company", name)
    company.update(kwargs)
    company.save()
    frappe.db.commit()
    return company.as_dict()

@frappe.whitelist(methods=['DELETE'])
def delete_company(name):
    """Delete a company"""
    frappe.delete_doc("Company", name)
    frappe.db.commit()
    return {"status": "success", "message": f"Company {name} deleted."}
