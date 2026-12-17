# testerp results, 17 Dec 2026 (releases 2 and 3)

Release 3 is the first section; the release 2 results follow it unchanged.

## Release 3 (image arm64-20261217-r7, then 3.1 on arm64-20261217-r8)

Site testerp.globalmagicko.com. Release 3 = GMI pull request #4 (magick_performance `main` 5f3dd7f), image
arm64-20261217-r7 (frappe-image run https://github.com/General-Magick-Industries/nuos-infrastructure-devops/actions/runs/50068625021).
Database backup before the deploy: `20261217_215157-testerp_globalmagicko_com-database.sql.gz`. The bench-build log
(532 lines) ran the patch `site_read_permissions_2026_12` and has no error, fail, traceback or skip line.

After the deploy, compared with the fixtures by content hash: 14 of 14 server scripts, 14 of 14 client scripts,
7 of 7 notifications and 4 of 4 reports equal. The new notification "KRA and Goal setup corrected copy" arrived
switched on; the other six stayed off. Read rows found after the patch: Kanban Board for Desk User; Workflow for
Employee, HR Manager and Line Manager; Report for HR Manager and Line Manager; Flow Model for All. No Error Log
entry. Counts before the tests: 3 Performance Settings, 13 goal sheets, 5 evaluations.

Test accounts (all on Adam's own mail domain): an employee, a line manager, an HR Manager (who also holds Employee
and Line Manager and reports to the line manager), a System Manager; test employees: the manager, the staff
member, the HR person and one employee without a user. Test company MAGICKPRO SERVICES SINGAPORE, cycle year 2090.
Run through the REST API as each account (script `test_run3.py`, kept with the recording scripts, not in this
repo). Mails read from the site's Email Queue; every mail went only to test accounts and none was sent.

**Result: 123 of 123 checks passed.**

| # | Check | Result |
|---|---|---|
| 1 | setup: four test employees, HR holds Employee + Line Manager | pass |
| 2 | setup: 7 notifications switched on for the test | pass |
| 3 | rights: employee can read Kanban Board (no more 'Kanban Board' / Flow message) | pass |
| 4 | rights: manager can read Kanban Board (no more 'Kanban Board' / Flow message) | pass |
| 5 | rights: employee can read Flow Model (no more 'Kanban Board' / Flow message) | pass |
| 6 | rights: employee can read Workflow Performance Evaluation | pass |
| 7 | rights: employee can read Workflow KRA and Goals Setup | pass |
| 8 | rights: manager can read Workflow Performance Evaluation | pass |
| 9 | rights: manager can read Workflow KRA and Goals Setup | pass |
| 10 | rights: HR can read Workflow Performance Evaluation | pass |
| 11 | rights: HR can read Workflow KRA and Goals Setup | pass |
| 12 | rights: manager can read Report Manager Queue | pass |
| 13 | rights: HR can read Report Cycle Progress | pass |
| 14 | rights: HR can read Report Score Distribution | pass |
| 15 | rights: employee still cannot write Workflow | pass |
| 16 | settings: criteria total 90 refused | pass |
| 17 | settings: employee cannot create settings | pass |
| 18 | get employee: HR loads the active employees on the server | pass |
| 19 | get employee: employee refused | pass |
| 20 | settings: HR creates MAGICKPRO SERVICES SINGAPORE-2090 without Blast Email Date (now optional) | pass |
| 21 | settings submit check: Evaluation Deadline | pass |
| 22 | settings submit check: cannot be before | pass |
| 23 | goal sheet made by hand by HR belongs to the employee | pass |
| 24 | settings: second settings same company+year refused | pass |
| 25 | blast: refused while the settings are not submitted | pass |
| 26 | settings: HR submits | pass |
| 27 | blast: employee cannot send blast | pass |
| 28 | blast: line manager cannot send blast | pass |
| 29 | blast: HR sends | pass |
| 30 | blast: Orphan (no user) listed under No ERPNext user | pass |
| 31 | blast: Manager (no Reports To) listed under No line manager | pass |
| 32 | blast: the hand-made sheet is reused, not doubled | pass |
| 33 | blast: Blast Email Date filled in | pass |
| 34 | blast: 3 mails, only to the test users | pass |
| 35 | blast: mail has link to the goal sheet | pass |
| 36 | blast: goal sheets for Staff, Manager and HR only (none for Orphan) | pass |
| 37 | blast: goal sheet owned by the employee | pass |
| 38 | blast twice: no second sheet, says so | pass |
| 39 | blast twice: Draft sheets get the mail again | pass |
| 40 | blast: no duplicate sheets after two presses | pass |
| 41 | goal sheet: manager cannot edit a Draft | pass |
| 42 | goal sheet: weights 90 refused | pass |
| 43 | goal sheet: employee saves (weights 100) | pass |
| 44 | goal sheet: HR may correct a Draft; manager field reset from Reports To | pass |
| 45 | goal sheet: HR (holding Employee) cannot Submit for Approval for someone else | pass |
| 46 | goal sheet: employee cannot approve own (no action) | pass |
| 47 | goal sheet: Submit for Approval -> Pending | pass |
| 48 | mail: review request to the line manager | pass |
| 49 | goal sheet: employee cannot edit while Pending | pass |
| 50 | goal sheet: HR (holding Line Manager) cannot approve someone else's | pass |
| 51 | goal sheet: HR (holding Line Manager) cannot reject someone else's | pass |
| 52 | blast third press: sheet with the manager gets no mail, says why | pass |
| 53 | blast third press: only the 2 Draft sheets mailed | pass |
| 54 | goal sheet: manager edits of goals while Pending are dropped | pass |
| 55 | goal sheet: Reject without a reason refused | pass |
| 56 | goal sheet: manager Reject -> Rejected | pass |
| 57 | mail: rejection to the employee, with the reason | pass |
| 58 | goal sheet: employee Revise -> Draft | pass |
| 59 | goal sheet: manager Approve -> Approved, submitted | pass |
| 60 | mail: approval to the employee | pass |
| 61 | no Reports To: employee can fill the goal sheet | pass |
| 62 | no Reports To: Submit for Approval refused | pass |
| 63 | HR own sheet: HR submits own sheet -> Pending | pass |
| 64 | mail: HR's sheet goes to HR's line manager | pass |
| 65 | HR own sheet: HR cannot edit own sheet while Pending | pass |
| 66 | HR own sheet: HR cannot approve own sheet | pass |
| 67 | HR own sheet: HR's line manager approves | pass |
| 68 | cancel: employee refused | pass |
| 69 | cancel: HR refused | pass |
| 70 | cancel: employee via workflow action refused | pass |
| 71 | cancel: line manager Cancel -> Cancelled (docstatus 2) | pass |
| 72 | cancel: no mail is sent (as documented) | pass |
| 73 | amend: manager makes copy HR-EMP-00128-2090-1 | pass |
| 74 | amend: copy keeps the goals | pass |
| 75 | mail: corrected copy mailed to the employee with its link | pass |
| 76 | amend: second copy refused (name taken) | pass |
| 77 | amend: HR cannot make the copy | pass |
| 78 | amend: employee cannot make the copy | pass |
| 79 | amend: corrected copy approved | pass |
| 80 | evaluation: not from the cancelled sheet | pass |
| 81 | evaluation: manager cannot start it for the employee | pass |
| 82 | evaluation: HR starts it for the employee; it belongs to the employee | pass |
| 83 | evaluation: HR-EMP-00128-2090 rows filled, employee can open it | pass |
| 84 | evaluation: second one for same employee+year refused | pass |
| 85 | cancel: goal sheet with an evaluation cannot be cancelled | pass |
| 86 | evaluation: saved without Progression Notes (required only on send) | pass |
| 87 | evaluation: employee cannot write Reason for Revision | pass |
| 88 | evaluation: Submit Self Review without Progression Notes refused | pass |
| 89 | evaluation: employee cannot set manager ratings (kept empty) | pass |
| 90 | evaluation: Submit Self Review | pass |
| 91 | mail: evaluation ready to the line manager | pass |
| 92 | evaluation: employee cannot edit while with manager | pass |
| 93 | evaluation: HR (holding Line Manager) cannot finalize someone else's | pass |
| 94 | evaluation: HR (holding Line Manager) cannot send someone else's back | pass |
| 95 | evaluation: send back without Reason for Revision refused | pass |
| 96 | evaluation: manager Reject -> Revision Requested, reason kept | pass |
| 97 | mail: revision request to the employee, with the reason | pass |
| 98 | evaluation: employee Revise -> Draft | pass |
| 99 | evaluation: manager Finalize | pass |
| 100 | score: final = mean(goal, self, manager) = 4.05 | pass |
| 101 | mail: finalized to the employee | pass |
| 102 | finalized: employee cannot change | pass |
| 103 | finalized: manager cannot change | pass |
| 104 | finalized: HR can change | pass |
| 105 | HR own evaluation: self ratings kept, manager ratings dropped | pass |
| 106 | HR own evaluation: line manager is HR's Reports To | pass |
| 107 | HR own evaluation: submitted, mail to HR's line manager | pass |
| 108 | HR own evaluation: HR cannot finalize own | pass |
| 109 | report as HR: Cycle Progress (no Link columns) | pass |
| 110 | report as HR: Score Distribution (no Link columns) | pass |
| 111 | report as HR: Manager Queue (no Link columns) | pass |
| 112 | report as HR: Recommendations (no Link columns) | pass |
| 113 | Cycle Progress: Orphan -> HR: give the employee an ERPNext user | pass |
| 114 | Cycle Progress: Manager -> HR: fill Reports To | pass |
| 115 | Cycle Progress: Staff row carries goal sheet and evaluation names (for the links) | pass |
| 116 | Recommendations: row carries the evaluation name | pass |
| 117 | HR with an Employee User Permission still sees every row of Cycle Progress | pass |
| 118 | HR with an Employee User Permission: Get Employee loads everyone | pass |
| 119 | HR with an Employee User Permission: test permission removed again | pass |
| 120 | list: employee sees only own sheets | pass |
| 121 | list: manager sees own + direct reports | pass |
| 122 | report as manager: Manager Queue | pass |
| 123 | report: employee cannot open Score Distribution | pass |

### Release 3.1 and the browser run

The first browser run on release 3 stopped on "Not permitted ... Flow Agent" for the test HR account: the Flow
side panel reads Flow Agent as well as Flow Model. Release 3.1 (GMI pull request #5, image arm64-20261217-r8) adds read on
Flow Agent for All through a second patch. The bench-build log of run https://github.com/General-Magick-Industries/nuos-infrastructure-devops/actions/runs/50092510873
(532 lines) ran `site_read_permissions_2026_12_flow_agent` and has no error, fail, traceback or skip line.
Afterwards: 14 of 14 server scripts, 14 of 14 client scripts, 7 of 7 notifications and 4 of 4 reports equal
the fixtures; Flow Agent has read for All; both patches are in the Patch Log; no Error Log entry from the patch.

Browser run on release 3.1 (cycle 2099, Edge through Playwright, same kind of test accounts): every step of one
cycle was clicked, each step after Blast Email opened from the link in the real mail of the site's Email Queue.
Recorded as "Magick Performance - Tutorial 2026-12.mp4" (16 min 52 s, 16 chapters) in the user-guide folder.
No access message (Kanban Board, Workflow, Report, Flow Model, Flow Agent) appeared in any chapter, the recording
browser answered no call, and the test HR account had no System Manager role. The seven notifications were
switched on for the recording only.

Mail: 50 mails were queued on testerp after 21:00 that day; all 50 were sent, all to the test accounts on Adam's own
mail domain.

### Clean-up after release 3 (17 Dec 2026)

Deleted through the test accounts: 3 test evaluations, 8 test goal sheets (the approved ones first cancelled by the
line manager test account) and 3 test Performance Settings (cycle years 2090, 2091, 2099). Deleted in the bench
console: 5 User Permissions of the test users, the 4 test employees and the 4 test users. All seven notifications
are switched off. Afterwards testerp holds 3 Performance Settings, 13 goal sheets and 5 evaluations, the same counts
as before the deploy, and no unsent mail in the Email Queue.

## Release 2 (image arm64-20261217-r6)

Site testerp.globalmagicko.com, image arm64-20261217-r6 (magick_performance at GMI `main` 372b1ff). Test company
MAGICKPRO SERVICES SINGAPORE (0 real active employees), cycle year 2092. Test accounts only, all on Adam's own mail
domain: an employee, a line manager, an HR Manager (who also holds Employee and Line Manager and reports to the
line manager), a System Manager; test employees: the manager (no Reports To), the staff member (reports to the
manager), one without a user and without any mail address, and the HR person. The six notifications were
switched on for the test (they were off before the deploy and stayed off after the migrate).

Run through the REST API as each test account (script `test_run2.py`, kept with the recording scripts, not in
this repo). Mails were read from the site's Email Queue: every mail went only to test accounts.

**Result: 87 of 87 checks passed.**

| # | Check | Result |
|---|---|---|
| 1 | setup: four test employees, HR holds Employee + Line Manager | pass |
| 2 | settings: criteria total 90 refused | pass |
| 3 | settings: employee cannot create settings | pass |
| 4 | settings: HR creates MAGICKPRO SERVICES SINGAPORE-2092 | pass |
| 5 | settings: second settings same company+year refused | pass |
| 6 | blast: refused while the settings are not submitted | pass |
| 7 | settings: HR submits | pass |
| 8 | blast: employee cannot send blast | pass |
| 9 | blast: line manager cannot send blast | pass |
| 10 | blast: HR sends | pass |
| 11 | blast: Orphan (no user, no mail) listed as failed | pass |
| 12 | blast: 3 mails, only to the test users | pass |
| 13 | blast: mail has link to the goal sheet | pass |
| 14 | blast: goal sheets for Staff, Manager and HR only | pass |
| 15 | blast: goal sheet owned by the employee | pass |
| 16 | blast twice: no second sheet, says so | pass |
| 17 | blast twice: Draft sheets get the mail again | pass |
| 18 | blast: no duplicate sheets after two presses | pass |
| 19 | goal sheet: manager cannot edit a Draft | pass |
| 20 | goal sheet: weights 90 refused | pass |
| 21 | goal sheet: employee saves (weights 100) | pass |
| 22 | goal sheet: HR may correct a Draft; manager field reset from Reports To | pass |
| 23 | goal sheet: HR (holding Employee) cannot Submit for Approval for someone else | pass |
| 24 | goal sheet: employee cannot approve own (no action) | pass |
| 25 | goal sheet: Submit for Approval -> Pending | pass |
| 26 | mail: review request to the line manager | pass |
| 27 | goal sheet: employee cannot edit while Pending | pass |
| 28 | goal sheet: HR (holding Line Manager) cannot approve someone else's | pass |
| 29 | goal sheet: HR (holding Line Manager) cannot reject someone else's | pass |
| 30 | blast third press: sheet with the manager gets no mail, says why | pass |
| 31 | blast third press: only the 2 Draft sheets mailed | pass |
| 32 | goal sheet: manager edits of goals while Pending are dropped | pass |
| 33 | goal sheet: manager Reject -> Rejected | pass |
| 34 | mail: rejection to the employee | pass |
| 35 | goal sheet: employee Revise -> Draft | pass |
| 36 | goal sheet: manager Approve -> Approved, submitted | pass |
| 37 | mail: approval to the employee | pass |
| 38 | no Reports To: employee can fill the goal sheet | pass |
| 39 | no Reports To: Submit for Approval refused | pass |
| 40 | HR own sheet: HR submits own sheet -> Pending | pass |
| 41 | mail: HR's sheet goes to HR's line manager | pass |
| 42 | HR own sheet: HR cannot edit own sheet while Pending | pass |
| 43 | HR own sheet: HR cannot approve own sheet | pass |
| 44 | HR own sheet: HR's line manager approves | pass |
| 45 | cancel: employee refused | pass |
| 46 | cancel: HR refused | pass |
| 47 | cancel: employee via workflow action refused | pass |
| 48 | cancel: line manager Cancel -> Cancelled (docstatus 2) | pass |
| 49 | cancel: no mail is sent (as documented) | pass |
| 50 | amend: manager makes copy HR-EMP-00128-2092-1 | pass |
| 51 | amend: copy keeps the goals | pass |
| 52 | amend: second copy refused (name taken) | pass |
| 53 | amend: HR cannot make the copy | pass |
| 54 | amend: employee cannot make the copy | pass |
| 55 | amend: corrected copy approved | pass |
| 56 | evaluation: not from the cancelled sheet | pass |
| 57 | evaluation: manager cannot start it for the employee | pass |
| 58 | evaluation: employee starts HR-EMP-00128-2092, rows filled | pass |
| 59 | evaluation: second one for same employee+year refused | pass |
| 60 | cancel: goal sheet with an evaluation cannot be cancelled | pass |
| 61 | evaluation: employee cannot set manager ratings (kept empty) | pass |
| 62 | evaluation: Submit Self Review | pass |
| 63 | mail: evaluation ready to the line manager | pass |
| 64 | evaluation: employee cannot edit while with manager | pass |
| 65 | evaluation: HR (holding Line Manager) cannot finalize someone else's | pass |
| 66 | evaluation: HR (holding Line Manager) cannot send someone else's back | pass |
| 67 | evaluation: manager Reject -> Revision Requested | pass |
| 68 | mail: revision request to the employee | pass |
| 69 | evaluation: employee Revise -> Draft | pass |
| 70 | evaluation: manager Finalize | pass |
| 71 | score: final = mean(goal, self, manager) = 4.05 | pass |
| 72 | mail: finalized to the employee | pass |
| 73 | finalized: employee cannot change | pass |
| 74 | finalized: manager cannot change | pass |
| 75 | finalized: HR can change | pass |
| 76 | HR own evaluation: self ratings kept, manager ratings dropped | pass |
| 77 | HR own evaluation: line manager is HR's Reports To | pass |
| 78 | HR own evaluation: submitted, mail to HR's line manager | pass |
| 79 | HR own evaluation: HR cannot finalize own | pass |
| 80 | report as HR: Cycle Progress | pass |
| 81 | report as HR: Score Distribution | pass |
| 82 | report as HR: Manager Queue | pass |
| 83 | report as HR: Recommendations | pass |
| 84 | report as manager: Manager Queue | pass |
| 85 | report: employee cannot open Score Distribution | pass |
| 86 | list: employee sees only own sheets | pass |
| 87 | list: manager sees own + direct reports | pass |

### Before-2026 results (plan step 7)

testerp holds 2 evaluations with cycle year 2025. Each was saved once as the test HR account, without changes:

- one saved; every field afterwards equal to before (0 fields changed);
- one could not be saved by anyone: Frappe stops with "Value missing for Performance Evaluation: Employee
  Progression Notes" (the required field is empty in that record). Nothing was changed.

### Found on testerp outside these checks

- **User Permission of a new HR employee.** Linking a user to an Employee record made Frappe create an "Employee"
  User Permission for all documents. With it the test HR account saw, for cycle year 2095: Cycle Progress 0 rows,
  Manager Queue 0, Recommendations 0, Score Distribution 1 row, Employee list 1. The permission was removed for
  the test account before the run above.
- **No read on Workflow for the Employee role.** Every Actions step in the form stops with "No permission for
  Workflow" for ordinary users on testerp (production has the read rows). The API runs above are not affected.
- **No read on Report for HR Manager and Line Manager.** Found while recording the video: in the browser every
  report page stops with "No permission for Report" for the test HR account (HR Manager, Employee, Line Manager),
  because the page reads the Report record and testerp gives read on Report only to System Manager, Magick System
  Manager and Accounts Manager. The API checks 80-84 call the report directly and do not read that record, so
  they passed. For the video's report chapter the test HR account was given System Manager. Production: read
  for Stock User, HR User, Magick System Manager, Accounts Manager, System Manager; all 8 enabled HR Manager users
  hold one of them, 1 of the 8 Line Manager users does not.
- **Band table in the evaluation form.** Its Range column in percent (95-100, 85-94, 70-84, 55-69, below 55 %) does
  not match the score bands (4.00-4.74 = Exceeds Expectations = 80-95 % of 5). The highlighted row is right.
  Client script "Performance Evaluation"; not fixed in release 2.
- **Flow app message** ("Not permitted ... Flow Model") after page loads for ordinary users; closing it often
  sends the page to Home. **"Kanban Board" access message** on many pages for ordinary users. Neither comes from
  this app.

### Earlier runs on testerp the same day

Cycle years 2093-2098 were runs of the same kind on images r5 and r6 that stopped early on test-script mistakes
or found the release 2 points (docs/changes.md). Year 2095 on image r5: 71 checks, 69 passed; the 2 failures
(HR and the employee could reach the corrected-copy step) were fixed in release 2 and pass above (checks
"amend: HR cannot make the copy", "amend: employee cannot make the copy").

### Browser run for the tutorial video (cycle 2099)

Every step of one cycle was clicked in a browser (Edge, Playwright) with the same kind of test accounts, each step
after Blast Email opened from the link in the real mail of the site's Email Queue. Recorded as
"Magick Performance - Tutorial 2026-12.mp4" (16 min 13 s, 16 chapters) in the user-guide folder. The recording
browser answered one call: Frappe's lookup of the workflow's action-confirmation setting (testerp has no read on
Workflow for Employee; the answer, 0, is the value both workflows have), and the Flow panel's two list calls
(empty list). Every step itself ran on the server unchanged.

### Clean-up after release 2 (17 Dec 2026, after the recording)

Deleted: 6 test evaluations, 25 test goal sheets (7 submitted ones first cancelled by their line manager test
account), 10 test Performance Settings (cycle years 2086, 2088, 2092-2099), 5 User Permissions of the test users,
the 4 test employees and the 4 test users. The six notifications were switched off again. Afterwards testerp
holds 3 Performance Settings, 13 goal sheets and 5 evaluations, the same counts as before the deploy, and no
unsent mail in the Email Queue. Sent test mails stay in the Email Queue history.

