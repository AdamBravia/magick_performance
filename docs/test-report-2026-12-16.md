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

One test company of the demo data; test cycles 2031-2041 and test records shaped like the 2025 results;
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

Not tested: an account with HR User only; the forms in a browser (the two client-script fixes were only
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
| F21 / F36 no sidebar or desktop entry | fixed: 755dcd8 (synced and kept by migrate; not looked at in a browser) |
| F22 reports under User Permissions | open: needs the real HR account; the test HR user was limited by a Company User Permission that HRMS made |
| F23 cancelled goal sheets shown as Approved | fixed: 415b5fa |
| F24 extra cards on the workspace | refuted in the review |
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
| 3 re-link escapes the pre-2026 rule | held | fixed: 326a527 (the refusal message shows the newer year; cosmetic, open) |
| 4 HR save re-copies Employee fields on 2025 records | not tried | open |
| 5 manager changes employee inputs | held | fixed: 326a527 |
| 6 employee edits after submitting | held | fixed: 326a527 |
| 7 extra rows and progress over 100 | held | fixed: 326a527 |
| 8 sharing gets past the per-record check | not tried | open |
| 9 nobody but Administrator cancels an approved goal sheet | held | open: needs a decision (give HR Manager cancel and amend?) |
| 10 HR User loses access | known | decided by Adam |
| 11 employees cannot see records others made for them | by design | open, written in permissions.md |
| 12 the check trusts sent values | covered for creation | partly open |
| 13 cost of the per-record check | about 3 lookups per single record; lists not affected | noted |
| 14 Manager Queue and the check use different manager sources after a re-org | not tried | open |
| 15 pre-2026 branch skips the self-rating rule | not tried | open |
| 16 sender is the site's default account | expected | check on the trial site before migrate |
| 17 sidebar entry shown to every desk user | not tried | open, minor |

## Mails produced (all sent to Adam's own mailbox)

| Subject | Trigger | Receives |
|---|---|---|
| [ACTION REQUIRED] Performance Evaluation Cycle {year} is Now Open | HR presses Blast Email | each appraisee |
| [Action Required] KRA & Goal Review – {employee} ({year}) | goal sheet sent for approval | line manager |
| Your KRA & Goal Setup Has Been Approved – {year} | goal sheet approved | employee |
| [Action Required] Your KRA & Goal Setup Has Been Rejected – {year} | goal sheet rejected | employee |
| [Action Required] Performance Evaluation Ready for Your Review – {employee} ({year}) | Submit Self Review | line manager |
| [Action Required] Revision Requested on Your Performance Evaluation – {year} | line manager asks for a revision | employee |
| Your Performance Evaluation Has Been Finalized – {year} | Finalize | employee |
| [Reminder] KRA & Goal Setup {year} - due in N day(s) / OVERDUE by N day(s) | daily reminder | employee |
| [Reminder] Performance Evaluation {year} - due in N day(s) (also "due TODAY", "OVERDUE by N day(s)") | daily reminder | employee |
| [Action needed] Approve KRA & Goal Setup of {employee} - due in N day(s) | daily reminder | line manager |
| [Action needed] Review evaluation of {employee} - due in N day(s) | daily reminder | line manager |
| [Escalation] {employee} - KRA & Goal Setup OVERDUE by N day(s) | daily reminder, employee overdue | line manager |

15 mails were sent in total (9 in the first pass, 6 in the second; 5 repeats were deleted unsent), all through the
default account, none with Cc or Bcc. The HTML of every mail is in the evidence folder; no samples are kept in
this repository because they carry the test addresses.

## Screenshots

Not taken (the plan limit did not leave room for a browser session per test user).
