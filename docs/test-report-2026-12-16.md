# Test report: pull request 2 on the local lab, 16-17 Dec 2026

Full log with clock times, raw results and mail files: the evidence folder of this test (outside the
repository). Nothing in this report was run on the trial site or on production.

## The lab

- Local Docker copy of ERPNext v16, site `frontend`, demo companies. Before the test it had Magick
  Performance 0.0.1 installed, with 8 server scripts, the 4 reports and the old "Performance" workspace.
- Ran only: database, two redis services, backend, frontend, and the websocket service (the web server does
  not start without it). No scheduler, no queue workers. The site was reachable only on the laptop itself.
- Memory: the containers used about 481 MiB, the Docker VM about 2.1 GB.
- A database backup was taken before any change. The pull request code was copied into the backend container
  (no image build) and the site was migrated with `bench migrate`, as a real deploy would.
- Outgoing mail: the default outgoing account was Adam's own mailbox; no account for the old trial-cluster
  sender existed; mail was not muted.

## What the first migrate did

- Exit 0, 38 seconds. Server scripts, the new field Evaluation Deadline and the four reports were imported.
- The permission clean-up removed nothing (the lab already had the same rows).
- **Failure found:** the workspace shipped as a fixture was created and then deleted in the same migrate,
  because Frappe v16 deletes every public workspace that has an app but no file in that app. Fixed by shipping
  it as a file (03e08d3); the next migrate kept it.

## Test roles

Three test users on plus-addresses of Adam's own mailbox, no welcome mail, with random passwords kept only in
the evidence folder:

- employee (role Employee), reporting to the test manager;
- line manager (Employee, Line Manager);
- HR (Employee, HR Manager, HR User).

One test company of the demo data; test cycles 2031-2065 (2042-2065 in pass 3) and test records shaped like the 2025 results;
every appraisee a test user.

## Checks, before and after the fixes

| Check | Before the fixes | After |
|---|---|---|
| HR creates and submits Performance Settings | pass | pass |
| Employee presses Blast Email | refused | refused |
| HR presses Blast Email (drafts made, owned by the employee) | pass | pass |
| Employee fills goals, Submit for Approval | pass | pass |
| Line manager approves | pass | pass |
| Employee starts the evaluation (rows filled in) | pass | pass |
| Employee writes manager fields on save | reverted | reverted |
| Employee writes a manager rating through the child-row API | reverted (finding refuted) | reverted |
| Line manager finalizes | pass: goal 4.5, self 4.0, manager 4.0, final 4.17, Exceeds Expectations | pass (second cycle: final 4.33, Exceeds Expectations) |
| Employee edits a Finalized evaluation | refused | refused |
| Employee renames their Finalized evaluation | renamed | refused |
| Employee submits their own goal sheet through the API | became Approved | refused |
| Line manager approves their own goal sheet (API and button) | became Approved | refused |
| Line manager opens an unrelated evaluation by name | read and write allowed | refused |
| HR runs Score Distribution and Recommendations | refused | open (5 and 8 rows) |
| Line manager runs Manager Queue | saw 6 rows of other managers | only own queue |
| HR saves a hand-typed 2025-style record | final 4.0 became 2.67, band Fair | all typed values kept (field table in the evidence folder) |
| Line manager saves that record | same rewrite | refused |
| Line manager re-links it to a newer goal sheet | final 4.0 became 2.67 | refused |
| Employee starts a colleague's evaluation | created | refused |
| Line manager changes the employee's self rating | changed | kept |
| Employee edits after Submit Self Review | allowed | refused |
| Employee adds a goal row with progress 1000 | goal score 50, Outstanding | refused (state rule); the row check itself not exercised |
| HR rates their own evaluation | recommendation kept | cleared |
| Non-HR opens another company's Performance Settings | (not tested before) | refused |
| Daily reminder, switch off / on / off | (not tested before) | 0 / 5 / 0 mails |
| Reminder run twice the same day | second mail sent | no second mail |
| HR cancels an approved goal sheet | refused | refused (open point) |

Not tested: an account with HR User only (pass 3 tried one with Employee and HR User, for Performance Settings only); the forms in a browser (the two client-script fixes were only
syntax-checked); reports for an HR account with User Permissions; the trial site.

## Findings of the review (F01-F36)

| Finding | Status |
|---|---|
| F01 / F25 hand-typed 2025 results rewritten on save; backup not a step | fixed: f091a3a, 326a527 (rule approved by Adam on 16 Dec 2026); backup is step 1 in DEPLOY.md |
| F02 / F12 HR User is HR in some places only | fixed: c2c5faa (HR User is not HR, approved by Adam on 16 Dec 2026) |
| F03 employee can name themselves line manager | fixed: 6a98a1b |
| F04 manager values restored by editable names | fixed: 6a98a1b |
| F05 new line manager's input dropped | fixed: 6a98a1b |
| F06 child-row API write | refuted on the lab |
| F07 HR rates own evaluation | fixed: 6a98a1b (for 2026 and later; the pre-2026 branch does not apply it, open) |
| F08 reminder mails twice | fixed: a68206d |
| F09 every line manager opens every evaluation | fixed: 53b5d05 |
| F10 / F18 two reports refused for HR | fixed: 6a35235 |
| F11 submit through the API | fixed: 37fc2d9, d101157, 6f89ff7 |
| F13 / F26 rollback does not bring back June | DEPLOY.md: the only rollback is restoring the backup |
| F14 other company's Performance Settings | fixed: 7120a12 |
| F15 clean-up prints only a count | fixed: 3e8a9e7 |
| F16 rename skips the guard | fixed: 2b47b6d |
| F17 old and new rows side by side during migrate | settled: no error |
| F19 Manager Queue and HR User on reports | fixed: 4658aa8, c2c5faa |
| F20 "re-run blast" wording | fixed: 59ddfc9 |
| F21 / F36 no sidebar or desktop entry | fixed: 755dcd8 (the sidebar was seen in a browser in pass 3; the desktop icon was not looked at) |
| F22 reports under User Permissions | open: needs the real HR account; the test HR user was limited by a Company User Permission that HRMS made |
| F23 cancelled goal sheets shown as Approved | fixed: 415b5fa |
| F24 extra cards on the workspace | refuted in the review from the code, but the pass 3 screens showed the cards; fixed: e1b3421 (hide_custom 1) |
| F27 production checklist | DEPLOY.md steps |
| F28 reminder mails real staff on a trial site | fixed: 15d97fe, de502a6 (off unless the site switch is set; waiting for Adam's yes) |
| F29 smoke test | DEPLOY.md steps |
| F30 no check that the release arrived | DEPLOY.md steps |
| F31 deploy notes missing four changes | DEPLOY.md |
| F32 does a migrate switch the notifications on | open: the lab had them on before and after; check on the trial site |
| F33 empty Evaluation Deadline, no reminders | DEPLOY.md step (HR fills it) |
| F34 evaluation form fetches on every edit | fixed: 60de662 (syntax-checked, not tried in a browser) |
| F35 link formatter for the whole desk | fixed: d636654 (syntax-checked, not tried in a browser) |

Other fixes found during the test: workspace as a file (03e08d3); the six notifications carried the old
trial-cluster sender address and a migrate restored it on every site (b37e357).

## Independent check (a separate reviewer who saw only the code)

| Point | On the lab | Now |
|---|---|---|
| 1 line manager approves own goal sheet | held | fixed: d101157, 6f89ff7 |
| 2 employee starts a colleague's evaluation | held | fixed: 326a527 |
| 3 re-link escapes the pre-2026 rule | held | fixed: 326a527; message names the stored year since 5372810 (pass 3) |
| 4 HR save re-copies Employee fields on 2025 records | held in pass 3 | fixed: 4e11e54 |
| 5 manager changes employee inputs | held | fixed: 326a527 |
| 6 employee edits after submitting | held | fixed: 326a527 |
| 7 extra rows and progress over 100 | held | fixed: 326a527 |
| 8 sharing gets past the per-record check | held in pass 3 | fixed: 59fb0e0 |
| 9 nobody but Administrator cancels an approved goal sheet | held | open: needs a decision (pass 3 showed the right alone is not enough; see permissions.md) |
| 10 HR User loses access | known | decided by Adam |
| 11 employees cannot see records others made for them | by design | open, written in permissions.md |
| 12 the check trusts sent values | covered for creation | partly open |
| 13 cost of the per-record check | about 3 lookups per single record; lists not affected | noted |
| 14 Manager Queue and the check use different manager sources after a re-org | held in pass 3 | fixed: b2c72b0 |
| 15 pre-2026 branch skips the self-rating rule | held in pass 3 | fixed: 6763a7e |
| 16 sender is the site's default account | expected | check on the trial site before migrate |
| 17 sidebar entry shown to every desk user | refuted in pass 3: a desk user without any app role sees neither the sidebar nor the icon (v16 shows the icon only when the user can see an item of the sidebar) | no change |

## Mails produced: all 17 mail types, each delivered once to Adam's own mailbox

| # | Subject | Sent when | To | Delivered in pass | HTML in the evidence folder |
|---|---|---|---|---|---|
| 1 | [ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open | HR presses Blast Email on submitted Performance Settings | each appraisee | 1 | mails/232610_ACTION-REQUIRED-Performance-Evaluation-Cycle-2031-is-Now-Op.html |
| 2 | [Action Required] KRA & Goal Review – {employee} ({year}) | notification: goal sheet becomes Pending Manager Approval | line manager stored on the goal sheet | 1 | mails/232610_Action-Required-KRA-Goal-Review-ZZTEST-karyawan-2031.html |
| 3 | Your KRA & Goal Setup Has Been Approved – {year} | notification: goal sheet approved | employee | 1 | mails/232610_Your-KRA-Goal-Setup-Has-Been-Approved-2031.html |
| 4 | [Action Required] Your KRA & Goal Setup Has Been Rejected – {year} | notification: goal sheet rejected | employee | 2 | mails-pass2/234639_Action-Required-Your-KRA-Goal-Setup-Has-Been-Rejected-2035.html |
| 5 | [Action Required] Performance Evaluation Ready for Your Review – {employee} ({year}) | notification: Submit Self Review | line manager stored on the evaluation | 1 | mails/232644_Action-Required-Performance-Evaluation-Ready-for-Your-Revie.html |
| 6 | [Action Required] Revision Requested on Your Performance Evaluation – {year} | notification: line manager asks for a revision | employee | 2 | mails-pass2/234640_Action-Required-Revision-Requested-on-Your-Performance-Eval.html |
| 7 | Your Performance Evaluation Has Been Finalized – {year} | notification: Finalize | employee | 1 | mails/232644_Your-Performance-Evaluation-Has-Been-Finalized-2031.html |
| 8 | [Reminder] KRA & Goal Setup {year} - {when} | daily reminder: goal sheet still Draft | employee | 1 (due in 1 day), 2 (OVERDUE) | mails/232611_Reminder-KRA-Goal-Setup-2031-due-in-1-day-s.html, mails-pass2/234640_Reminder-KRA-Goal-Setup-2037-OVERDUE-by-1-day-s.html |
| 9 | [Reminder] KRA & Goal Setup {year} - {when}, text "(it was rejected - please revise and resubmit)" | daily reminder: goal sheet Rejected | employee | 3 (due TODAY) | mails-pass3/p3m_Reminder-KRA-Goal-Setup-2066-due-TODAY.html |
| 10 | [Action needed] Approve KRA & Goal Setup of {employee} - {when} | daily reminder: goal sheet Pending Manager Approval | line manager from the Employee record | 2 | mails-pass2/234641_Action-needed-Approve-KRA-Goal-Setup-of-ZZTEST-karyawan-due.html |
| 11 | [Escalation] {employee} - KRA & Goal Setup OVERDUE by N day(s), text "has not completed" | daily reminder: goal sheet Draft or Rejected after the deadline | line manager from the Employee record | 2 | mails-pass2/234640_Escalation-ZZTEST-karyawan-KRA-Goal-Setup-OVERDUE-by-1-day.html |
| 12 | [Reminder] Performance Evaluation {year} - {when}, text "You have not started" | daily reminder: approved goal sheet, no evaluation yet | employee | 1 (due in 1 day), 3 (OVERDUE) | mails/232611_Reminder-Performance-Evaluation-2031-due-in-1-day-s.html, mails-pass3/p3m_Reminder-Performance-Evaluation-2067-OVERDUE-by-2-day-s.html |
| 13 | [Escalation] {employee} - Performance Evaluation OVERDUE by N day(s), text "has not started" | daily reminder: no evaluation after the deadline | line manager from the Employee record | 3 | mails-pass3/p3m_Escalation-ZZTEST-karyawan-Performance-Evaluation-OVERDUE-by-2-day-s.html |
| 14 | [Reminder] Performance Evaluation {year} - {when}, text "Your Performance Evaluation ... is" | daily reminder: evaluation Draft | employee | 3 (OVERDUE) | mails-pass3/p3m_Reminder-Performance-Evaluation-2068-OVERDUE-by-1-day-s.html |
| 15 | [Reminder] Performance Evaluation {year} - {when}, text "(revision was requested - please update and resubmit)" | daily reminder: evaluation Revision Requested | employee | 3 (due TODAY) | mails-pass3/p3m_Reminder-Performance-Evaluation-2069-due-TODAY.html |
| 16 | [Escalation] {employee} - Performance Evaluation OVERDUE by N day(s), text "has not sent" | daily reminder: evaluation Draft or Revision Requested after the deadline | line manager from the Employee record | 3 | mails-pass3/p3m_Escalation-ZZTEST-karyawan-Performance-Evaluation-OVERDUE-by-1-day-s.html |
| 17 | [Action needed] Review evaluation of {employee} - {when} | daily reminder: evaluation Submitted by Employee | line manager from the Employee record | 2 | mails-pass2/234640_Action-needed-Review-evaluation-of-ZZTEST-karyawan-due-in-1.html |

{when} is "due in N day(s)" (7, 3 and 1 day before), "due TODAY" on the deadline day, or "OVERDUE by N day(s)"
(each day for up to 7 days after). Rows 8-17 go out only when the daily reminder is switched on. Rows 1-7
go out whenever the step happens.

Pass 1 (16 Dec 23:27): 9 mails, 7 types. Pass 2 (16 Dec 23:47): 6 mails, 6 new types (5 repeats deleted unsent).
Pass 3 (17 Dec, about 02:26): 6 mails, the 5 types never delivered before (rows 9, 13, 14, 15, 16) plus row 12 in
its OVERDUE form; they came from four new test cycles 2066-2069 and one run of the reminder with the switch on, then
off again (mail-queue-pass3.json, mail-send-result-pass3.json). The same run queued 5 mails for the lab's older
test cycles; those were deleted unsent. In all: 21 mails sent, all through the site's default outgoing account,
none with Cc or Bcc, every recipient checked against Adam's own addresses before sending. The HTML of every mail
is in the evidence folder; no samples are kept in this repository because they carry the test addresses.

## Screenshots

Taken in pass 3 (see below and `docs/how-it-works.md`, section Screens).

## Pass 3 (17 Dec 2026, 01:25-02:30)

Same lab, same six containers (frontend on 127.0.0.1:18080 only), same three test accounts. Every fix: one
commit, a real `bench migrate`, then the baseline checks and the pass 3 checks again. Each pass 3 check runs in
its own transaction and is rolled back, so the lab data does not change. Final re-test at cf218d7: every check
below as wanted; the baseline (full cycle Finalized 4.33 "Exceeds Expectations", B1, B2, F07, F11, F16, F19, the
four reports for HR) unchanged.

### Open points of the first independent check

| Point | Before the fix | After |
|---|---|---|
| 3 message | "The 2032 results ..." on a 2025 record | "The 2025 results were typed in by HR. Only HR can change them." |
| 4 HR save of a 2025 record after the Employee record changed | employee name, department, designation, reports to, line manager user and name took today's values | nothing in the header changes; HR's typed edit (final score) is kept |
| 4b HR re-links a 2025 record to a newer goal sheet | goal sheet and cycle year moved to 2032 | both stay 2025 |
| 15 HR changes their own 2025 result | saved: 5.0 "Outstanding" | refused |
| 8 line manager shares a goal sheet with an unrelated user | the user could read and write it | refused |
| 8 HR shares with / assigns to the line manager | allowed | still allowed |
| 9 HR cancels an approved goal sheet | refused | unchanged (open decision). Tried with the right given for the test only: cancel works, but amend fails ("Workflow State transition not allowed from Draft to Approved") and the evaluation stays linked to the cancelled sheet |
| 14 employee moved to another manager | the former manager's queue showed 2 items they could not open | 0 items |
| 17 sidebar for a desk user without app roles | no result (the first run of the test failed on an import) | hidden (refuted) |

### Second independent check (a fresh reviewer, given the pass 2 diff 2abe851..aaaff5d and the rules)

16 claims. Tried on the lab:

| Claim | On the lab before | Now |
|---|---|---|
| R1 rows sent with a new evaluation are kept | held: weight 1000, final score 175 "Outstanding" | fixed cd82763: rows from the goal sheet and settings; the employee's own first inputs kept (progress 70, rating 0.6) |
| R2 HR Manager with the Line Manager role approves any goal sheet, or submits their own Draft | held (both Approved) | fixed e96d6e6: refused |
| R3a line manager sends a reportee's Draft and approves it | held | fixed 7091ec5: refused |
| R3b employee creates a goal sheet for a colleague | held | fixed 7091ec5: refused |
| R3c line manager creates, sends and approves a reportee's goal sheet | held | fixed 7091ec5: refused |
| R3d employee edits goals while pending | refused already | refused |
| R3e normal path send / reject with reason / revise / approve | - | works; the rejection kept the goals as sent |
| R4 approve through the API with weight 400 | refused already (the weight script also runs on submit) | refuted |
| R5 line manager of another team sets employee_user to themselves | held: saved, whole sheet returned | fixed af20dd1: refused |
| R6a line manager re-weights goal and manager rows | held: final 17.67 | fixed cd82763: weights stay, final 4.33 |
| R6b line manager deletes the self-review rows | held: self score 0 | fixed cd82763: rows come back |
| R6c line manager overwrites the employee's reflections and goal text | held | fixed cd82763: kept |
| R6d employee deletes the manager rows in Revision Requested | held | fixed cd82763: rows come back |
| R6e manager rating 2 through the API | held: manager score 10, final 6.0 | fixed cd82763: cut to 1 before scoring, final 4.33 |
| R7 HR submits their own evaluation | held: docstatus 1 (values recalculated, but the record froze) | fixed f27ea59: refused |
| R8 pre-2026 holes | same as points 4 and 15 | fixed (4e11e54, 6763a7e) |
| R9 sharing | same as point 8 | fixed 59fb0e0 |
| R10 evaluation made before its settings existed never gets rating rows | held: 0 rows after the settings came | fixed cd82763: 5 and 5 rows |
| R11 HR User: list shows other companies' settings that then refuse to open | held | fixed 46e3e89: opens (read only) |
| R12 reminder and queue use the stored manager after a re-org | held (queue: point 14) | fixed b2c72b0 and cf218d7: the escalation went to the new manager |
| R13 cancelled goal sheet still "Approved" | evaluation from a cancelled sheet and a second evaluation on one sheet: both refused by Frappe already | rest open with point 9 |
| R14 escalations send the employee's text to the manager | held | fixed cf218d7: manager text |
| R15 pre-2026 message | same as point 3 | fixed 5372810 |
| R16 child rows of other people through the list API | refuted: an employee gets only their own rows (Appraisee: own company only) | no change |

Text points of the same review (docs and DEPLOY.md out of date) are corrected in this pass.

### Reminder after a re-organisation

The reminder was run once with the switch on, inside a transaction that was rolled back, after moving the test
employee to another manager: the "[Escalation] ... Performance Evaluation OVERDUE by 1 day(s)" mail was queued
for the new manager, with the manager text. The run also queued mails for the lab's other cycles; none was sent:
there is no queue worker on the lab and the rollback removed them. The switch was back off afterwards
and no unsent mail was left. No mail was sent in pass 3.

### Screenshots

Taken with a headless Edge (no window) as the three test accounts, after the fixes. The originals (with the
test mail addresses) are in the evidence folder; the copies in `docs/screens/` hide every mail address on screen.

### Last critic (a fresh reader given the repository, the docs and the evidence folder)

It found 22 points: checks not re-run after a fix, mail and role paths never run, and docs lines without proof.
What became of them:

| Point | What was done | Result |
|---|---|---|
| Blast cycle and the full revision loop not run at HEAD | full cycle from Blast Email at HEAD (p3c-final2.json): employee refused on Blast, HR blast makes the draft owned by the employee, send, approve, start, self review, revision, resubmit, finalize | all as wanted; final 4.17 "Exceeds Expectations"; the 2063 cycle's mails went to the employee and the line manager only (queued, rolled back) |
| Older guard checks not re-run after cd82763 | claims.py again (claims-check-p3-final.json); employee child-row write (F06); employee edits a Finalized evaluation | refused or kept; the child-row write leaves the rating at 0 |
| HR changes a Finalized evaluation | tried | saved, scores unchanged |
| Reminder texts and manager recipients after cf218d7 | one run with seven cycles (p3-reminder-all-final2.json) | every manager mail went to the new manager, none to the former one; texts "due TODAY", "it was rejected", "revision was requested", "has not completed", "has not sent" all produced |
| Reminder on a cancelled goal sheet | fixed 02bd918 | no mail |
| Cycle Progress shows the stored manager | fixed 60cf215 | shows the new manager after a re-org |
| F24 extra cards visible on the screens | fixed e1b3421 | gone (new screens) |
| Sharing tried only for goal sheets | Administrator shares settings of another company with a non-HR employee (p3-share-settings.json) | refused; settings of the user's own company allowed |
| F14 not re-run after af20dd1 | tried | own company yes, other company no |
| New manager's side of Manager Queue | an item of another team moved to the test manager | in their queue and opens |
| HR Manager who is the Reports To approves | tried | approved (they are the line manager) |
| Goal sheet without a line manager | tried | refused ("no line manager user") |
| Reminder switch command in DEPLOY.md | run on the lab with bench execute | read 0, set 1, read 1, set 0 |
| Deploy check that every Reports To can approve | added to DEPLOY.md A6 | - |
| Wording (F32, sidebar, HR User, levels 1-3, System Manager on Finalized, test years, claim 17 "before", the mail table) | corrected | - |

Still open after this: who may approve (decision; settled later the same day by Adam's September guide: line manager only), who may cancel and amend a goal sheet (decision), the reminder
switch (decision); a System Manager without HR Manager on a Finalized form, HR-User-only reports, the desktop
icon and the two client-script changes in a browser, F22 and F32 (trial site only).
