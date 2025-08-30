import frappe

def enqueue_user_creation(doc, method=None):
    """
    Enqueue User creation after Employee is fully committed.
    """
    # Ensure enqueue runs only after commit
    frappe.enqueue(
        "scrum_management.events.employee.create_user_after_employee",
        # queue="short",
        is_async=True,
        enqueue_after_commit=True,
        employee_name=doc.name,
        now=True  
    )
    
import frappe

def create_user_after_employee(employee_name=None, **kwargs):
    """
    Create User for Employee after DB commit so all fields exist.
    """
    if not employee_name:
        return

    emp = frappe.get_doc("Employee", employee_name)

    # Skip if user already exists
    if emp.user_id:
        return

    user_email = emp.company_email or f"{emp.employee_name.replace(' ', '').lower()}@brainwise.com"
    
    if not frappe.db.exists("User", user_email):
        user = frappe.get_doc({
            "doctype": "User",
            "email": user_email,
            "first_name": emp.first_name,
            "last_name": emp.last_name,
            "enabled": 1,
            "send_welcome_email": 0
        })
        user.append("roles", {"role": emp.custom_role_type})
        user.new_password = "Brainwise123"
        user.flags.force_password_reset = True
        user.insert(ignore_permissions=True)

    # Link User back to Employee
    frappe.db.set_value("Employee", emp.name, "user_id", user_email)
    frappe.db.commit()
    frappe.msgprint(f"User created for Employee {emp.name}: {user_email}", alert=True)
    user_doc = frappe.get_doc("User", user_email)

    frappe.enqueue(
    "scrum_management.events.user.assign_permissions_on_create",
    queue="short",
    is_async=True,
    enqueue_after_commit=True,
    doc_name=user_doc.name,
    now=True
)
