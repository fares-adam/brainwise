import frappe

def assign_permissions_on_create(doc_name, method=None):
    """
    Automatically assign user permissions for Manager and Employee roles
    """
    doc = frappe.get_doc("User", doc_name)
    user_email = doc.name  # user email
    
    # Admin role does not require user permissions
    roles = [r.role for r in doc.roles]
    if "Admin" in roles:
        return
    
    # -------------------- MANAGER --------------------
    if "Scrum Manager" in roles:
        print(doc)
        company = frappe.db.get_value("Employee", {"user_id": user_email}, "company")
        # doc = frappe.db.get_all("Employee", {"user_id":user_email})[0]

        department = frappe.db.get_value("Employee", {"user_id": user_email}, "department") if company else None
        
        # Assign company permission
        _add_user_permission(user_email, "Company", company)
        
        # Assign department permission
        if department:
            _add_user_permission(user_email, "Department", department)
        
        # Assign employee permission for all employees in assigned departments
        if company:
            employees = frappe.get_all(
                "Employee",
                filters={"company": company, "department": department} if department else {"company": company},
                fields=["name"]
            )
            for emp in employees:
                _add_user_permission(user_email, "Employee", emp.name)
        
        # Assign project permission for projects in assigned company/department
        # projects = frappe.get_all(
        #    "Project",
        #     filters={"company": company, "department": department} if department else {"company": company},
        #     fields=["name"]
        # ) 
        # for proj in projects:
        #     _add_user_permission(user_email, "Project", proj.name)
    
    # -------------------- EMPLOYEE --------------------
    if "Software Developer" in roles:
        # Try to find the linked Employee record for this user
        emp = frappe.get_all("Employee", filters={"user_id": user_email}, fields=["name","department"])
        department = emp[0].department if emp else None
        if emp:
            _add_user_permission(user_email, "Employee", emp[0].name)
            _add_user_permission(user_email, "Department", emp[0].department)
            # Assign project permissions for assigned projects
            # project_links = frappe.get_all(
            # "Assigned Employee",
            # filters={"employee": emp[0].name},
            # fields=["parent"]
            # )
            # for pl in project_links:
            #     _add_user_permission(user_email, "Project", pl.parent)

    frappe.db.commit()
    frappe.msgprint(f"User permissions assigned automatically for {user_email}" , alert = True)


def _add_user_permission(user_email, allow, for_value):
    """Helper function to create User Permission if it doesn't exist"""
    if not for_value:
        return
    if not frappe.db.exists("User Permission", {"user": user_email, "allow": allow, "for_value": for_value}):
        perm = frappe.get_doc({
            "doctype": "User Permission",
            "user": user_email,
            "allow": allow,
            "for_value": for_value,
            "apply_to_all_doctypes": 0
        })
        perm.insert(ignore_permissions=True)




def assign_permissions_on_project_update(doc, method=None):
    """
    Assign user permissions for all employees in the project after form is saved.
    """
    # Make sure the table exists and has entries
    if not hasattr(doc, "custom_assigned_employees") or not doc.custom_assigned_employees:
        return

    # Assign permissions to all listed employees
    for row in doc.custom_assigned_employees:
        emp_name = row.employee  # assuming your child table has 'employee' field
        user_email = frappe.db.get_value("Employee", emp_name, "user_id")
        if user_email:
            _add_user_permission(user_email, "Project", doc.name)

    frappe.db.commit()

def project_permission_query_conditions(user):
    if not user:
        user = frappe.session.user

    roles = frappe.get_roles(user)

    # Managers can see all projects in their company/department
    if "Scrum Manager" in roles:
        emp = frappe.get_all("Employee", filters={"user_id": user}, fields=["company", "department"])
        if emp:
            conditions = []
            if emp[0].company:
                conditions.append(f"tabProject.company = '{emp[0].company}'")
            if emp[0].department:
                conditions.append(f"tabProject.department = '{emp[0].department}'")
            return " AND ".join(conditions)

    # Employees can only see projects they are assigned to
    if "Software Developer" in roles:
        emp = frappe.get_all("Employee", filters={"user_id": user}, fields=["name"])
        if emp:
            emp_name = emp[0].name
            # Filter projects based on Assigned Employee child table
            return f"""
                tabProject.name IN (
                    SELECT parent FROM `tabAssigned Employee` WHERE employee = '{emp_name}'
                )
            """
        
        # Default: no restrictions
        return None
