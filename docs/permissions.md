# Permissions in Magick Performance

"HR" in this app means **HR Manager** or **System Manager** (approved by Adam on 16 Dec 2026). **HR User**
alone is not HR here. Administrator can do everything.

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

Goal sheet (script "KRA and Goal Setup guard", for non-HR users on draft goal sheets):
- You can only start your own goal sheet. HR makes the goal sheets of a cycle with Blast Email.
- The employee of a goal sheet cannot be changed.
- Draft and Rejected: only the employee saves (and sends it for approval).
- Pending Manager Approval: only the employee's line manager from the Employee record saves (to approve or
  reject, with the reason), and the goals stay exactly as the employee sent them.
- The weights must add up to 100, also when the sheet is approved (script "KRA AND GOAL SETUP WEIGHTAGE limit
  to 100%").

Goal sheet approval (script "KRA and Goal Setup approval check", runs on submit): only the employee's line
manager from the Employee record, never the employee, and only while the sheet is Pending Manager Approval.
There is no exception for HR: an HR Manager who holds the Line Manager role can approve only the goal sheets
of people who report to them (tested both ways); only Administrator passes always. The Approve and Reject buttons are for the role Line Manager, and Frappe does not let anyone press
them on a goal sheet they created.

Evaluation (script "Performance Evaluation"):
- A non-HR user can only start their own evaluation. The goal, self-review and manager-review rows of an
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

Goal sheet cancel and amend (decision of 17 Dec 2026; built, not yet run on a site):
- The workflow has a state Cancelled and the step Approved → **Cancel** → Cancelled for the role Line Manager,
  not on a sheet the manager owns. Because of that state Frappe hides its own Cancel button for this document.
- Script "KRA and Goal Setup cancel check" (Before Cancel, also for a cancel through the API): only the
  employee's line manager from the Employee record, never on their own goal sheet; Administrator always. Refused
  for everyone while an evaluation exists for the sheet ("Ask HR to delete it before the goal sheet is
  cancelled"), so no evaluation stays linked to a cancelled sheet.
- Script "KRA and Goal Setup amend" (Before Insert): the corrected copy starts as Draft (before, it kept the old
  status, which made Amend fail), the rejection reason is cleared, and the copy belongs to the employee so they
  can open it.
- The guard lets the line manager create that copy only from a cancelled sheet of the same employee.
- HR has no cancel or amend right on goal sheets.

## Reports

| Report | Opens for | What it shows |
|---|---|---|
| Cycle Progress | HR Manager, System Manager | one row per appraisee of a cycle, with the next action |
| Score Distribution | HR Manager, System Manager | per department: average, lowest, highest and band counts (Finalized only) |
| Recommendations | HR Manager, System Manager | Promotion / Raise / Maintain / PIP list |
| Manager Queue | HR Manager, System Manager, Line Manager | goal sheets and evaluations waiting for a manager; a line manager sees only their own queue |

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
- "Communicate to Employee" by HR after Finalize: dropped; it was never a workflow step.
- The daily reminder: kept in the app, switched off (see DEPLOY.md).
