import frappe
from frappe.utils import today, date_diff

def update_department_count(doc,method):
    """update total departments for a company whenever a Department is created or updated."""
    if not doc.company:
        return
    count = frappe.db.count("Department", {"company": doc.company})
    frappe.db.set_value("Company", doc.company, "custom_number_of_departments", count)
    frappe.logger().info("✅ Doc Event Triggered!")
    frappe.logger().debug(f"Doc Name: {doc.name}, count: {count}")



def update_employee_counts(doc,method):
    """update total employees for both company and department."""
    if not doc.company or not doc.department:
        return

    #  per company
    total_employees_company = frappe.db.count("Employee", {"company": doc.company})
    frappe.db.set_value("Company", doc.company, "custom_number_of_employees", total_employees_company)

    #  per department
    total_employees_dept = frappe.db.count("Employee", {"department": doc.department})
    frappe.db.set_value("Department", doc.department, "custom_number_of_employees", total_employees_dept)



def update_project_counts(doc,method):
    """update total projects for both company and department."""
    print("HERE")
    if not doc.company or not doc.department:
        return

    #  per company
    total_projects_company = frappe.db.count("Project", {"company": doc.company})
    frappe.db.set_value("Company", doc.company, "custom_number_of_projects", total_projects_company)

    #  per department
    total_projects_dept = frappe.db.count("Project", {"department": doc.department})
    frappe.db.set_value("Department", doc.department, "custom_number_of_projects", total_projects_dept)


def update_days_employed_daily():
    print("hereeeeee")
    employees = frappe.get_all("Employee", filters={"status": "Active"}, fields=["name","date_of_joining"])
    for e in employees:
        doj = e.date_of_joining or today()
        days = date_diff(today(), doj)
        frappe.db.set_value("Employee", e.name, "days_employed", days)
    frappe.db.commit()