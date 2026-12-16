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

## The cycle, step by step

| # | Who | Form | What they do | State after | Mail sent (subject), to whom |
|---|---|---|---|---|---|
| 1 | HR (HR Manager) | Performance Settings | Fill company, cycle year, base year, blast date, submission deadline, evaluation deadline, the rating criteria (must total 100), the appraisees. Submit. | Settings submitted | none |
| 2 | HR | Performance Settings, button **Blast Email** | Sends the kick-off and makes a draft goal sheet for every appraisee. The draft is owned by the employee, so they can open it. Only HR Manager or System Manager may press it. | Goal sheets in **Draft** | "[ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open", to every appraisee |
| 3 | Employee | KRA and Goal Setup | Fill the goals (weights must total 100), then **Submit for Approval**. Only the employee can save and send their goal sheet while it is Draft or Rejected. The goal sheet needs a line manager user (filled from Reports To on the Employee record). | **Pending Manager Approval** | "[Action Required] KRA & Goal Review – {employee} ({year})", to the line manager |
| 4a | Line manager | KRA and Goal Setup | **Approve**. Only the employee's own line manager from the Employee record, never on their own goal sheet, and only while it is Pending Manager Approval. HR cannot approve for others, also not with the Line Manager role (an HR Manager who is the employee's Reports To and holds Line Manager approves as that line manager). The goals stay as the employee sent them. | **Approved** (submitted) | "Your KRA & Goal Setup Has Been Approved – {year}", to the employee |
| 4b | Line manager | KRA and Goal Setup | **Reject**, with a reason in the rejection field (the app does not force it). | **Rejected** | "[Action Required] Your KRA & Goal Setup Has Been Rejected – {year}", to the employee |
| 4c | Employee | KRA and Goal Setup | **Revise** a rejected sheet, then back to step 3. | **Draft** | none |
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

## Open decisions

- Who may approve a goal sheet: only the employee's line manager (unchanged; not answered by Adam yet).
- The daily reminder stays off by default (not answered by Adam yet).
- Who may cancel and amend an approved goal sheet: only Administrator today (see permissions.md).
