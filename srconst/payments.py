"""Collect a booking amount or an installment on a Flat Booking, in the customer's mode of payment.

Replaces the "Create Flat Booking Payment API" Server Script (always Cash). Creates and submits one Payment Entry; the existing
Payment Entry Server Scripts (Update Flat Installment, ...) then do the rest exactly as before.
"""

import frappe
from frappe import _
from frappe.utils import flt, getdate, nowdate

# the modes a Flat Installment row can record (its "Payment Mode" Select)
MODES = ("Cash", "Cheque", "Bank Transfer", "UPI", "Demand Draft")


def _account_for(mode, company):
	"""The account the money lands in: the one set on the Mode of Payment for this company."""
	acc = frappe.db.get_value("Mode of Payment Account", {"parent": mode, "company": company}, "default_account")
	if not acc and mode == "Cash":
		acc = frappe.db.get_value("Account", {"account_name": "Cash", "company": company, "is_group": 0}, "name")
	if not acc:
		frappe.throw(_("No account is set for {0}. Ask an administrator to add one in Mode of Payment > {0} > Accounts.").format(mode))
	return acc


@frappe.whitelist(methods=["POST"])
def collect_payment(flat_booking, amount, remarks="", mode_of_payment="Cash", is_booking_amount=0, reference_no=None, reference_date=None, posting_date=None):
	b = frappe.get_doc("Flat Booking", flat_booking)
	b.check_permission("read")
	amount = flt(amount)
	if amount <= 0:
		frappe.throw(_("Enter a valid amount"))
	if mode_of_payment not in MODES:
		frappe.throw(_("Payment mode must be one of: {0}").format(", ".join(MODES)))
	if b.docstatus != 1:
		frappe.throw(_("Flat Booking {0} is not submitted").format(flat_booking))
	if mode_of_payment != "Cash" and not (reference_no and reference_date):
		frappe.throw(_("Enter the reference number and date (cheque no., UTR or transaction id) for {0}").format(mode_of_payment))
	posting_date = getdate(posting_date or nowdate())
	if posting_date > getdate(nowdate()):
		frappe.throw(_("Payment date cannot be in the future"))
	if not b.sales_invoice or frappe.db.get_value("Sales Invoice", b.sales_invoice, "docstatus") != 1:
		frappe.throw(_("Please create and submit the Sales Invoice first."))

	debtors = frappe.db.get_value("Account", {"account_name": "Debtors", "company": b.company}, "name")
	if not debtors:
		frappe.throw(_("No Debtors account found for {0}").format(b.company))
	currency = frappe.get_cached_value("Company", b.company, "default_currency")
	pe = frappe.get_doc(
		{
			"doctype": "Payment Entry",
			"payment_type": "Receive",
			"party_type": "Customer",
			"party": b.customer,
			"company": b.company,
			"posting_date": posting_date,
			"mode_of_payment": mode_of_payment,
			"paid_from": debtors,
			"paid_to": _account_for(mode_of_payment, b.company),
			"paid_from_account_currency": currency,
			"paid_to_account_currency": currency,
			"paid_amount": amount,
			"received_amount": amount,
			"source_exchange_rate": 1,
			"target_exchange_rate": 1,
			"project_cost_center": b.cost_center,
			"payment_remarks": remarks,
			"flat_booking_ref": flat_booking,
		}
	)
	if mode_of_payment != "Cash":
		pe.reference_no = reference_no
		pe.reference_date = reference_date
	mobile = frappe.db.get_value("Customer", b.customer, "mobile_number")
	if mobile:
		pe.customer_mobile = mobile
	si = frappe.db.get_value("Sales Invoice", b.sales_invoice, ["outstanding_amount", "due_date", "grand_total"], as_dict=True)
	allocated = min(amount, flt(si.outstanding_amount))
	if allocated > 0:
		pe.append(
			"references",
			{"reference_doctype": "Sales Invoice", "reference_name": b.sales_invoice, "due_date": si.due_date, "total_amount": si.grand_total, "outstanding_amount": si.outstanding_amount, "allocated_amount": allocated},
		)
	pe.flags.ignore_permissions = True
	pe.insert()
	pe.submit()
	return _("Payment Entry {0} created and submitted").format(pe.name)
