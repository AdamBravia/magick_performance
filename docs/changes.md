# Changes since the June version (pull requests 1-4)

Release 3 is the last section below.


Production runs version 0.0.1 (June 2026). Between June and this pull request there was the release of
17 Sep 2026 (already on `main`, see DEPLOY.md "Release 2026-09-17"): permissions rebuilt, scores calculated on
the server, the locale bug that showed scores 100 times too high, the Blast Email limited to HR, Appraisee
readable by employees, stricter Employee link titles, and only approved goal sheets can start an evaluation.

Below: every change of pull request 2 (branch `fix/2026-12-16-reports-workspace`), oldest first; deploy-note commits are grouped in one row.

| Commit | What was wrong | What a user notices now | Files |
|---|---|---|---|
| 2e0a849 | The four reports, the workspace and the permissions of Performance Settings existed only in the old lab | HR has Cycle Progress, Score Distribution, Manager Queue, Recommendations and a workspace; employees and line managers can read Performance Settings | fixtures/report.json, workspace.json, custom_docperm.json, hooks.py |
| 4d542de | The daily reminder read a field Evaluation Deadline that did not exist, so it failed every day | Performance Settings has Evaluation Deadline (editable after submit) | fixtures/doctype.json |
| d8ff8a4 | Blast Email failed (a variable name the server-script sandbox refuses); drafts belonged to HR, so employees could not open them; employees could write manager fields; Finalized evaluations stayed editable; goal sheets could be sent without a line manager | Blast works and the employee owns their draft; manager fields and Finalized evaluations are protected; a goal sheet needs a line manager | fixtures/server_script.json, workflow.json |
| bd5c5ed | The old misspelt client script "Perfomance Settings" ran next to its copy | the form script runs once | fixtures/client_script.json |
| 3d7d4be, de23eb6, 82cb0fb | Deploy notes; old Performance Settings permission rows would stay after migrate | migrate removes them | DEPLOY.md, install.py |
| 03e08d3 | Frappe v16 deleted the workspace shipped as a fixture in the same migrate | the Magick Performance workspace stays | workspace file, hooks.py |
| b37e357 | The six notifications carried the old trial-cluster sender address | mail goes from the site's default account | fixtures/notification.json |
| 6a35235 | HR was refused on Score Distribution and Recommendations | both open for HR Manager and System Manager; HR can print and mail evaluations | fixtures/custom_docperm.json |
| 37fc2d9 | An employee could submit their own goal sheet through the API and skip approval | refused | fixtures/custom_docperm.json |
| 2b47b6d | A rename skipped every check | renaming is off | fixtures/doctype.json |
| f091a3a | One save rewrote the hand-typed 2025 results (final 4.0 became 2.67) | only HR can save pre-2026 results and the typed values stay (approved by Adam on 16 Dec 2026) | fixtures/server_script.json |
| 6a98a1b | The line manager came from a field anyone could type into; values were matched by names; HR could rate themselves | the line manager comes from the Employee record; nobody rates their own evaluation | fixtures/server_script.json |
| c2c5faa | HR User was HR in some places and not in others | HR User is not HR here (approved by Adam on 16 Dec 2026): read-only on evaluations, no reports | server_script.json, report.json, custom_docperm.json |
| 53b5d05 | Any line manager could open and save any evaluation by its name | only HR, the employee and their line manager | permissions.py, hooks.py |
| 4658aa8 | Every line manager saw all managers' waiting items | Manager Queue shows only your own | fixtures/report.json |
| 755dcd8 | Magick Performance was missing from the v16 sidebar and desktop | it has its own sidebar and desktop entry | workspace_sidebar/, desktop_icon/ |
| 415b5fa | Cycle Progress counted cancelled goal sheets as Approved | cancelled ones are ignored | fixtures/report.json |
| 59ddfc9 | Cycle Progress told HR to re-run the blast, which mails everyone again | new wording | fixtures/report.json |
| a68206d | A second run of the reminder on the same day mailed everyone again | at most one mail per person per day | fixtures/server_script.json |
| 3e8a9e7 | The migrate clean-up only printed a count | it names every row it removes | install.py |
| 7120a12 | Anyone could open another company's Performance Settings and its appraisee list | only HR, or staff of that company | permissions.py, hooks.py |
| 15d97fe, de502a6 | The reminder would mail real staff on any site after a migrate | it runs only where the site switch is on (waiting for Adam's yes) | fixtures/server_script.json |
| d636654 | Opening a goal sheet changed how Employee links look everywhere in the desk | only on the two Magick Performance forms | fixtures/client_script.json |
| 60de662 | The evaluation form loaded the goal sheet on every edit, and its weight rule differed from the server | no extra loading; same rule as the server | fixtures/client_script.json |
| d101157, 6f89ff7 | A line manager could approve their own goal sheet | only the employee's line manager approves (the HR exception was removed in pass 3, e96d6e6) | fixtures/workflow.json, server_script.json (new script "KRA and Goal Setup approval check") |
| 326a527 | An employee could start a colleague's evaluation; the pre-2026 rule could be escaped by re-linking; the manager could change the employee's own ratings; the employee could edit after submitting; extra rows could push the score over 5 | all refused or kept | fixtures/server_script.json |
| 2abe851, 44f4732, 473099e (deploy notes) | Deploy notes after the lab test | - | DEPLOY.md, server_script.json comments |

### Pass 3 on the local lab (17 Dec 2026)

Open points of the first independent check, then the claims of a second independent check of the pass 2
commits. One commit each, each migrated and re-tested on the lab.

| Commit | What was wrong | What a user notices now | Files |
|---|---|---|---|
| 5372810 | The pre-2026 refusal named the newer year after a re-link | the message names the stored year | fixtures/server_script.json |
| 6763a7e | HR could change their own 2025 result | refused, also for HR | fixtures/server_script.json |
| 4e11e54 | An HR save of a 2025 result took today's name, department, manager from the Employee record; an HR re-link moved it to a newer year | the header stays as stored | fixtures/server_script.json |
| 59fb0e0 | A share opened a record past the per-record check (a line manager could share a goal sheet with anyone) | shares and Assign To only to people who may open the record | permissions.py, hooks.py |
| b2c72b0 | After a re-org Manager Queue showed items to the former manager | the queue follows Reports To on the Employee record | fixtures/report.json |
| e96d6e6 | An HR Manager with the Line Manager role could approve any goal sheet, or submit their own Draft | only the employee's line manager approves | fixtures/server_script.json |
| 7091ec5 | Anyone could make a goal sheet for a colleague; a line manager could send a reportee's Draft and approve it | you start only your own goal sheet; Draft/Rejected saved by the employee, Pending by the line manager, goals unchanged while pending | fixtures/server_script.json (new script "KRA and Goal Setup guard") |
| af20dd1 | A line manager of another team could set employee_user to themselves and save a goal sheet | the per-record check reads the stored employee and creator | permissions.py |
| cd82763 | Rows sent with a new evaluation were kept (final score 175); the line manager could re-weight or delete rows and overwrite reflections; the employee could delete the manager's rows; a rating of 2 counted double; evaluations made before the settings existed never got rating rows | rows come from the goal sheet and settings; stored rows stay; only the saver's own inputs are taken; ratings 0-1 | fixtures/server_script.json |
| f27ea59 | HR could submit an evaluation through the API, which froze it | no role submits, cancels or amends evaluations | fixtures/custom_docperm.json |
| 46e3e89 | HR User saw every company's settings in the list but could not open them | HR User opens them (read only) | permissions.py |
| cf218d7 | Reminder manager mails went to the stored (old) manager; two escalations sent the employee's own text to the manager | mails go to the line manager from the Employee record, with a manager text | fixtures/server_script.json |
| 60cf215 | Cycle Progress showed the line manager stored on the goal sheet | the Line Manager column follows the Employee record | fixtures/report.json |
| 02bd918 | The reminder still asked for an evaluation on a cancelled goal sheet | only submitted goal sheets get evaluation reminders | fixtures/server_script.json |
| e1b3421 | The workspace showed Frappe's extra "Custom Documents" / "Custom Reports" cards (F24) | only the workspace's own cards | workspace file |

### 17 Dec 2026, Adam's decisions

| Commit | Before | After | Files |
|---|---|---|---|
| 77d0b21 | Only Administrator could cancel an approved goal sheet, and Amend failed (the copy kept the status Approved); an evaluation stayed linked to a cancelled sheet | the line manager cancels (workflow step Cancel → Cancelled) and amends; the copy is a Draft owned by the employee; cancel refused while an evaluation exists. Not run on a site at that time; passed on testerp on 17 Dec 2026 (release 2) | fixtures/workflow.json, workflow_state.json, workflow_action_master.json, doctype.json (status option Cancelled), custom_docperm.json (Line Manager create/cancel/amend), server_script.json (cancel check, amend, guard), hooks.py |
| docs | "Communicate to Employee" and the reminder switch were open | dropped; reminder kept, off | docs only |

### Release 2 after the first testerp run (17 Dec 2026)

The branch reached testerp through the GMI organisation repository: pull request #1
(https://github.com/General-Magick-Industries/magick_performance/pull/1, merge 56bd3a2) built image
arm64-20261217-r5; the first run there found the points below. They were fixed in one commit, merged through
pull request #2 (https://github.com/General-Magick-Industries/magick_performance/pull/2, merge 372b1ff) and built
as image arm64-20261217-r6. The test run after it passed 87 of 87 checks (testerp-results-2026-12-17.md).

| Commit | What was wrong | What a user notices now | Files |
|---|---|---|---|
| 02af392 | HR holding the Line Manager role could reject goal sheets and finalize or send back evaluations of anyone; HR holding the Employee role could press Submit for Approval, Submit Self Review and Revise on anyone's record | each step only by its owner (employee or line manager), HR included; HR can still correct a record without changing its status | fixtures/server_script.json ("KRA and Goal Setup guard", "Performance Evaluation") |
| 02af392 | HR could edit their own goal sheet while it waited for their manager, and was treated as HR on their own records | on their own records HR is an employee | fixtures/server_script.json |
| 02af392 | The manager stored on a sheet stayed as it was at the blast; after a Reports To change the review mail went to the former manager | the stored manager follows today's Reports To on every save until the sheet is approved or the evaluation Finalized | fixtures/server_script.json |
| 02af392 | Blast Email ran on unsubmitted settings, and mailed everyone who had any sheet of the cycle again, also when it was with the manager, approved or cancelled (the link could point to the cancelled sheet) | refused until the settings are submitted; no mail when the sheet is Pending or Approved; cancelled-only employees skipped, each with a reason in the summary | fixtures/server_script.json ("Performance settings blast mail") |
| 02af392 | The employee could make the corrected copy (Amend) through the API | only the line manager | fixtures/server_script.json ("KRA and Goal Setup amend") |
| 02af392 | Self Review was read-only for every holder of the Line Manager role, also on their own evaluation | the rating tables open by the person's place on the record (employee, line manager, HR on others) | fixtures/client_script.json ("Performance Evaluation Self rating") |
| 02af392 | The "Submitted by Employee" mail was plain; the Approved mail promised a separate mail when the evaluation starts, which does not exist | HTML mail with an "Open & Review the Evaluation" button; the Approved mail says the employee starts the evaluation themselves | fixtures/notification.json |
| docs | Docs said a migrate may switch the notifications on (F32) | it does not: the site's Enabled flag is kept (seen on testerp) | docs |
| docs | The browser run for the video found two site settings and one form defect the API run could not see | documented then; both fixed in release 3 (below) | docs |

### Release 3 (17 Dec 2026)

Asked for by Adam after release 2: fix the known limits and edge cases, colour the reports, stop the Kanban
Board message. Pull request #4 (https://github.com/General-Magick-Industries/magick_performance/pull/4, commit
6f586c5, merge 5f3dd7f), image arm64-20261217-r7. The browser run then found "Not permitted ... Flow Agent";
release 3.1 adds that read right (see the last row). Test results: testerp-results-2026-12-17.md, "Release 3".

| What was wrong | What a user notices now | Files |
|---|---|---|
| A manager could send an evaluation back with no reason; the mail had none | Actions → Reject opens a box for the reason; the server refuses an empty one; new field Reason for Revision; the "Revision Requested" mail shows it | doctype.json, client_script.json ("Performance Evaluation actions"), server_script.json ("Performance Evaluation"), notification.json |
| A goal sheet could be rejected with an empty reason | the same box on goal sheets; the server refuses an empty Rejection Reason | client_script.json ("KRA and Goal Setup actions"), server_script.json ("KRA and Goal Setup guard") |
| No "are you sure" question on any Actions step | every step but Revise asks first, in a sentence that says what happens | client_script.json (the two "actions" scripts) |
| The band table showed percent ranges that did not match the bands | it shows the final-score range of each band | client_script.json ("Performance Evaluation") |
| HR with an Employee User Permission got one employee from Get Employee and empty reports | Get Employee reads on the server for HR (no 1000 limit); the reports have no Link columns, so no row is dropped | server_script.json ("Performance Settings get appraisees"), client_script.json ("Performance Settings Form"), report.json |
| Reports in plain text | colours for statuses, bands, scores, recommendations, days waiting; names and documents are links; Cycle Progress says why someone is stuck ("HR: fill Reports To", "HR: give the employee an ERPNext user") | report.json |
| "does not have doctype access ... Kanban Board", "No permission for Workflow", "No permission for Report", "Not permitted ... Flow Model" for ordinary users (site rows had replaced Frappe's standard rows) | gone: patch site_read_permissions_2026_12 adds read rows (Kanban Board: Desk User; Workflow: Employee, Line Manager, HR Manager; Report: Line Manager, HR Manager; Flow Model: All) with Frappe's add_permission, which keeps every existing right | patches/, patches.txt, hooks.py (after_install), install.py |
| Saving the corrected copy (Amend) mailed nobody | the employee gets "Your KRA & Goal Setup {year} Was Reopened for Correction" with the link | notification.json ("KRA and Goal setup corrected copy", new) |
| A goal sheet or evaluation HR made for someone belonged to HR; the employee could not open it | it belongs to the employee | server_script.json ("KRA and Goal Setup guard", "Performance Evaluation") |
| Blast Email made a sheet for employees without a user (nobody could open it) and said nothing about missing line managers; Blast Email Date was required and unused | no sheet and no mail for them, listed; people without a line manager listed; Blast Email Date read-only, filled by the first blast | server_script.json ("Performance settings blast mail"), doctype.json |
| The Blast Email button showed on drafts and to everyone | only on submitted settings, only to HR | client_script.json ("Performance Settings Form") |
| Settings could be submitted without the Evaluation Deadline (no evaluation reminders) or without appraisees | Submit needs both deadlines, the evaluation one not earlier, and appraisees | server_script.json ("Performance Settings submit check", new) |
| Employee Progression Notes was required on every save; a 2025 record with none could not be saved at all | required only on Submit Self Review | doctype.json, server_script.json |
| Long goal texts were cut in the table | every goal is listed in full under the table, on the goal sheet and the evaluation | client_script.json ("KRA and Goal Setup goals in full", "Performance Evaluation Description") |
| The daily reminder mailed people who had left, and a failed mail was silent | it skips employees who are not Active; failures go to the Error Log | server_script.json ("Performance Reminder Daily") |
| Release 3.1: "Not permitted ... Flow Agent" still showed on testerp (the Flow panel reads Flow Agent as well as Flow Model) | gone: patch site_read_permissions_2026_12_flow_agent adds read for All on Flow Agent | patches/ |
