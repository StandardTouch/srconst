app_name = "srconst"
app_title = "Sr construction "
app_publisher = "ameer"
app_description = "Sr construction app"
app_email = "ameer@standardtouch.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "srconst",
# 		"logo": "/assets/srconst/logo.png",
# 		"title": "Sr construction ",
# 		"route": "/srconst",
# 		"has_permission": "srconst.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/srconst/css/srconst.css"
# app_include_js = "/assets/srconst/js/srconst.js"

# include js, css files in header of web template
# web_include_css = "/assets/srconst/css/srconst.css"
# web_include_js = "/assets/srconst/js/srconst.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "srconst/public/scss/website"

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
# app_include_icons = "srconst/public/icons.svg"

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
# 	"methods": "srconst.utils.jinja_methods",
# 	"filters": "srconst.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "srconst.install.before_install"
# after_install = "srconst.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "srconst.uninstall.before_uninstall"
# after_uninstall = "srconst.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "srconst.utils.before_app_install"
# after_app_install = "srconst.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "srconst.utils.before_app_uninstall"
# after_app_uninstall = "srconst.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "srconst.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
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

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"srconst.tasks.all"
# 	],
# 	"daily": [
# 		"srconst.tasks.daily"
# 	],
# 	"hourly": [
# 		"srconst.tasks.hourly"
# 	],
# 	"weekly": [
# 		"srconst.tasks.weekly"
# 	],
# 	"monthly": [
# 		"srconst.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "srconst.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "srconst.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "srconst.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["srconst.utils.before_request"]
# after_request = ["srconst.utils.after_request"]

# Job Events
# ----------
# before_job = ["srconst.utils.before_job"]
# after_job = ["srconst.utils.after_job"]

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
# 	"srconst.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Site Showcase: make sure the production roles can open the page after every migrate
after_migrate = ["srconst.showcase_setup.after_migrate"]

# Site Showcase: tell open pages when the inventory changes, wherever the change came from
doc_events = {
	"Flat": {
		"validate": "srconst.flat_showcase.validate_flat",
		"after_insert": "srconst.showcase_sync.flat_changed",
		"on_update": "srconst.showcase_sync.flat_changed",
		"on_trash": "srconst.showcase_sync.flat_changed",
	},
	"Building": {"after_insert": "srconst.showcase_sync.building_changed", "on_update": "srconst.showcase_sync.building_changed", "on_trash": "srconst.showcase_sync.building_changed"},
	"Flat Booking": {"on_submit": "srconst.showcase_sync.booking_changed", "on_cancel": "srconst.showcase_sync.booking_changed", "before_update_after_submit": "srconst.booking_price.guard", "on_update_after_submit": ["srconst.booking_price.recalculate", "srconst.showcase_sync.booking_changed"]},
	"Flat Booking Cancellation": {"on_submit": "srconst.showcase_sync.booking_changed"},
	"Payment Entry": {"on_submit": "srconst.showcase_sync.payment_changed", "on_cancel": "srconst.showcase_sync.payment_changed"},
	"Customer": {"onload": "srconst.customer_reminders.onload"},
}

# The "Showcase (web view)" section of the Flat form: a button to open the flat on the page
doctype_js = {"Flat": "public/js/flat_showcase.js"}
