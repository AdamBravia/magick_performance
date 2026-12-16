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


def _allowed(doc, user):
	user = user or frappe.session.user
	if _is_hr(user):
		return True
	employee = doc.get("employee")
	if user in (doc.get("owner"), doc.get("employee_user"), _employee_user(employee)):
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
	companies = set(frappe.get_all("Employee", filters={"user_id": user}, pluck="company"))
	return doc.get("company") in companies
