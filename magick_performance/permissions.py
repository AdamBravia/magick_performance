"""Per-record permission for Magick Performance (B2, 2026-12-16).

Frappe calls these for single records (open by address, REST API, save). They can only deny. Without
them every Line Manager could open and save every evaluation and goal sheet by its name, because the
Permission Query server scripts only filter lists.

Allowed: Administrator, HR Manager, System Manager, the record's employee (its user or the record's
owner), and the employee's line manager as the Employee record says (Reports To, then that user).
"""
import frappe

HR_ROLES = {"HR Manager", "System Manager"}


def _is_hr(user):
	return user == "Administrator" or bool(HR_ROLES & set(frappe.get_roles(user)))


def _employee_user(employee):
	return frappe.db.get_value("Employee", employee, "user_id") if employee else None


def _manager_user(employee):
	reports_to = frappe.db.get_value("Employee", employee, "reports_to") if employee else None
	return frappe.db.get_value("Employee", reports_to, "user_id") if reports_to else None


def _stored(doc, fields):
	"""Pass 3 (R5, 2026-12-17): for a saved record the values come from the database, not from the record as
	the caller sent it. On a write (frappe.client.set_value / save) Frappe checks the changed record, so a caller
	could put their own user into employee_user (or another employee) and pass the check."""
	name = doc.get("name")
	stored = frappe.db.get_value(doc.doctype, name, fields, as_dict=True) if name else None
	return stored or frappe._dict({f: doc.get(f) for f in fields})


def _allowed(doc, user):
	user = user or frappe.session.user
	if _is_hr(user):
		return True
	stored = _stored(doc, ["employee", "owner"])
	employee = stored.employee
	if user in (stored.owner, _employee_user(employee)):
		return True
	return bool(employee) and user == _manager_user(employee)


def evaluation_has_permission(doc, ptype=None, user=None, debug=False):
	return _allowed(doc, user)


def kra_has_permission(doc, ptype=None, user=None, debug=False):
	return _allowed(doc, user)


def settings_has_permission(doc, ptype=None, user=None, debug=False):
	"""F14 (2026-12-16): a non-HR user may open only the Performance Settings of their own company
	(the appraisee list names everyone in the cycle)."""
	user = user or frappe.session.user
	if _is_hr(user):
		return True
	# R11 (pass 3, 2026-12-17): HR User reads the settings of every company, as the list (Permission Query)
	# shows them; before this the list showed other companies' settings that then refused to open. HR User
	# has no write right on Performance Settings, and this hook cannot grant one.
	if "HR User" in frappe.get_roles(user):
		return True
	companies = set(frappe.get_all("Employee", filters={"user_id": user}, pluck="company"))
	return _stored(doc, ["company"]).company in companies

def docshare_validate(doc, method=None):
	"""Claim 8 (2026-12-17): a share or an Assign To opens a record even when the checks above say no
	(Frappe looks at shares after the permission hooks). So a goal sheet, an evaluation or the settings may
	only be shared with someone who may open it anyway: HR, the employee, or the employee's line manager
	(for settings: a user of the same company). Shares with everyone are refused."""
	checks = {
		"Performance Evaluation": evaluation_has_permission,
		"KRA and Goal Setup": kra_has_permission,
		"Performance Settings": settings_has_permission,
	}
	check = checks.get(doc.share_doctype)
	if not check or not doc.share_name:
		return
	if doc.everyone or not doc.user:
		frappe.throw(frappe._("A {0} cannot be shared with everyone.").format(frappe._(doc.share_doctype)), frappe.PermissionError)
	target = frappe.get_doc(doc.share_doctype, doc.share_name)
	if not check(target, user=doc.user):
		frappe.throw(
			frappe._("{0} may not see {1} {2}: only HR, the employee and their line manager can.").format(
				doc.user, frappe._(doc.share_doctype), doc.share_name
			),
			frappe.PermissionError,
		)
