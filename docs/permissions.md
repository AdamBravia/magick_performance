# Permissions in Magick Performance

"HR" in this app means **HR Manager** or **System Manager** (approved by Adam on 16 Dec 2026). **HR User**
alone is not HR here. Administrator can do everything. Since release 2 (17 Dec 2026) an HR person on their own
goal sheet or their own evaluation counts as an employee, and every workflow step belongs to the employee or the
line manager, HR included (HR may still correct a record without changing its status).

## Rights per role and document (level 0, from `fixtures/custom_docperm.json`)

| Document | Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Print / E-mail | Only own records |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Performance Settings | HR Manager | yes | yes | yes | yes | yes | yes | yes | yes | yes | |
| Performance Settings | System Manager | yes | yes | yes | yes | | | | yes | yes | |
| Performance Settings | HR User | yes | | | | | | | yes | yes | |
| Performance Settings | Line Manager | yes | | | | | | | | | |
| Performance Settings | Employee | yes | | | | | | | | | |
| KRA and Goal Setup | HR Manager | yes | yes | yes | yes | | | | yes | yes | |
| KRA and Goal Setup | System Manager | yes | yes | yes | yes | | | | yes | yes | |
| KRA and Goal Setup | Line Manager | yes | yes | yes | | yes | yes | yes | yes | yes | |
| KRA and Goal Setup | Employee | yes | yes | yes | | | | | | yes | yes |
| Performance Evaluation | HR Manager | yes | yes | yes | yes | | | | yes | yes | |
| Performance Evaluation | System Manager | yes | yes | yes | yes | | | | yes | yes | |
| Performance Evaluation | HR User | yes | | | | | | | | | |
| Performance Evaluation | Line Manager | yes | yes | | | | | | | | |
| Performance Evaluation | Employee | yes | yes | yes | | | | | | | yes |

Notes:
- HR User has no row at all on KRA and Goal Setup.
- No role submits, cancels or amends an evaluation: no workflow step submits it (Finalized is still a draft in
  Frappe's terms). HR Manager and System Manager lost submit, cancel and amend in pass 3, because a submit
  through the API froze the evaluation for the line manager.
- An approved goal sheet is cancelled and amended by the employee's line manager only (decision of 17 Dec 2026,
  see "Goal sheet cancel and amend" below). The Line Manager row has create only for that copy: the guard still
  refuses any other new goal sheet that is not the manager's own.
- Import, export, share (columns not in the table above), from the fixture: **export** is on for every row of the
  three documents. **Import** is on only for Line Manager and Employee on KRA and Goal Setup. **Share** is on
  for every row of KRA and Goal Setup and for HR User, HR Manager and System Manager on Performance Settings;
  off on every evaluation row. An import saves records through the same server scripts as the form, so it is
  refused where a form save would be (Frappe's Data Import page has its own rights; not tried with these roles).
  An export lists only the records the list would show (not tested).
- Several rows still carry the "share" right. A share (also the one "Assign To" makes) is allowed only to a
  person who may open the record anyway (see below; tested for goal sheets and Performance Settings; on
  evaluations no non-HR role has the share right). Shares made before this release stay.
- After every migrate the app deletes any other Custom DocPerm row on these three documents, so the site ends
  with exactly the fixture: this table plus 9 rows at levels 1-3 on Performance Evaluation, which change
  nothing (no field of these documents has a level above 0). The migrate log names each row it removes.

## Which records each role sees

Two layers decide this:

1. **Lists, reports and link searches** use the Permission Query scripts:
   - Goal sheets and evaluations: HR (HR Manager, System Manager) see all; a line manager sees their own and
     those of the people who report to them directly; everyone else only their own.
   - Performance Settings: HR Manager, System Manager and HR User see all; everyone else sees the settings of
     their own company.
   - A user with no Employee record: nothing.
2. **Opening, saving, printing a single record** also passes the check in `permissions.py`. It lets in HR, the
   record's employee (or the user who created the record), and the employee's line manager from the Employee
   record. For a saved record the employee and the creator are read from the database, not from the values the
   caller sends, so changing `employee_user` or `employee` in a save does not get anyone in. For Performance
   Settings, HR User opens every company's settings, other non-HR users only those of their own company.
3. **Shares and Assign To**: a goal sheet, an evaluation or a Performance Settings can be shared only with a
   person who passes the check in point 2; a share with everyone is refused. Frappe would otherwise let a shared
   record open even when point 2 says no.

The Employee role is "only own records", so an employee sees only goal sheets and evaluations they created
themselves or that the blast made for them. A record HR typed in for them stays invisible to them.

## What else the server enforces

Goal sheet (script "KRA and Goal Setup guard", Before Save):
- Every save of a goal sheet that is not yet approved copies today's Reports To from the Employee record into the
  sheet (employee user, Reports To, line manager user and name). The review mail goes to that stored manager.
- Status changes, for everyone except Administrator, also for HR:
  - Draft or Rejected → Pending Manager Approval, and Rejected → Draft: only the employee ("Only the employee can
    send or revise their own goal sheet.");
  - Pending Manager Approval → Rejected: only the employee's line manager, never the employee, and only with a
    Rejection Reason (release 3);
  - any other status change by a save: refused ("The status of a goal sheet changes only through its Actions menu.").
- For non-HR users (and for HR on their own sheet):
  - you can only start your own goal sheet (the line manager also the corrected copy, see below). HR makes the
    goal sheets of a cycle with Blast Email; a sheet HR starts by hand belongs to the employee (release 3);
  - the employee of a goal sheet cannot be changed;
  - Draft and Rejected: only the employee saves;
  - Pending Manager Approval: only the employee's line manager saves (for the rejection reason), and the goals
    stay exactly as the employee sent them.
- HR on someone else's sheet can save (correct) a Draft, Rejected or Pending sheet, but not change its status.
- The weights must add up to 100 on every save (script "KRA AND GOAL SETUP WEIGHTAGE limit to 100%").

Goal sheet approval (script "KRA and Goal Setup approval check", runs on submit): only the employee's line
manager from the Employee record, never the employee, and only while the sheet is Pending Manager Approval.
Frappe adds its own check: whoever owns the sheet (the employee) gets "Self approval is not allowed".
There is no exception for HR: an HR Manager who holds the Line Manager role can approve only the goal sheets
of people who report to them (tested both ways); only Administrator passes always. The Approve and Reject buttons are for the role Line Manager, and Frappe does not let anyone press
them on a goal sheet they created.

Evaluation (script "Performance Evaluation"):
- Status changes, for everyone except Administrator, also for HR (not on results from before 2026):
  Draft → Submitted by Employee and Revision Requested → Draft only by the employee; Submitted by Employee →
  Finalized or Revision Requested only by the employee's line manager, never the employee; any other status
  change by a save is refused. Release 3: Submit Self Review needs Employee Progression Notes; the send-back
  (Revision Requested) needs a Reason for Revision, which only the line manager and HR can write.
- Until it is Finalized, every save copies today's Reports To from the Employee record into the evaluation
  (employee user, Reports To, line manager user and name). A Finalized evaluation keeps the stored values.
- A non-HR user can only start their own evaluation. One HR starts for someone belongs to that employee
  (release 3). The goal, self-review and manager-review rows of an
  evaluation a non-HR user starts always come from the goal sheet and the settings (HR keeps the rows it sends); of the rows the employee sends with the first
  save, only their own progress and self ratings are kept (matched by goal and criterion).
- For non-HR users: Draft and Revision Requested can be saved only by the employee, Submitted by Employee only
  by the line manager. Finalized: only HR. HR can save in every state (not their own record). In the desk the
  Finalized form is editable for HR Manager only (the workflow allows one role per state); a System Manager
  without HR Manager can change it only through the API (not tested).
- For non-HR saves of an existing evaluation the stored rows are the truth: rows added by hand are dropped,
  rows removed by hand come back, and goal names, descriptions, criteria and weights stay as stored. From a
  sent row only the saver's own inputs are taken: the employee's progress and self ratings, or the line
  manager's adjusted progress and manager ratings.
- The employee's notes and self reflections are kept when the line manager saves; the manager's feedback,
  recommendation, reason and adjustment notes are kept when anyone else saves.
- When an evaluation has no rating rows (it was saved before the settings of its year existed), the rows are
  filled from the settings on the next save.
- Progress is cut to 0-100 and ratings to 0-1 (0-5 stars) for every saver, except on results from before 2026,
  which keep what HR types.
- Nobody rates their own evaluation, HR included, also on results from before 2026.
- The goal sheet and the employee of an existing evaluation cannot be changed (non-HR).
- Renaming is off on all three documents.

Goal sheet cancel and amend (decision of 17 Dec 2026; tested on testerp on 17 Dec 2026):
- The workflow has a state Cancelled and the step Approved → **Cancel** → Cancelled for the role Line Manager,
  not on a sheet the manager owns. Because of that state Frappe hides its own Cancel button for this document.
  Release 3: Cancel asks first ("... This cannot be undone ..."); No leaves the sheet as it was.
- Script "KRA and Goal Setup cancel check" (Before Cancel, also for a cancel through the API): only the
  employee's line manager from the Employee record, never on their own goal sheet; Administrator always. Refused
  for everyone while an evaluation exists for the sheet ("Ask HR to delete it before the goal sheet is
  cancelled"), so no evaluation stays linked to a cancelled sheet.
- Script "KRA and Goal Setup amend" (Before Insert): only the employee's line manager may make the copy (HR and
  the employee are refused, tested); the copy starts as Draft, the rejection reason is cleared, and the copy
  belongs to the employee so they can open it. A second copy of the same sheet is refused (the name is taken).
- Cancel sends no mail. Saving the corrected copy mails the employee "Your KRA & Goal Setup {year} Was Reopened
  for Correction" with its link (release 3, tested).
- HR has no cancel or amend right on goal sheets.
- Blast Email skips an employee whose only sheet of the cycle is cancelled.

## Read rights on Frappe doctypes (release 3)

The forms and reports read records of three Frappe doctypes, and testerp also has the Flow app:

| Doctype | Read by | Before release 3 | Row the patch adds (read, level 0) |
|---|---|---|---|
| Workflow | the form, before every Actions step ("action confirmation") | testerp: only System Manager and Magick System Manager could read it ("No permission for Workflow" for everyone else). Production: Employee, HR User, Leave Approver, System Manager, Magick System Manager | Employee, Line Manager, HR Manager |
| Report | every report page | testerp: System Manager, Magick System Manager, Accounts Manager. Production: Stock User, HR User, Magick System Manager, Accounts Manager, System Manager (1 of 8 Line Manager users holds none of them) | Line Manager, HR Manager |
| Kanban Board | many list views | Frappe gives read to Desk User. testerp and production replaced the standard rows with their own, without Desk User, so ordinary users got "does not have doctype access ... Kanban Board" | Desk User |
| Flow Model, Flow Agent | the Flow side panel (testerp only) | Flow gives read to All; testerp's own rows had only System Manager ("Not permitted ... Flow Model", "... Flow Agent") | All (only where the doctype exists; Flow Agent from the second patch, release 3.1) |

The rows come from the patches `magick_performance.patches.site_read_permissions_2026_12` and
`..._2026_12_flow_agent` (each run once by the migrate) and from `after_install` on a new site. It calls `frappe.permissions.add_permission`: on a doctype
without custom rows it first copies the standard rows (so a single new row cannot replace them), and it adds no
row for a role that already has one. Only read is added; nothing is removed. Values read on 17 Dec 2026
(production with GET).

## What else HR has to keep right

- **Employee User Permission on HR accounts.** Frappe creates one (for all documents) when an Employee record
  gets a user. Release 3: Get Employee and the four reports no longer depend on it (Get Employee reads on the
  server; the reports have no Link columns). The Employee list and other ERPNext pages are still cut to that one
  employee. On production 2 of 8 enabled HR Manager users and 3 of 9 System Manager users have one (counts read
  17 Dec 2026).
- **Reports To and users.** Only the line manager from Reports To can approve, reject, finalize, send back,
  cancel or amend. An employee without Reports To (or whose manager has no user) cannot send their goal sheet.
  Blast Email and Cycle Progress name these people.
- **An ERPNext user for every appraisee.** Blast Email makes no goal sheet for an employee without one.

## Reports

| Report | Opens for | What it shows |
|---|---|---|
| Cycle Progress | HR Manager, System Manager | one row per appraisee of a cycle, with the next action |
| Score Distribution | HR Manager, System Manager | per department: average, lowest, highest and band counts (Finalized only) |
| Recommendations | HR Manager, System Manager | Promotion / Raise / Maintain / PIP list |
| Manager Queue | HR Manager, System Manager, Line Manager | goal sheets and evaluations waiting for a manager; a line manager sees only their own queue |

The role list above is the report's own. In the browser the user also needs read on the doctype Report, which
release 3 adds for HR Manager and Line Manager (see "Read rights on Frappe doctypes").

The reports have no Link columns (release 3): Frappe's report runner drops every row whose Link value the user
may not see under a User Permission, which emptied the reports for HR accounts with an Employee User Permission.
The report pages draw the links themselves (employee, goal sheet, evaluation) and colour statuses, bands, scores,
recommendations and days waiting.

Manager Queue takes the manager of each row from Reports To on the employee's Employee record today, the same
rule as the record check. After a re-organisation the new manager sees the waiting items and the former one
does not.

## What HR User can and cannot do

- Can: read Performance Settings of every company (and run reports on it), read evaluations they are allowed to
  see by the rules above (their own, or their team's if they are also a line manager).
- Cannot: change evaluations or settings, open goal sheets of others, run the four reports, press Blast Email,
  change a Finalized evaluation or a result from before 2026.
- Tested on the lab with an account that has Employee and HR User only, for Performance Settings (list and
  opening another company's settings). The rest of the list above follows from the rights table, not from a
  test (reports, reading evaluations and the Blast Email refusal were not tried with HR User).

## Results from before 2026

The 2025 results were typed in by HR, one by one; their state "Draft" is only a label. For any evaluation whose
cycle year (as stored in the database) is before 2026 (approved by Adam on 16 Dec 2026):

- Only HR can save it. Everyone else gets "The {year} results were typed in by HR. Only HR can change them."
- HR cannot save their own result: "Nobody can change their own {year} results, HR included."
- An HR save keeps the header as stored: goal sheet, employee, employee name, nickname, company, employee user,
  department, designation, reports to, cycle year, line manager user and line manager name. Frappe would
  otherwise copy today's values from the Employee record and the goal sheet; a change to the goal sheet link is
  undone the same way.
- What an HR save can still change: the rows of the three tables (goal progress, self review, manager review:
  values, names, weights, adding or removing rows), the stored totals, final score and band, the notes and
  feedback texts, and the recommendation with its reason. These values are stored exactly as typed: nothing is
  recalculated and no rows are added by the app.

## Decisions of 17 Dec 2026 (Adam)

- Who may approve a goal sheet: the employee's line manager only (his User Guide of 17 Sep 2026).
- Who may cancel and amend an approved goal sheet: the employee's line manager (above).
- Release 2 (17 Dec 2026, after the first testerp run): each step belongs to its owner, HR included; HR on own
  records is an employee.
- "Communicate to Employee" by HR after Finalize: dropped; it was never a workflow step.
- The daily reminder: kept in the app, switched off (see DEPLOY.md).
