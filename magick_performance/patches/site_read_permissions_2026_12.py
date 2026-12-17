"""Release 3 (17 Dec 2026): read rights the forms and reports of this app need from Frappe itself.

Found on testerp (17 Dec 2026) and read on production with GET the same day:
- Kanban Board: the list views of many pages read it. Frappe gives read to "Desk User"; sites that added their
  own rows for this doctype (testerp, production) lost that row, so ordinary users get "does not have doctype
  access via role permission for document Kanban Board" on many pages.
- Workflow: the Actions menu reads the workflow of the document. testerp gives read only to the System Manager
  roles, so every Actions click by an employee or manager stopped with "No permission for Workflow".
- Report: a report page reads the Report record. testerp gives read only to the System Manager roles and
  Accounts Manager, production also to HR User, Stock User; HR Manager and Line Manager need it for the four
  reports of this app.
- Flow Model and Flow Agent (only where the Flow app is installed, e.g. testerp): Flow gives read to "All"; the
  site's own rows dropped it, so a "Not permitted ... Flow Model" (or "... Flow Agent") box opened after page loads
  for ordinary users. Flow Agent was added on 17 Dec 2026 after the browser run; patch
  site_read_permissions_2026_12_flow_agent runs this list again for sites that already ran this one.

frappe.permissions.add_permission keeps every existing right: on a doctype without custom rows it first copies
the standard rows, and it adds nothing when the role already has a row. Read only, permission level 0.
"""

import frappe
from frappe.permissions import add_permission

ROWS = [
	("Kanban Board", "Desk User"),
	("Workflow", "Employee"),
	("Workflow", "Line Manager"),
	("Workflow", "HR Manager"),
	("Report", "Line Manager"),
	("Report", "HR Manager"),
	("Flow Model", "All"),
	("Flow Agent", "All"),
]


def execute():
	for doctype, role in ROWS:
		if not frappe.db.exists("DocType", doctype) or not frappe.db.exists("Role", role):
			continue
		try:
			add_permission(doctype, role, 0, "read")
			frappe.clear_cache(doctype=doctype)
		except Exception:
			frappe.log_error(title="magick_performance: read on " + doctype + " for " + role + " not added")
