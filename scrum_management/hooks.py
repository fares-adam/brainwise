app_name = "scrum_management"
app_title = "Scrum Management"
app_publisher = "fares"
app_description = "description"
app_email = "fares.adam.12@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "scrum_management",
# 		"logo": "/assets/scrum_management/logo.png",
# 		"title": "Scrum Management",
# 		"route": "/scrum_management",
# 		"has_permission": "scrum_management.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/scrum_management/css/scrum_management.css"
# app_include_js = "/assets/scrum_management/js/scrum_management.js"

# include js, css files in header of web template
# web_include_css = "/assets/scrum_management/css/scrum_management.css"
# web_include_js = "/assets/scrum_management/js/scrum_management.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "scrum_management/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "scrum_management/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "scrum_management.utils.jinja_methods",
# 	"filters": "scrum_management.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "scrum_management.install.before_install"
# after_install = "scrum_management.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "scrum_management.uninstall.before_uninstall"
# after_uninstall = "scrum_management.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "scrum_management.utils.before_app_install"
# after_app_install = "scrum_management.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "scrum_management.utils.before_app_uninstall"
# after_app_uninstall = "scrum_management.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "scrum_management.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

permission_query_conditions = {
     "Project": "scrum_management.events.user.project_permission_query_conditions"
	# "Event": ""Project": "crum_management.events.user.project_permission_query_conditions",
}
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"User": {
        # "after_insert": "scrum_management.events.user.assign_permissions_on_create"
    },
    "Department": {
        "after_insert": "scrum_management.events.calculation.update_department_count",
        "on_update": "scrum_management.events.calculation.update_department_count",
        "on_trash": "scrum_management.events.calculation.update_department_count"
    },
    "Employee": {
        "after_insert": [
            "scrum_management.events.employee.enqueue_user_creation",
            "scrum_management.events.calculation.update_employee_counts",
            # "scrum_management.events.employee.assign_roles_after_insert"
        ],
        "on_update": "scrum_management.events.calculation.update_employee_counts",
        "on_trash": "scrum_management.events.calculation.update_employee_counts"
    },
    "Project": {
        "after_insert": "scrum_management.events.calculation.update_project_counts",
        "on_update": "scrum_management.events.calculation.update_project_counts"
    }

	# "*": {
	# 	"on_update": "method",
	# 	"on_cancel": "method",
	# 	"on_trash": "method"
	# }
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	# "all": [
	# 	# "scrum_management.tasks.all"
	# # ],
	"daily": [
		"scrum_management.events.calculation.update_days_employed_daily",
	]
	# # "hourly": [
	# # 	"scrum_management.tasks.hourly"
	# ],
	# "weekly": [
	# 	"scrum_management.tasks.weekly"
	# ],
	# "monthly": [
	# 	"scrum_management.tasks.monthly"
	# ],
}

# Testing
# -------

# before_tests = "scrum_management.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "scrum_management.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "scrum_management.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["scrum_management.utils.before_request"]
# after_request = ["scrum_management.utils.after_request"]

# Job Events
# ----------
# before_job = ["scrum_management.utils.before_job"]
# after_job = ["scrum_management.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"scrum_management.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
fixtures = [
    "Custom Field",
    "Custom DocPerm"
    "",
     {
        "doctype": "Role",
        "filters": [
            ["name", "in", ["Scrum Manager", "Tech Lead", "Software Developer"]]  # <-- Your custom roles
        ]
    },
    "Workflow",
    "Print Format",
    "Report"
]
