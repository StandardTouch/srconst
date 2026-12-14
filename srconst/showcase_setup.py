"""Keeps the Site Showcase page reachable by exactly the roles in ROLES.

Standard pages get their roles reset from the page JSON on every migrate, so the production roles are re-added
after each migrate. A role that does not exist on a site (for example a fresh dev site) is skipped.
"""

import frappe

PAGE = "site-showcase"
ROLES = ["System Manager", "Site Showcase User"]  # exactly these may open the page: give "Site Showcase User" to whoever needs it


def ensure_page_roles():
	if not frappe.db.exists("Page", PAGE):
		return
	page = frappe.get_doc("Page", PAGE)
	have = {r.role for r in page.roles}
	added = []
	for role in ROLES:
		if role not in have and frappe.db.exists("Role", role):
			page.append("roles", {"role": role})
			added.append(role)
	removed = [r.role for r in page.roles if r.role not in ROLES]  # any other role (added by hand or by an old release) is taken off
	page.roles = [r for r in page.roles if r.role in ROLES]
	if added or removed:
		page.save(ignore_permissions=True)
	return added


def after_migrate():
	ensure_page_roles()
	from srconst import flat_showcase

	if flat_showcase.ensure_fields():  # the Showcase section on the Flat form, then positions for the flats that have none
		flat_showcase.backfill_positions()

	from srconst import customer_reminders

	customer_reminders.ensure_fields()

	from srconst import parking

	parking.ensure_fields()

	from srconst import booking_price

	booking_price.ensure_property()
