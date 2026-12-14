"""Change the Total Sale Value of a Flat Booking after it was submitted.

The field is made "Allow on Submit" (kept by after_migrate). Only the roles in PRICE_ROLES may change it. When it changes, GST,
Total with GST and the installments that are still untouched (Pending, nothing received) are recalculated so the schedule always adds up:
  sum(installments) + booking amount = Total with GST. Paid and partly paid installments are never changed.
The Sales Invoice is a separate accounting document and is not changed here.
"""

import frappe
from frappe import _
from frappe.utils import flt

PRICE_ROLES = {"SRC Finance Head", "SRC Booking Executive", "SRC MD", "System Manager"}


def ensure_property():
	if frappe.db.exists("DocType", "Flat Booking"):
		frappe.make_property_setter(
			{"doctype": "Flat Booking", "fieldname": "total_sale_value", "property": "allow_on_submit", "value": 1, "property_type": "Check"}
		)
		frappe.clear_cache(doctype="Flat Booking")


def _changed(doc):
	before = doc.get_doc_before_save()
	return bool(before) and flt(before.total_sale_value, 2) != flt(doc.total_sale_value, 2)


def _plan(doc):
	"""The new money fields and the new amount for each untouched installment. Raises if the new price cannot fit the schedule."""
	total = flt(doc.total_sale_value, 2)
	if total <= 0:
		frappe.throw(_("Total Sale Value must be greater than zero"))
	gst = flt(total * flt(doc.gst_rate) / 100, 2)
	with_gst = flt(total + gst, 2)
	untouched = [r for r in doc.installments if r.status == "Pending" and not flt(r.amount_received)]
	kept = sum(flt(r.amount_due) for r in doc.installments if r not in untouched)
	remaining = flt(with_gst - flt(doc.booking_amount) - kept, 2)
	if not untouched:
		frappe.throw(_("Every installment is already paid or part paid, so the price cannot be changed here. Add an installment or car parking charge instead."))
	if remaining < 0:
		frappe.throw(_("The new price is lower than what is already due or paid on this booking"))
	share = flt(remaining / len(untouched), 2)
	dues = {r.name: (share if i < len(untouched) - 1 else flt(remaining - share * (len(untouched) - 1), 2)) for i, r in enumerate(untouched)}
	return gst, with_gst, dues


def guard(doc, method=None):
	"""before_update_after_submit"""
	if not _changed(doc):
		return
	if not PRICE_ROLES & set(frappe.get_roles()):
		frappe.throw(_("Only {0} can change the Total Sale Value of a submitted booking.").format(", ".join(sorted(PRICE_ROLES))), frappe.PermissionError)
	_plan(doc)


def recalculate(doc, method=None):
	"""on_update_after_submit"""
	if not _changed(doc):
		return
	gst, with_gst, dues = _plan(doc)
	for name, due in dues.items():
		frappe.db.set_value("Flat Installment", name, "amount_due", due, update_modified=False)
	total_due = sum(dues.get(r.name, flt(r.amount_due)) for r in doc.installments)
	frappe.db.set_value(
		"Flat Booking", doc.name,
		{"gst_amount": gst, "total_with_gst": with_gst, "total_outstanding": max(0, flt(total_due + flt(doc.booking_amount) - flt(doc.total_received), 2))},
		update_modified=False,
	)
	doc.reload()
	frappe.msgprint(_("Total Sale Value updated. GST and the unpaid installments were recalculated."), alert=True)
