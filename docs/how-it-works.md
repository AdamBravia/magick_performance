# How Magick Performance works

State of release 3 (GMI pull request #4, merged 17 Dec 2026; tested on testerp the same day).

Magick Performance runs the yearly performance review inside ERPNext. It has three documents:

- **Performance Settings**: one per company and cycle year. HR sets the rating criteria, their weights, the
  deadlines and the list of appraisees.
- **KRA and Goal Setup** (the goal sheet): one per employee and cycle year. The employee writes their goals and
  their weights; the line manager approves them.
- **Performance Evaluation**: one per employee and cycle year, started from the approved goal sheet. The
  employee rates themselves; the line manager rates them, adjusts the goal progress and gives a recommendation.

Everything is under **Magick Performance** in the desk sidebar: the documents, the setup and the four reports.

Two words used everywhere below:

- **Line manager**: the person in **Reports To** on the employee's Employee record *today*, and that person's
  user. A value typed into a line manager field of a document is never used for rights.
- **HR**: a user with the role **HR Manager** or **System Manager**. HR User alone is not HR. **On their own
  goal sheet and their own evaluation an HR person is an employee like everyone else** (release 2).

## Who can do what

Each workflow step belongs to one person. The server checks this on every save, also outside the buttons
(API, imports). HR can still correct a record (save it), but HR cannot move it to another status.

| What | Employee | Line manager | HR (someone else's record) | HR User (alone) |
|---|---|---|---|---|
| Open a cycle (create Performance Settings) | no | no | yes; only HR Manager can submit it | no |
| Press Blast Email (settings must be submitted) | no | no | yes | no |
| See Performance Settings | own company | own company | all | all companies |
| Start a goal sheet | own only | own only (and the corrected copy, see Amend) | for anyone | own only |
| Write the goals | own sheet, while Draft or Rejected | no | can correct while Draft, Rejected or Pending | no |
| Submit for Approval, Revise (goal sheet) | own sheet only | no | no | no |
| Approve or Reject a goal sheet | no | yes, for people who report to them, never their own | no | no |
| Cancel an approved goal sheet and make the corrected copy (Amend) | no | yes, for people who report to them, never their own, only while no evaluation was started from it | no | no |
| Start an evaluation | own, from an approved goal sheet | own only | for anyone | own only |
| Self review, Submit Self Review, Revise (evaluation) | own, while Draft or Revision Requested | no | no (can correct without a status change) | no |
| Manager review, Finalize, send back for revision | no | yes, while Submitted by Employee | no (can correct without a status change) | no |
| Change a Finalized evaluation | no | no | yes (desk: HR Manager; System Manager only through the API) | no |
| Change results from before 2026 | no | no | yes, not their own | no |
| Delete a goal sheet or an evaluation | no | no | yes | no |
| See goal sheets and evaluations | own | own and direct reports | all | own (and team, if also a line manager) |
| Reports | none | Manager Queue (own queue) | all four | none |
| Share or Assign To | only to someone who may open the record anyway | same | same | same |

The messages a user gets when a step is not theirs:

- "Only the employee can send or revise their own goal sheet." (and "... their own evaluation.")
- "Only the employee's line manager (Reports To in the Employee record) can approve this goal sheet." (the
  same sentence with "reject", "cancel", "make the corrected copy of a cancelled goal sheet", or "finalize or
  send back this evaluation")
- "The status of a goal sheet changes only through its Actions menu." (and "of an evaluation")
- "Self approval is not allowed": Frappe's own message when someone presses Approve on a goal sheet they own
  (an HR person on their own sheet gets this one).
- "Write the reason in Rejection Reason before you reject the goal sheet." / "Write the reason in Reason for
  Revision before you send the evaluation back." / "Write your Employee Progression Notes before Submit Self
  Review." (release 3)

**Every Actions step asks first** (release 3), with a sentence that says what happens, for example "Cancel the
approved goal sheet of {employee}? This cannot be undone. ...". Only **Revise** runs without a question.
**Reject** opens a box for the reason instead; the box cannot be sent empty, and the reason is saved on the
record before the step runs.

## The cycle, step by step

| # | Who | Form | What they do | State after | Mail (subject), to whom |
|---|---|---|---|---|---|
| 1 | HR (HR Manager) | Performance Settings → + Add | Cycle year, company, submission deadline, evaluation deadline (both required to submit), the rating criteria (five defaults of 20; must total 100), **Get Employee** (fills the appraisees), **Save**, **Submit** → Yes. | Settings submitted | none |
| 2 | HR | Performance Settings → Actions → **Blast Email** → Yes | Makes a Draft goal sheet for every appraisee with an ERPNext user who has none, owned by the employee, and mails each of them. Fills Blast Email Date on the first blast. A summary lists how many got a mail, who already had a sheet, who got no mail and why, who has no ERPNext user (no sheet, no mail) and who has no line manager. | Goal sheets in **Draft** | "[ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open", to every appraisee whose sheet is Draft or Rejected |
| 3 | Employee | KRA and Goal Setup (link in the mail) | Fill the goals (weights total 100), **Save**, **Actions → Submit for Approval**. Needs a line manager (Reports To with a user). | **Pending Manager Approval** | "[Action Required] KRA & Goal Review – {employee} ({year})", to the line manager |
| 4a | Line manager | KRA and Goal Setup (link in the mail) | **Actions → Approve**. The goals stay as the employee sent them. | **Approved** (submitted) | "Your KRA & Goal Setup Has Been Approved – {year}", to the employee |
| 4b | Line manager | KRA and Goal Setup | **Actions → Reject**, write the reason in the box, **Reject**. The reason is required and saved as **Rejection Reason**. | **Rejected** | "[Action Required] Your KRA & Goal Setup Has Been Rejected – {year}", to the employee, with the reason |
| 4c | Employee | KRA and Goal Setup (link in the mail) | **Actions → Revise**, change, **Save**, back to step 3. | **Draft** | none (step 3 mails again) |
| 4d | Line manager | KRA and Goal Setup | To correct an approved sheet: **Actions → Cancel** → Yes, then **Amend**, then **Save**. The copy (name ending -1) is a Draft owned by the employee, with the old goals and no rejection reason. | **Cancelled** (old), **Draft** (copy) | "[Action Required] Your KRA & Goal Setup {year} Was Reopened for Correction", to the employee, when the copy is saved |
| 5 | Employee | Performance Evaluation → **+ Add** | Pick the approved goal sheet. The goal, self-review and manager-review rows are filled by the app from the goal sheet and the settings. **Save**. | **Draft** | none |
| 6 | Employee | Performance Evaluation | Progress per goal (0-100), **Employee Progression Notes** (required to send), self ratings (stars), **Save**, **Actions → Submit Self Review**. | **Submitted by Employee** | "[Action Required] Performance Evaluation Ready for Your Review – {employee} ({year})", to the line manager |
| 7a | Line manager | Performance Evaluation (link in the mail) | Adjusted progress where needed, manager ratings, feedback, recommendation and reason, **Save**, **Actions → Finalize**. | **Finalized** | "Your Performance Evaluation Has Been Finalized – {year}", to the employee, with the four scores |
| 7b | Line manager | Performance Evaluation | **Actions → Reject** (send back), write the reason in the box, **Send back**. The reason is required and saved as **Reason for Revision**. | **Revision Requested** | "[Action Required] Revision Requested on Your Performance Evaluation – {year}", to the employee, with the reason |
| 7c | Employee | Performance Evaluation (link in the mail) | **Actions → Revise**, change, **Save**, back to step 6. | **Draft** | none |

Mail goes out from the site's default outgoing mail account; no sender is fixed in the app. On testerp that
account is "Trial ERPNext".

**Who gets the manager mails.** Steps 3 and 6 mail the line manager stored on the record. Release 2 refreshes
that stored manager from today's Reports To on every save, while a goal sheet is not yet approved and while an
evaluation is not yet Finalized. So the mail goes to whoever is the line manager at the moment the employee
sends. A Finalized evaluation and an approved goal sheet keep the manager stored at that time.

### Scores

The server calculates the scores on every save (the form only shows a preview):

- Goal score: for each goal, progress / 100 × weight / 100 × 5, added up. The line manager's adjusted progress
  counts when it is above 0; 0 or empty means the employee's own progress counts. A manager cannot lower a goal
  to 0 % this way.
- Self score and manager score: each rating (0-5 stars) × weight / 100, added up.
- Final score: the average of the three, from 0 to 5. Band: 4.75 and above Outstanding, 4.0 Exceeds
  Expectations, 3.0 Meets Expectations, 2.0 Fair, below that Needs Improvement. The band table under Final
  Score in the form shows these ranges (4.75 – 5.00, 4.00 – 4.74, 3.00 – 3.99, 2.00 – 2.99, below 2.00) and
  highlights the band of the record.
- For saves by employees and line managers the weights come from the goal sheet and the settings (each totals
  100), progress is cut to 0-100 and ratings to 0-5 stars. An HR save keeps the rows and weights HR types.
- Example from the testerp run (cycle 2092): goal 4.15, self 4.0, manager 4.0 → final 4.05, Exceeds
  Expectations.

## Edge cases and limits

Facts from the code at release 3 and from the testerp runs of 17 Dec 2026, stated as they are. "Release 3"
marks what changed on 17 Dec 2026; "tested" means checked on testerp (testerp-results-2026-12-17.md).

**People and records**

1. **No Reports To, or a Reports To without a user.** The employee can fill the goal sheet but Submit for
   Approval is refused (tested). Nobody can approve it; only Administrator could. Release 3: Blast Email lists
   these people under "No line manager", and Cycle Progress shows "HR: fill Reports To" for them (tested). On
   testerp 65 of 114 active employees have no Reports To and 13 have no user (read 17 Dec 2026). Production was
   not counted. Before a real cycle HR fills Reports To and gives each manager a user with the role Line Manager.
2. **Employee without an ERPNext user.** Release 3: Blast Email makes no goal sheet and sends no mail for them
   and lists them under "No ERPNext user"; Cycle Progress shows "HR: give the employee an ERPNext user, then
   Blast Email again" (tested). Before, a sheet was made that the person could not open.
3. **Reports To changes during the cycle.** Rights follow the new manager at once (approve, reject, finalize,
   cancel, Manager Queue, the reminder). The stored manager on a Draft, Rejected or Pending goal sheet and on an
   unfinished evaluation changes on the next save. Mails already sent stay with the old manager.
4. **A record HR starts for someone else** (a goal sheet by hand, or an evaluation) belongs to that employee
   (release 3, tested): the employee can open and fill it. Before, HR owned it and the employee could not see it.
5. **HR with an "Employee" User Permission.** Frappe makes one, for all documents, when an Employee record gets
   a user. Release 3: **Get Employee** reads the employees on the server for HR, and the four reports have no
   Link columns any more (the report runner dropped every row whose Employee the user may not see), so an HR
   account with this permission gets every row (tested: Cycle Progress with all test employees). The Employee
   list itself is still cut to that one employee; that is Frappe. On production 2 of the 8 enabled HR Manager
   users and 3 of the 9 System Manager users have one (read 17 Dec 2026).

**Buttons**

6. **Every Actions step asks first** (release 3): Submit for Approval, Approve, Cancel, Submit Self Review and
   Finalize show a question that says what happens (Finalize shows the final score and band). "No" or closing the
   box leaves the record as it was. Only Revise runs at once. The question is the app's own (client script
   "... actions"); the workflows keep "action confirmation" off, so nobody gets two questions.
7. **Reject asks for the reason** (release 3), on goal sheets and on evaluations. The box shows the saved reason
   if there is one; it cannot be sent empty; the reason is saved on the record, then the step runs. The server
   refuses a Reject with an empty reason, also through the API (tested).
8. Submit on Performance Settings and Yes on Blast Email ask first (Frappe's question and the app's).

**Performance Settings and Blast Email**

9. One settings per company and cycle year (a second one is refused). The criteria must total 100.
10. **Submit** needs both deadlines, an Evaluation Deadline not before the Submission Deadline, and appraisees
    (release 3, tested).
11. **Get Employee** loads every Active employee of the company (no limit), on the server, and replaces the whole
    table. A green note says how many were loaded. Only HR may run it (release 3, tested).
12. **Blast Email** shows only on submitted settings and only to HR (release 3); the server also refuses others
    and unsubmitted settings (tested).
13. **Pressing Blast Email again** never makes a second sheet. It mails again everyone whose newest sheet is Draft
    or Rejected. It does not mail people whose sheet is Pending Manager Approval or Approved ("goal sheet already
    ..."), and skips people whose only sheet is Cancelled ("the line manager makes the corrected copy"). A goal
    sheet HR made by hand before the blast is used, not doubled (tested).
14. **Blast Email Date** is read-only: the first blast fills it in (release 3, tested). **Base Year** is a hidden
    required field with the default 2026; it only sets the "Y{n}" ending of the goal names in the evaluation.
15. The reminder reads the **Submission Deadline** and the **Evaluation Deadline**.

**Goal sheet**

16. The weights must total exactly 100 on every save ("Total Weightage must be exactly 100%"); an empty table
    fails too.
17. While **Pending Manager Approval** the employee cannot edit. The line manager can save (for the rejection
    reason) but any change to the goals is undone by the server.
18. The **rejection reason** is required for Reject (release 3). It stays visible on the sheet after a later
    approval.
19. **Cancel and Amend**: Cancel asks first and cannot be undone. Saving the corrected copy mails the employee
    (release 3, tested). Cancel is refused while an evaluation exists for the sheet: "The evaluation {name} was
    already started from this goal sheet. Ask HR to delete it before the goal sheet is cancelled." Only one copy
    can be made from a cancelled sheet (the name -1 is taken). An evaluation can be started from the approved
    copy, not from the cancelled sheet (tested).
20. Long goal texts: the table cuts them, so release 3 lists every goal in full under the table, on the goal
    sheet and on the evaluation.

**Evaluation**

21. Only from an approved goal sheet, and one per employee and cycle year (a second is refused).
22. **Employee Progression Notes** is required when the employee sends (Submit Self Review), not on every save
    (release 3, tested). Before, one of the two testerp evaluations from before 2026 could not be saved at all
    because it has none.
23. **Send back** (Reject) needs a **Reason for Revision** (release 3, tested). Only the line manager (and HR)
    can write it; an employee's value is dropped (tested). The "Revision Requested" mail carries it (tested), and
    the evaluation shows it while it has one.
24. The form decides which rating table is open by the person's place on the record: the record's employee
    rates in Self Review while Draft; the record's line manager rates in Manager Review while Submitted by
    Employee; HR on someone else's record can use both. The server enforces the same on save.
25. Finalized is the end. The employee and the manager cannot change it (tested); HR can.
26. The band table under **Final Score** shows the final-score range of each band (release 3; before, it showed
    percentages that did not match the bands).

**Mails and reminder**

27. The step mails go out whenever a step happens, on every site where their notification is switched on. A
    migrate does **not** switch them on or off: Frappe keeps the site's Enabled flag when it imports the fixture
    (on testerp the six stayed off after the migrates; they were switched on by hand for the tests). A
    notification new to a site arrives as the fixture has it: the corrected-copy mail of release 3 arrives
    switched **on** (on testerp it was switched off again after the test).
28. The daily reminder runs only where the site default `magick_performance_reminders` is 1. It is not set on
    testerp. One mail per person and subject per day. Release 3: it skips employees who are not Active, and a
    failed mail is written to the Error Log ("Magick Performance reminder: the mail to ... failed").
29. The Approved mail says: "When it is time for the evaluation, you start it yourself: open Performance
    Evaluation, choose + Add Performance Evaluation and pick this goal sheet." No mail announces the evaluation
    phase.

**Read rights from Frappe itself (release 3)**

30. The forms and reports also read records of Frappe doctypes: **Workflow** (before every Actions step),
    **Report** (every report page) and **Kanban Board** (many list views). testerp and production had replaced
    Frappe's standard permission rows of these doctypes with their own, which left out ordinary users. The
    results: "No permission for Workflow" on every Actions click (testerp), "No permission for Report" on every
    report page for HR Manager and Line Manager (testerp; on production 1 of 8 Line Manager users), and "does
    not have doctype access via role permission for document Kanban Board" on many pages (testerp; production
    lacks the Desk User row as well). On testerp the Flow app also showed "Not permitted ... Flow Model" and "... Flow Agent".
31. Release 3 adds the missing **read** rows once, in the patch `site_read_permissions_2026_12` (and on a new
    install; Flow Agent came with the second patch `site_read_permissions_2026_12_flow_agent`, release 3.1): Kanban Board for Desk User; Workflow for Employee, Line Manager and HR Manager; Report for Line
    Manager and HR Manager; Flow Model and Flow Agent for All where the Flow app is installed. It uses Frappe's
    `add_permission`, which first copies the standard rows when a doctype has no custom rows yet, and adds nothing
    for a role that already has a row, so no existing right is removed. Tested: all four messages are gone for
    the test employee, line manager and HR account (API and browser).

## The daily reminder

The script **Performance Reminder Daily** runs once a day, but only on a site where it is switched on (it is off
by default; see DEPLOY.md). It looks at submitted Performance Settings and their two deadlines:

- Goal sheets (submission deadline): an employee whose goal sheet is still Draft or Rejected gets
  "[Reminder] KRA & Goal Setup {year} - due in N day(s)". A line manager with a goal sheet waiting gets
  "[Action needed] Approve KRA & Goal Setup of {employee} - due in N day(s)".
- Evaluations (evaluation deadline): an employee with no evaluation, a Draft or a Revision Requested gets
  "[Reminder] Performance Evaluation {year} - due in N day(s)". A line manager with an evaluation waiting gets
  "[Action needed] Review evaluation of {employee} - due in N day(s)".
- "due in N day(s)" becomes "due TODAY" on the deadline day and "OVERDUE by N day(s)" after it.
- When an employee's step is overdue, the line manager also gets "[Escalation] {employee} - KRA & Goal Setup
  OVERDUE by N day(s)" (or the same for the evaluation).
- Every mail for a manager goes to the line manager as the Employee record says on the day of the run.
- It reminds 7, 3 and 1 day(s) before and on the deadline, then every day while overdue, for up to 7 days.
- Each reminder is a bell notification plus a mail.
- Only submitted goal sheets get evaluation reminders (a cancelled one does not).

### Every mail, in one table

| # | Subject | Sent when | To |
|---|---|---|---|
| 1 | [ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open | HR presses Blast Email on submitted settings | each appraisee whose sheet is Draft or Rejected |
| 2 | [Action Required] KRA & Goal Review – {employee} ({year}) | goal sheet becomes Pending Manager Approval | line manager stored on the goal sheet |
| 3 | Your KRA & Goal Setup Has Been Approved – {year} | goal sheet approved | employee |
| 4 | [Action Required] Your KRA & Goal Setup Has Been Rejected – {year} | goal sheet rejected | employee |
| 5 | [Action Required] Performance Evaluation Ready for Your Review – {employee} ({year}) | Submit Self Review | line manager stored on the evaluation |
| 6 | [Action Required] Revision Requested on Your Performance Evaluation – {year} | manager sends the evaluation back | employee |
| 7 | Your Performance Evaluation Has Been Finalized – {year} | Finalize | employee |
| 7b | [Action Required] Your KRA & Goal Setup {year} Was Reopened for Correction | line manager saves the corrected copy (release 3) | employee |
| 8 | [Reminder] KRA & Goal Setup {year} - {when} | reminder: goal sheet still Draft | employee |
| 9 | same, text "(it was rejected - please revise and resubmit)" | reminder: goal sheet Rejected | employee |
| 10 | [Action needed] Approve KRA & Goal Setup of {employee} - {when} | reminder: goal sheet Pending | line manager (Employee record) |
| 11 | [Escalation] {employee} - KRA & Goal Setup OVERDUE by N day(s) | reminder: goal sheet Draft or Rejected after the deadline | line manager (Employee record) |
| 12 | [Reminder] Performance Evaluation {year} - {when}, "You have not started" | reminder: approved goal sheet, no evaluation | employee |
| 13 | [Escalation] {employee} - Performance Evaluation OVERDUE by N day(s), "has not started" | reminder: no evaluation after the deadline | line manager (Employee record) |
| 14 | [Reminder] Performance Evaluation {year} - {when} | reminder: evaluation Draft | employee |
| 15 | same, text "(revision was requested - please update and resubmit)" | reminder: evaluation Revision Requested | employee |
| 16 | [Escalation] {employee} - Performance Evaluation OVERDUE by N day(s), "has not sent" | reminder: evaluation Draft or Revision Requested after the deadline | line manager (Employee record) |
| 17 | [Action needed] Review evaluation of {employee} - {when} | reminder: evaluation Submitted by Employee | line manager (Employee record) |

Rows 1-7 and the corrected-copy mail were checked on testerp on 17 Dec 2026 (each reached the site's mail queue for the right test account;
see testerp-results-2026-12-17.md). Rows 8-17 go out only with the reminder switched on; each was sent once on
the local lab in pass 2 (test-report-2026-12-16.md).

## For the employee

1. Open the link in the kick-off mail and sign in with your own account. Your Draft goal sheet opens.
2. Write your goals (weights total 100), Save, then Actions → Submit for Approval.
3. If it comes back Rejected, open the link in the rejection mail, Actions → Revise, change, Save, send again.
4. When it is approved, open Performance Evaluation → + Add, pick your goal sheet, fill progress, notes and
   self ratings, Save, Actions → Submit Self Review.
5. While your sheet or evaluation is with your manager you cannot change it.
6. You see only your own goal sheets and evaluations.

## For the line manager

1. You get a mail when a goal sheet or an evaluation of someone who reports to you is waiting; open its link.
2. Goal sheet: Actions → Approve → Yes, or Actions → Reject and write the reason in the box. You cannot change
   the goals.
3. To correct an approved sheet: Actions → Cancel → Yes (cannot be undone), Amend, Save. The employee gets a
   mail with the link to the copy.
4. Evaluation: adjusted progress, ratings, feedback, recommendation and reason, Save, Actions → Finalize → Yes,
   or Actions → Reject and write the Reason for Revision (the employee gets it by mail).
5. You see your own records and those of your direct reports. **Manager Queue** lists what waits for you.

## For HR

1. Before the cycle: every appraisee has an ERPNext user and Reports To, and every manager has a user with the
   role Line Manager (edge cases 1 and 2). Blast Email and Cycle Progress name the people who miss one.
2. One Performance Settings per company and year; Get Employee; both deadlines; Save; Submit; Actions → Blast
   Email. Read the summary.
3. Follow the cycle in **Cycle Progress**; look at **Score Distribution** and **Recommendations** once
   evaluations are finalized. Release 3 colours the reports: statuses grey (Draft), orange (waiting), red (sent
   back, blocked), green (done); scores and bands in the band colours; days waiting orange from 3 and red from 7;
   the next action blue for the employee, orange for the manager, red for HR. Names and documents are links.
4. You can correct someone else's record, but every step (send, approve, reject, finalize, send back, cancel,
   amend) belongs to the employee or the line manager. On your own records you are an employee.
5. Results from before 2026 were typed in by hand: only HR saves them (not their own), and a save keeps the
   typed scores and header. See permissions.md.

## Video and slides

Kept next to the user guide in `erpnext-platform\manuals\user-guides\docx\magick_performance\`:

- `Magick Performance - Tutorial 2026-12.mp4`: every step on testerp with test accounts, each step after Blast
  Email started from the link in its mail.
- `Magick Performance - Documentation slides 2026-12.pptx` (and .pdf).

## Screens

Taken on the local lab on 17 Dec 2026 (pass 3) with the three test accounts, before release 2. Mail addresses
on screen are hidden.

| Who | Sidebar | Goal sheet | Evaluation |
|---|---|---|---|
| Employee | [sidebar](screens/employee-sidebar.png) | [goal sheet](screens/employee-goal-sheet.png) | [evaluation](screens/employee-evaluation.png) |
| Line manager | [sidebar](screens/manager-sidebar.png) | [goal sheet](screens/manager-goal-sheet.png) | [evaluation](screens/manager-evaluation.png) |
| HR | [sidebar](screens/hr-sidebar.png) | [goal sheet](screens/hr-goal-sheet.png) | [evaluation](screens/hr-evaluation.png) |

HR reports: [Cycle Progress](screens/hr-report-cycle-progress.png),
[Score Distribution](screens/hr-report-score-distribution.png),
[Manager Queue](screens/hr-report-manager-queue.png),
[Recommendations](screens/hr-report-recommendations.png).
These four screens are from before release 3. Release 3.1, with colours: [Cycle Progress](screens/hr-report-cycle-progress-r3.png),
[Recommendations](screens/hr-report-recommendations-r3.png) (testerp, test accounts, 17 Dec 2026).

## Decisions of 17 Dec 2026 (Adam)

- Who approves a goal sheet: the line manager only, as in his User Guide of 17 Sep 2026.
- Cancel and correct an approved goal sheet: the line manager (step 4d). Tested on testerp on 17 Dec 2026.
- "Communicate to Employee": dropped. The Finalized mail informs the employee.
- The daily reminder: stays in the app, switched off.
