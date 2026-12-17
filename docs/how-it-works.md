# How Magick Performance works

State of release 2 (GMI `main` 372b1ff, testerp image arm64-20261217-r6, 17 Dec 2026).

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
| Reports (in the browser the user also needs read on Report, a site setting: edge case 29) | none | Manager Queue (own queue) | all four | none |
| Share or Assign To | only to someone who may open the record anyway | same | same | same |

The messages a user gets when a step is not theirs:

- "Only the employee can send or revise their own goal sheet." (and "... their own evaluation.")
- "Only the employee's line manager (Reports To in the Employee record) can approve this goal sheet." (the
  same sentence with "reject", "cancel", "make the corrected copy of a cancelled goal sheet", or "finalize or
  send back this evaluation")
- "The status of a goal sheet changes only through its Actions menu." (and "of an evaluation")
- "Self approval is not allowed": Frappe's own message when someone presses Approve on a goal sheet they own
  (an HR person on their own sheet gets this one).

## The cycle, step by step

| # | Who | Form | What they do | State after | Mail (subject), to whom |
|---|---|---|---|---|---|
| 1 | HR (HR Manager) | Performance Settings → + Add | Cycle year, company, blast date, submission deadline, evaluation deadline, the rating criteria (five defaults of 20; must total 100), **Get Employee** (fills the appraisees), **Save**, **Submit** → Yes. | Settings submitted | none |
| 2 | HR | Performance Settings → Actions → **Blast Email** → Yes | Makes a Draft goal sheet for every appraisee who has none, owned by the employee, and mails each appraisee. A summary lists how many got a mail, who already had a sheet, who got no mail and why, and who has no mail address. | Goal sheets in **Draft** | "[ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open", to every appraisee whose sheet is Draft or Rejected |
| 3 | Employee | KRA and Goal Setup (link in the mail) | Fill the goals (weights total 100), **Save**, **Actions → Submit for Approval**. Needs a line manager (Reports To with a user). | **Pending Manager Approval** | "[Action Required] KRA & Goal Review – {employee} ({year})", to the line manager |
| 4a | Line manager | KRA and Goal Setup (link in the mail) | **Actions → Approve**. The goals stay as the employee sent them. | **Approved** (submitted) | "Your KRA & Goal Setup Has Been Approved – {year}", to the employee |
| 4b | Line manager | KRA and Goal Setup | Write the **Rejection Reason** (not forced), **Save**, **Actions → Reject**. | **Rejected** | "[Action Required] Your KRA & Goal Setup Has Been Rejected – {year}", to the employee, with the reason |
| 4c | Employee | KRA and Goal Setup (link in the mail) | **Actions → Revise**, change, **Save**, back to step 3. | **Draft** | none (step 3 mails again) |
| 4d | Line manager | KRA and Goal Setup | To correct an approved sheet: **Actions → Cancel**, then **Amend**, then **Save**. The copy (name ending -1) is a Draft owned by the employee, with the old goals and no rejection reason. | **Cancelled** (old), **Draft** (copy) | none: the manager tells the employee |
| 5 | Employee | Performance Evaluation → **+ Add** | Pick the approved goal sheet. The goal, self-review and manager-review rows are filled by the app from the goal sheet and the settings. **Employee Progression Notes** is required. **Save**. | **Draft** | none |
| 6 | Employee | Performance Evaluation | Progress per goal (0-100), self ratings (stars), **Save**, **Actions → Submit Self Review**. | **Submitted by Employee** | "[Action Required] Performance Evaluation Ready for Your Review – {employee} ({year})", to the line manager |
| 7a | Line manager | Performance Evaluation (link in the mail) | Adjusted progress where needed, manager ratings, feedback, recommendation and reason, **Save**, **Actions → Finalize**. | **Finalized** | "Your Performance Evaluation Has Been Finalized – {year}", to the employee, with the four scores |
| 7b | Line manager | Performance Evaluation | **Actions → Reject** (send back). | **Revision Requested** | "[Action Required] Revision Requested on Your Performance Evaluation – {year}", to the employee (no reason in it) |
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
  Expectations, 3.0 Meets Expectations, 2.0 Fair, below that Needs Improvement.
- For saves by employees and line managers the weights come from the goal sheet and the settings (each totals
  100), progress is cut to 0-100 and ratings to 0-5 stars. An HR save keeps the rows and weights HR types.
- Example from the testerp run (cycle 2092): goal 4.15, self 4.0, manager 4.0 → final 4.05, Exceeds
  Expectations.

## Edge cases and limits

Facts from the code at release 2 and from the testerp runs of 17 Dec 2026, stated as they are.

**People and records**

1. **No Reports To, or a Reports To without a user.** The employee can fill the goal sheet but Submit for
   Approval is refused (tested). Nobody can approve it; only Administrator could. On testerp 65 of 114 active
   employees have no Reports To and 13 have no user (read 17 Dec 2026). Production was not counted. Before a real
   cycle HR fills Reports To and gives each manager a user with the role Line Manager.
2. **Employee without a user.** Blast Email mails the first address it finds (user, preferred, company, personal
   mail) and still makes a sheet, but that person cannot sign in to open it, and the sheet stays owned by the HR
   user who pressed Blast. Nobody but Administrator can send it. With no address at all the employee is listed
   under "Failed / No Email Found" and gets no sheet (tested with a test employee).
3. **Reports To changes during the cycle.** Rights follow the new manager at once (approve, reject, finalize,
   cancel, Manager Queue, the reminder). The stored manager on a Draft, Rejected or Pending goal sheet and on an
   unfinished evaluation changes on the next save. Mails already sent stay with the old manager.
4. **A record HR starts for someone else** (instead of Blast Email, or an evaluation HR starts) is owned by HR.
   The Employee role sees only its own records, so the employee cannot open it.
5. **HR with an "Employee" User Permission.** Frappe makes one, for all documents, when an Employee record gets
   a user. An HR person who has one sees only that one employee in Employee lists, in **Get Employee** and in
   the reports. Measured on testerp with a test HR account: Cycle Progress 0 rows, Manager Queue 0,
   Recommendations 0, Score Distribution 1 row, Employee list 1. On production 2 of the 8 enabled HR Manager users
   and 3 of the 9 System Manager users have one (count read 17 Dec 2026). HR accounts that run the cycle need
   that permission removed.

**Buttons**

6. **No "are you sure" question on any Actions step.** Both workflows have "action confirmation" off (0, on
   testerp and in the app's fixture). One click on Approve, Reject, Cancel, Finalize or Submit runs it at once.
   Cancel cannot be undone; a cancelled sheet is only replaced by its corrected copy.
7. Submit on Performance Settings and Yes on Blast Email do ask first (Frappe's own questions).

**Performance Settings and Blast Email**

8. One settings per company and cycle year (a second one is refused). The criteria must total 100.
9. **Get Employee** loads Active employees of the company only, at most 1000, and replaces the whole table.
10. **Blast Email** shows on any saved settings and for anyone who opens them, but only HR can run it, and only
    on submitted settings ("Submit these Performance Settings first, then press Blast Email.").
11. **Pressing Blast Email again** never makes a second sheet. It mails again everyone whose newest sheet is Draft
    or Rejected. It does not mail people whose sheet is Pending Manager Approval or Approved ("goal sheet already
    ..."), and skips people whose only sheet is Cancelled ("the line manager makes the corrected copy").
12. **Blast Email Date** is required but nothing reads it. **Base Year** is a hidden required field with the
    default 2026; it only sets the "Y{n}" ending of the goal names in the evaluation.
13. The reminder reads the **Submission Deadline** and the **Evaluation Deadline**. If the Evaluation Deadline
    is empty, no evaluation reminders go out for that cycle.

**Goal sheet**

14. The weights must total exactly 100 on every save ("Total Weightage must be exactly 100%"); an empty table
    fails too.
15. While **Pending Manager Approval** the employee cannot edit. The line manager can save (for the rejection
    reason) but any change to the goals is undone by the server.
16. The **rejection reason** is not required. With no reason, the mail says "No reason provided. Please contact
    your Line Manager directly." The reason stays visible on the sheet after a later approval.
17. **Cancel and Amend** send no mail. Cancel is refused while an evaluation exists for the sheet: "The
    evaluation {name} was already started from this goal sheet. Ask HR to delete it before the goal sheet is
    cancelled." Only one copy can be made from a cancelled sheet (the name -1 is taken). An evaluation can be
    started from the approved copy, not from the cancelled sheet (tested).
18. Long goal texts are cut in the table; open the row to read all of it (the mails show the full text).

**Evaluation**

19. Only from an approved goal sheet, and one per employee and cycle year (a second is refused).
20. **Employee Progression Notes** is required. On testerp one of the two evaluations from before 2026 has it
    empty, so nobody can save that record (Frappe stops with a missing-field message); the other one saved with
    no field changed (read 17 Dec 2026).
21. **Send back** (Reject) has no reason field, and the mail "Revision Requested" carries no reason. The manager
    has to say why another way (for example a comment on the evaluation).
22. The form decides which rating table is open by the person's place on the record: the record's employee
    rates in Self Review while Draft; the record's line manager rates in Manager Review while Submitted by
    Employee; HR on someone else's record can use both. The server enforces the same on save.
23. Finalized is the end. The employee and the manager cannot change it (tested); HR can.
24. The band table under **Final Score** in the form has a **Range** column in percent (95-100 %, 85-94 %,
    70-84 %, 55-69 %, below 55 %). Those percentages do not match the bands: the band comes from the final score
    (4.00-4.74 is Exceeds Expectations, which is 80-95 % of 5; 3.00-3.99 is 60-80 %; 2.00-2.99 is 40-60 %). The
    highlighted row is right; the percent column is wrong (client script "Performance Evaluation", seen in the
    video). Not fixed in release 2.

**Mails and reminder**

25. The six step mails go out whenever a step happens, on every site where their notification is switched on.
    A migrate does **not** switch them on or off: Frappe keeps the site's Enabled flag when it imports the
    fixture (seen on testerp: all six stayed off after the migrate of 17 Dec 2026; they were switched on by hand
    for the test).
26. The daily reminder runs only where the site default `magick_performance_reminders` is 1. It is not set on
    testerp. Its limits: one mail per person and subject per day; a failure is not shown to anyone; it does not
    check whether the employee is still Active.
27. The Approved mail says: "When it is time for the evaluation, you start it yourself: open Performance
    Evaluation, choose + Add Performance Evaluation and pick this goal sheet." No mail announces the evaluation
    phase.

**Site settings (testerp, and what production has)**

28. testerp gives the role Employee no read right on **Workflow**. Frappe's form reads one setting from the
    Workflow record before every **Actions** step, so on testerp every Actions click by an ordinary employee or
    manager stops with "No permission for Workflow". Production has these read rows (Employee, HR User, Leave
    Approver, System Manager, Magick System Manager; read 17 Dec 2026), so it does not happen there. The app
    cannot ship this row: on a site with no custom Workflow rows, one custom row replaces the standard ones and
    would take System Manager's rights away. It is a site setting.
29. A report page (Cycle Progress, Manager Queue, Score Distribution, Recommendations) also reads the
    **Report** record itself, which needs read on the doctype Report. testerp has custom rows there for System
    Manager, Magick System Manager and Accounts Manager only, so an HR Manager or Line Manager without one of
    those roles gets "No permission for Report" on every report page (seen in the browser on 17 Dec 2026; the API
    test did not catch it, because it calls the report directly). Production has read for Stock User, HR User,
    Magick System Manager, Accounts Manager and System Manager: all 8 enabled HR Manager users hold one of
    them, 1 of the 8 Line Manager users does not (read 17 Dec 2026). Every line manager who should use Manager
    Queue needs read on Report: add a Custom DocPerm row (Report, Line Manager, read) on the site. The app does
    not ship it, for the same reason as the Workflow row.
30. testerp has the **Flow** app (production has not). For ordinary users it shows "Not permitted ... Flow
    Model" after a page load; closing that box often sends the page to Home.
31. testerp shows "does not have doctype access via role permission for document Kanban Board" on many pages
    for ordinary users (also on Leave Application). Closing it keeps the page. Not from this app; not checked on
    production.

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

Rows 1-7 were checked on testerp on 17 Dec 2026 (each reached the site's mail queue for the right test account;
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
2. Goal sheet: Actions → Approve, or write the Rejection Reason, Save and Actions → Reject. You cannot change
   the goals. There is no "are you sure" question.
3. To correct an approved sheet: Actions → Cancel (one click, cannot be undone), Amend, Save, and tell the
   employee (no mail goes out).
4. Evaluation: adjusted progress, ratings, feedback, recommendation and reason, Save, Actions → Finalize, or
   Actions → Reject to send it back (tell the employee why; the mail has no reason).
5. You see your own records and those of your direct reports. **Manager Queue** lists what waits for you.

## For HR

1. Before the cycle: every appraisee has Reports To, every manager has a user with the role Line Manager, and
   your own account has no Employee User Permission (edge cases 1 and 5). IT checks that the site gives read on
   Workflow and on Report to the roles that use the forms and reports (edge cases 28 and 29).
2. One Performance Settings per company and year; Get Employee; both deadlines; Save; Submit; Actions → Blast
   Email. Read the summary.
3. Follow the cycle in **Cycle Progress**; look at **Score Distribution** and **Recommendations** once
   evaluations are finalized.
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

## Decisions of 17 Dec 2026 (Adam)

- Who approves a goal sheet: the line manager only, as in his User Guide of 17 Sep 2026.
- Cancel and correct an approved goal sheet: the line manager (step 4d). Tested on testerp on 17 Dec 2026.
- "Communicate to Employee": dropped. The Finalized mail informs the employee.
- The daily reminder: stays in the app, switched off.
