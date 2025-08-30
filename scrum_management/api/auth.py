import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def login(email, password):
    if not email or not password:
        frappe.throw(_("Email and password are required"))

    # Use login manager
    from frappe.auth import LoginManager

    try:
        lm = LoginManager()
        lm.authenticate(user=email, pwd=password)
        lm.post_login()

        frappe.local.response["message"] = {
            "message": "Login successful",
            "user": frappe.get_doc("User", email).as_dict()
        }

    except frappe.AuthenticationError:
        frappe.throw(_("Invalid credentials"))
