# How Magick Performance works

Magick Performance runs the yearly performance review inside ERPNext. It has three documents:

- **Performance Settings**: one per company and cycle year. HR sets the rating criteria, their weights, the
  deadlines and the list of appraisees.
- **KRA and Goal Setup** (the goal sheet): one per employee and cycle year. The employee writes their goals and
  their weights; the line manager approves them.
- **Performance Evaluation**: one per employee and cycle year, started from the approved goal sheet. The
  employee rates themselves; the line manager rates them, adjusts the goal progress and gives a recommendation.

Everything is under **Magick Performance** in the desk sidebar: the documents, the setup and the four reports.

"Line manager" in this app always means the person in **Reports To** on the employee's Employee record, and
that person's user. A value typed into the line manager field of a document is not used for permissions.

## Who can do what

The workflow (the steps and who presses each button) is the one in Adam's own User Guide and QA walkthrough of
17 Sep 2026; the app has the same states and buttons. What changed since then is that the server now makes sure
only those people can do each step, also outside the buttons (API, sharing, imports). An updated user guide,
"Magick Performance - User Guide 2026-12", sits next to the September one.

"HR" means the role HR Manager or System Manager. HR User alone is not HR. "Line manager" means the person in
Reports To on the employee's Employee record.

| What | Employee | Line manager | HR | HR User (alone) |
|---|---|---|---|---|
| Open a cycle (create Performance Settings) | no | no | yes; only HR Manager can submit it | no |
| Press Blast Email | no | no | yes | no |
| See Performance Settings | own company | own company | all | all companies |
| Start a goal sheet | own only | own only | for anyone | own only |
| Write the goals, Submit for Approval, Revise | own sheet, while Draft or Rejected | no (only on their own sheet) | can save in every state | no |
| Approve or Reject a goal sheet | no | yes, for people who report to them, never their own | no (only as the real line manager) | no |
| Cancel an approved goal sheet and correct it (Amend) | no | yes, for people who report to them, never their own, only while no evaluation was started from it | no | no |
| Start an evaluation | own, from an approved goal sheet | own only | for anyone | own only |
| Self review, Submit Self Review, Revise | own, while Draft or Revision Requested | no | can save in every state; never the manager ratings of their own evaluation | no |
| Manager review, Finalize, ask for a revision | no | yes, while Submitted by Employee | no | no |
| Change a Finalized evaluation | no | no | yes (in the desk HR Manager; System Manager only through the API) | no |
| Change results from before 2026 | no | no | yes, not their own | no |
| Delete a goal sheet or an evaluation | no | no | yes | no |
| See goal sheets and evaluations | own | own and direct reports | all | own (and team, if also a line manager) |
| Reports | none | Manager Queue (own queue) | all four | none |
| Share or Assign To | only to someone who may open the record anyway | same | same | same |

The employee learns the result from the mail "Your Performance Evaluation Has Been Finalized". The September
guide also named a closing step "Communicate to Employee" by HR; it never existed in the app, and Adam dropped
it on 17 Dec 2026.

## The cycle, step by step

| # | Who | Form | What they do | State after | Mail sent (subject), to whom |
|---|---|---|---|---|---|
| 1 | HR (HR Manager) | Performance Settings | Fill company, cycle year, base year, blast date, submission deadline, evaluation deadline, the rating criteria (must total 100), the appraisees. Submit. | Settings submitted | none |
| 2 | HR | Performance Settings, button **Blast Email** | Sends the kick-off and makes a draft goal sheet for every appraisee. The draft is owned by the employee, so they can open it. Only HR Manager or System Manager may press it. | Goal sheets in **Draft** | "[ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open", to every appraisee |
| 3 | Employee | KRA and Goal Setup | Fill the goals (weights must total 100), then **Submit for Approval**. Only the employee can save and send their goal sheet while it is Draft or Rejected. The goal sheet needs a line manager user (filled from Reports To on the Employee record). | **Pending Manager Approval** | "[Action Required] KRA & Goal Review – {employee} ({year})", to the line manager |
| 4a | Line manager | KRA and Goal Setup | **Approve**. Only the employee's own line manager from the Employee record, never on their own goal sheet, and only while it is Pending Manager Approval. HR cannot approve for others, also not with the Line Manager role (an HR Manager who is the employee's Reports To and holds Line Manager approves as that line manager). The goals stay as the employee sent them. | **Approved** (submitted) | "Your KRA & Goal Setup Has Been Approved – {year}", to the employee |
| 4b | Line manager | KRA and Goal Setup | **Reject**, with a reason in the rejection field (the app does not force it). | **Rejected** | "[Action Required] Your KRA & Goal Setup Has Been Rejected – {year}", to the employee |
| 4c | Employee | KRA and Goal Setup | **Revise** a rejected sheet, then back to step 3. | **Draft** | none |
| 4d | Line manager | KRA and Goal Setup | To correct an approved sheet: **Cancel** (Actions), then **Amend**. Only the employee's own line manager, never on their own sheet, and only while no evaluation was started from it (otherwise HR deletes the evaluation first). The copy (name ending -1) is a **Draft** that belongs to the employee, with the old goals; the employee corrects it and goes back to step 3. | **Cancelled** (old sheet), **Draft** (copy) | none |
| 5 | Employee | Performance Evaluation | New evaluation from their approved goal sheet. The goal, self-review and manager-review rows are always filled in by the app from the goal sheet and the settings. Progress notes are required. | **Draft** | none |
| 6 | Employee | Performance Evaluation | Rate themselves, enter goal progress (0–100), **Submit Self Review**. | **Submitted by Employee** | "[Action Required] Performance Evaluation Ready for Your Review – {employee} ({year})", to the line manager |
| 7a | Line manager | Performance Evaluation | Rate each criterion, adjust the goal progress, write feedback, recommendation and reason, **Finalize**. | **Finalized** | "Your Performance Evaluation Has Been Finalized – {year}", to the employee |
| 7b | Line manager | Performance Evaluation | **Reject** (ask for a revision). | **Revision Requested** | "[Action Required] Revision Requested on Your Performance Evaluation – {year}", to the employee |
| 7c | Employee | Performance Evaluation | **Revise**, then back to step 6. | **Draft** | none |

Mail goes out from the site's default outgoing mail account. No sender is fixed in the app.

### Scores

The server calculates the scores on every save (the form only shows a preview):

- Goal score: for each goal, progress / 100 × weight / 100 × 5. The line manager's adjusted progress counts
  once it is filled in; until then the employee's own progress counts.
- Self score and manager score: each rating (0–5 stars) × weight / 100.
- Final score: the average of the three, from 0 to 5. For saves by employees and line managers this holds
  because the weights come from the goal sheet and the settings (each must total 100), progress is cut to
  0-100 and ratings to 0-5 stars. An HR save keeps the rows and weights HR types.
- Band: 4.75 and above Outstanding, 4.0 Exceeds Expectations, 3.0 Meets Expectations, 2.0 Fair, below that
  Needs Improvement.

## The daily reminder

The script **Performance Reminder Daily** runs once a day, but only on a site where it is switched on (it is off
by default; see DEPLOY.md). It looks at submitted Performance Settings and their two deadlines:

- Goal sheets (submission deadline): an employee whose goal sheet is still Draft or Rejected gets
  "[Reminder] KRA & Goal Setup {year} - due in N day(s)" (or "- OVERDUE by N day(s)"). A line manager with a
  goal sheet waiting gets "[Action needed] Approve KRA & Goal Setup of {employee} - due in N day(s)".
- Evaluations (evaluation deadline): an employee with no evaluation, a Draft or a Revision Requested gets
  "[Reminder] Performance Evaluation {year} - due in N day(s)". A line manager with an evaluation waiting gets
  "[Action needed] Review evaluation of {employee} - due in N day(s)".
- In every subject, "due in N day(s)" becomes "due TODAY" on the deadline day and "OVERDUE by N day(s)" after it.
- When an employee's step is overdue, the line manager also gets "[Escalation] {employee} - KRA & Goal Setup
  OVERDUE by N day(s)" (or the same for the evaluation), with a text that says who has not started or sent it.
- Every mail for a manager goes to the employee's line manager as the Employee record says on the day of the
  run, not to the manager stored on the document (that one stays old on an approved goal sheet after a
  re-organisation).
- It reminds 7, 3 and 1 day(s) before and on the deadline, then every day while overdue, for up to 7 days.
- Each reminder is a bell notification plus a mail. One person gets the same reminder at most once a day, even
  if the script runs twice.
- If the Evaluation Deadline of a cycle is empty, no evaluation reminders go out for it.

### Every mail, in one table

| # | Subject | Sent when | To | Delivered in pass |
|---|---|---|---|---|
| 1 | [ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open | HR presses Blast Email on submitted Performance Settings | each appraisee | 1 |
| 2 | [Action Required] KRA & Goal Review – {employee} ({year}) | notification: goal sheet becomes Pending Manager Approval | line manager stored on the goal sheet | 1 |
| 3 | Your KRA & Goal Setup Has Been Approved – {year} | notification: goal sheet approved | employee | 1 |
| 4 | [Action Required] Your KRA & Goal Setup Has Been Rejected – {year} | notification: goal sheet rejected | employee | 2 |
| 5 | [Action Required] Performance Evaluation Ready for Your Review – {employee} ({year}) | notification: Submit Self Review | line manager stored on the evaluation | 1 |
| 6 | [Action Required] Revision Requested on Your Performance Evaluation – {year} | notification: line manager asks for a revision | employee | 2 |
| 7 | Your Performance Evaluation Has Been Finalized – {year} | notification: Finalize | employee | 1 |
| 8 | [Reminder] KRA & Goal Setup {year} - {when} | daily reminder: goal sheet still Draft | employee | 1 (due in 1 day), 2 (OVERDUE) |
| 9 | [Reminder] KRA & Goal Setup {year} - {when}, text "(it was rejected - please revise and resubmit)" | daily reminder: goal sheet Rejected | employee | 3 (due TODAY) |
| 10 | [Action needed] Approve KRA & Goal Setup of {employee} - {when} | daily reminder: goal sheet Pending Manager Approval | line manager from the Employee record | 2 |
| 11 | [Escalation] {employee} - KRA & Goal Setup OVERDUE by N day(s), text "has not completed" | daily reminder: goal sheet Draft or Rejected after the deadline | line manager from the Employee record | 2 |
| 12 | [Reminder] Performance Evaluation {year} - {when}, text "You have not started" | daily reminder: approved goal sheet, no evaluation yet | employee | 1 (due in 1 day), 3 (OVERDUE) |
| 13 | [Escalation] {employee} - Performance Evaluation OVERDUE by N day(s), text "has not started" | daily reminder: no evaluation after the deadline | line manager from the Employee record | 3 |
| 14 | [Reminder] Performance Evaluation {year} - {when}, text "Your Performance Evaluation ... is" | daily reminder: evaluation Draft | employee | 3 (OVERDUE) |
| 15 | [Reminder] Performance Evaluation {year} - {when}, text "(revision was requested - please update and resubmit)" | daily reminder: evaluation Revision Requested | employee | 3 (due TODAY) |
| 16 | [Escalation] {employee} - Performance Evaluation OVERDUE by N day(s), text "has not sent" | daily reminder: evaluation Draft or Revision Requested after the deadline | line manager from the Employee record | 3 |
| 17 | [Action needed] Review evaluation of {employee} - {when} | daily reminder: evaluation Submitted by Employee | line manager from the Employee record | 2 |

{when} is "due in N day(s)" (7, 3 and 1 day before), "due TODAY" on the deadline day, or "OVERDUE by N day(s)"
(each day for up to 7 days after). Rows 8-17 go out only when the daily reminder is switched on. Rows 1-7
go out whenever the step happens.
Each of the 17 was sent once to Adam's own mailbox on the lab (see the test report for the files).
The notifications (rows 2 and 5) go to the line manager stored on the document, which is filled from Reports To
each time the draft is saved; the reminder mails for managers read Reports To on the day of the run.

## For the employee

1. Open the kick-off mail link, or Magick Performance → KRA and Goal Setup. Your draft is already there.
2. Write your goals; the weights must add up to 100. Submit for Approval.
3. When it is approved, start your Performance Evaluation from it, rate yourself, enter your progress and
   Submit Self Review.
4. After you submit, you cannot change it until your line manager sends it back (Revision Requested). The same
   holds for your goal sheet while it waits for approval.
5. You can only see and open your own goal sheets and evaluations, and only those you created yourself (or
   that the blast made for you). You cannot start a goal sheet or an evaluation for someone else.

## For the line manager

1. You get a mail when a goal sheet or an evaluation of someone who reports to you is waiting.
2. Goal sheet: Approve, or Reject with a reason. You cannot change the goals, send a Draft for the employee,
   or approve your own goal sheet, and HR cannot approve for you.
3. Evaluation: rate, adjust the goal progress, write feedback and a recommendation, then Finalize, or Reject
   to ask for a revision. You cannot change the employee's own ratings, progress, notes or reflections, and
   you cannot add, remove or re-weight rows.
4. You see the records of the people who report to you directly (not two levels down), and your own.
5. The report **Manager Queue** shows what is waiting for you. It follows Reports To on the Employee record, so
   after a re-organisation the items move to the new manager.

## For HR

1. Make one Performance Settings per company and year; fill both deadlines; submit; press Blast Email.
2. Follow the cycle in **Cycle Progress** (one row per appraisee with the next action), and look at
   **Score Distribution** and **Recommendations** once evaluations are finalized.
3. A Finalized evaluation can only be changed by HR.
4. Results from cycles before 2026 were typed in by hand. Only HR can save them (not their own), a save keeps
   the typed scores exactly as they are (nothing is recalculated) and the header (name, department, manager,
   year, goal sheet) as stored. See permissions.md.
5. "HR" in this app means the roles **HR Manager** or **System Manager**. HR User alone is not enough.

## Screens

Taken on the local lab on 17 Dec 2026 (pass 3) with the three test accounts. Every mail address on screen
(the account line at the bottom of the sidebar, user fields) is hidden in these pictures; the names are test
and demo data.

| Who | Sidebar | Goal sheet | Evaluation |
|---|---|---|---|
| Employee | [sidebar](screens/employee-sidebar.png) | [goal sheet](screens/employee-goal-sheet.png) | [evaluation](screens/employee-evaluation.png) |
| Line manager | [sidebar](screens/manager-sidebar.png) | [goal sheet](screens/manager-goal-sheet.png) | [evaluation](screens/manager-evaluation.png) |
| HR | [sidebar](screens/hr-sidebar.png) | [goal sheet](screens/hr-goal-sheet.png) | [evaluation](screens/hr-evaluation.png) |

HR reports: [Cycle Progress](screens/hr-report-cycle-progress.png),
[Score Distribution](screens/hr-report-score-distribution.png),
[Manager Queue](screens/hr-report-manager-queue.png),
[Recommendations](screens/hr-report-recommendations.png).

The employee's sidebar has no reports, the line manager's has Manager Queue only, HR's has all four.

## Decisions of 17 Dec 2026 (Adam)

- Who approves a goal sheet: the line manager only, as in his User Guide of 17 Sep 2026.
- Cancel and correct an approved goal sheet: the line manager (see the cycle, step 4d). Built on 17 Dec 2026;
  not run on a site yet (the local lab is no longer used; the test belongs on testerp).
- "Communicate to Employee": dropped. The Finalized mail informs the employee.
- The daily reminder: stays in the app, switched off.
