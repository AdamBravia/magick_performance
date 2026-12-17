# Deploying Magick Performance to a baked-image cluster (testerp / prod)

The app has no controllers: all behaviour lives in fixtures under `magick_performance/fixtures/` and is
applied by `bench --site <site> migrate` (fixture sync + the `after_migrate` hook in `install.py`).

## Never at runtime

Do not run `bench get-app` or `install-app --force` inside a running pod of the trial or production
cluster. Bake the new commit into the image, roll the deployment, then migrate once.

## Where it runs now (17 Dec 2026)

- **testerp**: release 3.1, image arm64-20261217-r8 (frappe-image run https://github.com/General-Magick-Industries/nuos-infrastructure-devops/actions/runs/50092510873), built from
  General-Magick-Industries/magick_performance `main` 955dc53 (pull requests #4 and #5). The bench-build pod
  finished with no error, fail, traceback or skip line. All 14 server scripts, 14 client scripts, 7 notifications
  and 4 reports on the site equal the fixture (content hash per record). Test results:
  docs/testerp-results-2026-12-17.md.
- Rollback image for testerp: arm64-20261217-r6 (release 2), arm64-20261217-r5 (release 1) or arm64-20261203-r4
  (before this app's changes). Database backups in the site's private backups folder on testerp:
  `20261217_175843-testerp_globalmagicko_com-database.sql.gz` (before release 1) and
  `20261217_215157-testerp_globalmagicko_com-database.sql.gz` (before release 3).
- **Production**: still the June version (0.0.1). Not deployed; promotion is on hold.

## Release 3 (17 Dec 2026, GMI pull request #4, commit 6f586c5)

Asked for by Adam on 17 Dec 2026: fix the known limits and edge cases, colour the reports, stop the Kanban Board
message. What changes (details in docs/how-it-works.md, "Edge cases and limits"; list in docs/changes.md):

- Schema: Performance Evaluation gets the field **Reason for Revision** (`revision_reason`, read-only on the form,
  written through the Reject box); Employee Progression Notes is no longer a required field (the server requires
  it on Submit Self Review); Performance Settings: Blast Email Date read-only and not required.
- New server scripts: "Performance Settings get appraisees" (API `magick_performance_get_appraisees`) and
  "Performance Settings submit check" (Before Submit). Changed: KRA and Goal Setup guard, Performance Evaluation,
  Performance settings blast mail, Performance Reminder Daily. Now 14.
- New client scripts: "KRA and Goal Setup actions", "Performance Evaluation actions", "KRA and Goal Setup goals
  in full". Changed: Performance Settings Form, Performance Evaluation, Performance Evaluation Description. Now 14.
- New notification "KRA and Goal setup corrected copy" (arrives **switched on** on a site that does not have it);
  "Performance Evaluation Revision Requested" shows the reason. Now 7.
- The four reports: no Link columns, colours and links in their JavaScript.
- **Patch** `magick_performance.patches.site_read_permissions_2026_12` (post_model_sync) and `after_install`: adds
  read rows on Frappe doctypes (Kanban Board: Desk User; Workflow: Employee, Line Manager, HR Manager; Report:
  Line Manager, HR Manager; Flow Model and Flow Agent: All, only where they exist; Flow Agent through the second
  patch `site_read_permissions_2026_12_flow_agent`, release 3.1) with `frappe.permissions.add_permission`, which
  keeps every existing right. This is a change to site permissions outside the app's own doctypes; on production
  it adds Kanban Board for Desk User, Report for HR Manager and Line Manager, and Workflow for Line Manager and HR
  Manager (production already has Workflow for Employee). Read only.
- Deploy as release 2: merge into GMI `main`, run frappe-image on `main` with deploy checked; the bench-build pod
  migrates. Backup taken first on testerp: `20261217_215157-testerp_globalmagicko_com-database.sql.gz`.

## Release 2 (17 Dec 2026, GMI pull request #2, merge 372b1ff)

Fixes from the first testerp run (docs/changes.md, last table): each workflow step only by its owner (employee
or line manager), HR included; HR on own records is an employee; the stored manager follows today's Reports To
until approval / Finalize; Blast Email only on submitted settings, no mail to sheets already with the manager or
approved, cancelled-only employees skipped; only the line manager makes the corrected copy; rating tables open by
the person's place on the record; the Submitted-by-Employee and Approved mails reworded. Fixtures only (server
scripts, one client script, notifications); no schema change. Deploy: merge into GMI `main`, run frappe-image
on `main` with deploy checked; the bench-build pod migrates.

## Release 2026-09-17 (branch `fix/qa-2026-09-17`)

What changes on the site after `bench migrate`:

| Area | Change |
|---|---|
| Performance Settings | readable by roles Employee and Line Manager (Custom DocPerm); Permission Query Server Script is role/company based instead of a hard-coded e-mail allow-list |
| Performance Evaluation | permissions rebuilt: Employee create/read/write/submit on own records only (no delete/cancel/amend); Line Manager read/write/submit; HR User read/write/create/cancel; HR Manager and System Manager full. `after_migrate` removes stale permission rows that are not in the fixture |
| KRA and Goal Setup | Line Manager loses create/delete/amend; new KRA defaults the Employee to the logged-in user |
| Scoring | Before Save Server Script computes total goal / self / manager score, final score (0–5) and `performance_band` on every save; Client Script no longer parses locale-formatted strings (root cause of the 100× scores under locale `id`) |
| Auto-populate | New evaluation fills goal, self-review and manager-review rows in the browser (company/cycle taken from the KRA), no "Performance Settings undefined-…" warning |
| Blast e-mail API | only HR Manager / System Manager may trigger the cycle e-mail; no per-row commit |
| Appraisee | Property Setter `ignore_user_permissions = 1` on `Appraisee.employee` so employees can read their company's Performance Settings although it lists other employees |
| Employee links | stricter Employee link-title formatter on the two forms (Reports To no longer shows the employee's own name) |

## Release 2026-12-16 (branch `fix/2026-12-16-reports-workspace`)

Builds on the 2026-09-17 release. It was tested on the local lab on 16-17 Dec 2026 (docs/test-report-2026-12-16.md), not yet on testerp: test it there first.

| Area | Change |
|---|---|
| Reports | New fixture `report.json`: Script Reports **Cycle Progress**, **Score Distribution**, **Manager Queue**, **Recommendations** (built in the lab on 13 Jul 2026, taken from the lab database backup of 5 Oct 2026). Roles: HR Manager, System Manager (HR User was removed in c2c5faa); Manager Queue also Line Manager. |
| Workspace | Standard workspace file `magick_performance/workspace/magick_performance/magick_performance.json` (not a fixture: on v16 `bench migrate` deletes every public workspace that has an app but no JSON file in that app, so a fixture workspace is created and deleted in the same migrate; seen on the local lab 16 Dec 2026): public Workspace **Magick Performance** (cards Reports, Documents, Setup). In the lab it was called "Performance", but HRMS ships its own standard Workspace "Performance", so the lab copy had overwritten it. Renamed so the two do not fight on migrate. Report links now open as query reports. |
| Performance Settings | New field `evaluation_deadline` (Date, editable after submit). The daily reminder script already reads it; without the field that script fails every day. |
| Performance Settings | Custom DocPerm rows now shipped (the 2026-09-17 notes promised Employee/Line Manager read access, but the rows were not in the fixture and `hooks.py` did not export them). Same five rows as the lab: HR Manager, HR User, System Manager, Employee (read), Line Manager (read). |
| Blast e-mail API | Fixed: the role check used a variable named `_roles`; Frappe's safe_exec refuses names that start with `_`, so the button failed. The blast now also hands each KRA draft to the employee as owner (Employee access to KRA is "only if owner"), and repairs that on a repeated blast. |
| Performance Evaluation | Server guard before scoring: for anyone who is not the employee's line manager or HR, manager fields (manager ratings, adjusted progression, feedback, recommendation, reason, adjustment notes) keep their stored values; a Finalized evaluation can only be saved by HR. Workflow: state Finalized is editable by HR Manager (was Employee). |
| KRA and Goal Setup | Cannot go to Pending Manager Approval without a line manager user (nobody could approve it). |
| Client Script | "Perfomance Settings" (old misspelt copy of "Performance Settings Form", same code, both enabled) is now disabled, so the form script runs once. |

Added after a read-only look at testerp (16 Dec 2026, 03.50; testerp runs the June version 0.0.1):
- `after_migrate` now also reconciles Custom DocPerm on **Performance Settings**. testerp has four older rows there
  (System Manager, HR Manager, HR User with write/create/delete, Employee read). Without this they would stay next to
  the shipped rows and HR User would keep write access. Expect the migrate line "removed N stale Custom DocPerm row(s)".
- **Notifications:** a migrate keeps each notification's Enabled flag as the site has it (Frappe skips that field
  when it imports the fixture). Seen on testerp on 17 Dec 2026: all six were off before and stayed off after the
  migrate. A site where they are off sends no step mails until someone switches them on.
- testerp has an old client script **"KRA and Goal Setup"** (June) that is not in the fixtures. Migrate does not delete
  it, so it keeps running next to "KRA and Goal Setup default employee". Disable it after migrate if both set the
  employee.

Local lab test, 16 Dec 2026 (real `bench migrate`, three test users, one full cycle; evidence in
`claude-hub\out\magick-performance-lokal-2026-12-16\`). Changes made after it, one commit each:
- Workspace shipped as a module file (a fixture workspace is deleted by v16's orphan sweep in the same migrate).
- Notifications: the hard-coded sender trialerp@globalmagicko.com removed (falls back to the default outgoing account).
- B3: HR Manager and System Manager get report, print, e-mail on Performance Evaluation (two reports were refused).
- F11: no submit for Employee and for Line Manager on evaluations; no cancel for Line Manager on goal sheets.
- F16: renaming switched off on the three doctypes.
- B1 (approved by Adam on 16 Dec 2026): records with cycle year before 2026 can be saved only by HR, and an HR save keeps the
  typed scores. Without it one save turned a typed final 4.0 into 2.67 "Fair".
- Guard: line manager from the Employee record, rows matched by id, nobody rates their own evaluation.
- HR User is not HR in this app (approved by Adam on 16 Dec 2026): out of the guard bypass and the reports, read-only on evaluations.
- B2: per-record permission hook (`permissions.py`): only HR Manager, System Manager, the employee and their line manager.
- F19: Manager Queue shows a line manager only their own queue.
- F21/F36: Workspace Sidebar and Desktop Icon files.
After these, on the lab: the full cycle passes for all three roles; every blocker check passes.

Pass 2 on the local lab (17 Dec 2026, 00:00-00:25), one commit each, each migrated and re-tested:
F23, F20, F08, F15, F14, F28 (reminder runs only when the site default `magick_performance_reminders` is 1;
to switch it on: `bench --site <site> execute frappe.db.set_default --args "['magick_performance_reminders', '1']"`),
F35, F34 (reminder off by default; Adam decided on 17 Dec 2026 to keep it in the app, off); and from an independent check: no self-approval on the Line Manager steps plus a Before Submit check on
goal sheets (a manager could approve their own), and a tighter evaluation guard (own evaluation only, no re-linking,
pre-2026 cut-off read from the database, who saves in which state, no added rows, progression 0-100, the manager
keeps the employee's own inputs). Still open, see the lab LOG.md: HR cannot cancel/amend an approved goal sheet
(decision), header fields re-fetched on an HR save of a 2025 record, sharing gets past the per-record hook
(share=0 on KRA rows), HR-User-only accounts untested, employees cannot open records others created for them.
(Pass 3 closed the header and sharing points and the HR User settings point; see below.)

Pass 3 on the local lab (17 Dec 2026), one commit each, each migrated and re-tested (docs/changes.md lists them):
- Pre-2026 results: HR cannot change their own; an HR save keeps the stored header (name, department, manager,
  year, goal sheet); the refusal names the stored year.
- Shares and Assign To only to people who may open the record (DocShare validate hook in `hooks.py`).
- Manager Queue and the reminder's manager mails follow Reports To on the Employee record; the escalations have a
  manager text.
- Goal sheets: new Before Save script "KRA and Goal Setup guard" (own goal sheet only; Draft/Rejected saved by the
  employee, Pending by the line manager with the goals unchanged); the approval check has no HR exception any more.
- The per-record check reads the employee and creator from the database.
- Evaluations: rows of a new evaluation always from the goal sheet and settings; on non-HR saves the stored rows
  are the truth and only the saver's own inputs are taken; ratings 0-1; no role can submit, cancel or amend.
- HR User can open the Performance Settings of every company (read only).
Decided by Adam on 17 Dec 2026: only the line manager approves a goal sheet; the line manager also cancels and
corrects (amends) an approved one; "Communicate to Employee" is dropped; the reminder stays in the app, off.
The cancel and amend change (workflow state Cancelled, two new server scripts, Line Manager create/cancel/amend on
goal sheets) has not run on any site yet: test it on testerp before production (see C).

Before migrating on production, check:
- **Back up the database first, and do not save an existing Performance Evaluation to test.** Production holds the 2025 results, typed in by hand, and the doctype keeps no change history (`track_changes` is 0). Production still runs the June version, whose script recalculates the scores on every save; until this release is on production, a save there can replace a typed result for good. With this release, records with a cycle year before 2026 are saved only by HR and keep their typed values and header; every other evaluation is still recalculated on save.
- **Performance Reminder Daily** is enabled in the fixture, but it does nothing unless the site default `magick_performance_reminders` is 1 (off by default; see step B7). When on, it acts on submitted Performance Settings with a deadline in reach (D-7 to 7 days overdue).
- The Workspace sidebar entry: the app ships a Workspace Sidebar and a Desktop Icon for "Magick Performance" (755dcd8). The sidebar was seen in a browser on the lab (pass 3 screens); the desktop icon was not looked at. Check both on testerp.

## Steps

Documentation: `docs/how-it-works.md`, `docs/permissions.md`, `docs/changes.md`, `docs/test-report-2026-12-16.md`.

### A. Trial site first (testerp)

The testerp plan of 17 Dec 2026, now a record of what was done (before and after counts, steps, clean-up):
`docs/testerp-test-plan.md`.

1. **Backup:** `bench --site <site> backup` and copy the database file off the cluster. Write down its path.
2. **List what is there now** (read only), and keep the lists with the backup:
   - Custom DocPerm rows on Performance Settings, KRA and Goal Setup, Performance Evaluation;
   - Server Scripts and Client Scripts of module Magick Performance, and the six notifications with their Enabled flag;
   - the roles of the accounts HR uses (HR Manager? HR User only?);
   - the site's default outgoing mail account;
   - DocShare rows on KRA and Goal Setup, Performance Evaluation and Performance Settings (shares made before
     this release stay; remove the ones given to people outside HR, the employee and the line manager);
   - the number of evaluations with docstatus 1 (expected 0: after this release no role can cancel them).
3. **Mail safety:** the trial site holds real staff addresses. Before the migrate, decide: mute outgoing mail on
   the site, or test only with a cycle whose appraisees are test accounts. The reminder stays off unless the site
   switch is set (step B7).
4. **Build the image** from this commit and roll it out; wait until every pod runs it. Never `bench get-app` at runtime.
5. **Migrate once:** `bench --site <site> migrate`, then `bench --site <site> clear-cache`. Stop if the log has an
   error, a "Skipping fixture" line or "Deleting entity Workspace Magick Performance". Note every
   "magick_performance: removing Custom DocPerm ..." line; they should match the rows from step 2 that are not in
   `fixtures/custom_docperm.json`.
6. **Checks after the migrate** (expected result in brackets):
   - Custom DocPerm on the three documents equals `fixtures/custom_docperm.json` [23 rows; the 14 level-0 rows are listed in `docs/permissions.md`];
   - 14 Server Scripts of the module, 14 Client Scripts from the fixture ("Perfomance Settings" and "Rating
     Criteria Auto" disabled); testerp also keeps its old June client script "KRA and Goal Setup";
   - Performance Settings has the field Evaluation Deadline; Performance Evaluation has Reason for Revision;
   - the seven notifications: Enabled flag as before for the six old ones (a migrate keeps it; seen on testerp);
     "KRA and Goal setup corrected copy" arrives switched on: switch it off if the others are off;
   - Patch Log has both `site_read_permissions_2026_12` patches; the read rows of docs/permissions.md
     ("Read rights on Frappe doctypes") exist;
   - Magick Performance shows in the sidebar (seen on the lab) and on the desktop (not looked at so far);
   - as an HR Manager account (not Administrator): the four reports open;
   - as the real HR account: the reports show the same rows as for Administrator (F22: User Permissions);
   - site default `magick_performance_reminders` is not set or 0:
     `bench --site <site> execute frappe.db.get_default --args "['magick_performance_reminders']"`;
   - every appraisee's Reports To has a user with the role Line Manager: only that person can approve the goal
     sheet and finalize the evaluation (no HR exception). Otherwise only Administrator can approve it.
7. **Test cycle** with test accounts only (employee, line manager, HR): settings, Blast Email, goal sheet,
   approve and reject, evaluation, revision, finalize. Expected results: `docs/test-report-2026-12-16.md`.
   Then save one 2025 record as HR and compare all its scores with the backup [nothing changes].
8. Remove the test cycle and test accounts, or list what you keep.

### B. Production

1. Do A on the trial site first; no production migrate before it passed.
2. **Backup** (numbered and written down, like A1). Without it there is no way back: a save cannot be undone.
3. **List what is there now**, as in A2. Check how many evaluations exist per cycle year and that every 2025
   evaluation has its goal sheet link and a cycle year (the pre-2026 rule reads the cycle year).
4. Image, rollout, `bench --site <site> migrate`, `clear-cache`, as A4-A5.
5. **Read-only checks** as in A6. Do not save any existing evaluation to "test" it.
6. HR fills the Evaluation Deadline of the cycles that should get evaluation reminders.
7. Switch the reminder on only when HR wants it (Adam, 17 Dec 2026: keep it off for now):
   `bench --site <site> execute frappe.db.set_default --args "['magick_performance_reminders', '1']"`
   (tried on the lab: read 0, set 1, read 1, set back to 0). To switch it off again, the same with '0'.

### C. What the trial site showed (17 Dec 2026)

- F22: an "Employee" User Permission (all documents) on an HR account cut the reports to that one employee
  under release 2. Release 3 reports have no Link columns: an HR test account with that User Permission saw all
  4 rows of Cycle Progress (test of release 3). It still limits the Employee list and the documents themselves;
  on production 2 of 8 enabled HR Manager users and 3 of 9 System Manager users have one. Check those accounts
  before HR runs a cycle with them.
- F32: a migrate does not switch the notifications on or off; a notification new to the site arrives switched on.
- Goal sheet cancel and amend by the line manager: works; employee and HR refused; refused with an evaluation
  started; since release 3 the corrected copy mails the employee. (docs/testerp-results-2026-12-17.md)
- testerp had no read on Workflow for Employee, on Report for HR Manager and Line Manager, on Kanban Board for
  ordinary users and on Flow Model / Flow Agent for All, so the browser showed access messages. Release 3 and 3.1
  add those read rows through the app's patches (docs/permissions.md); on testerp the browser run of release 3.1
  showed none of the messages and needed no workaround.
- On production the patch adds read on Kanban Board (Desk User), Report (HR Manager, Line Manager) and Workflow
  (Line Manager, HR Manager). On a site without the Flow app the Flow rows are skipped.
- The band table in the evaluation form shows the final-score range of each band (release 3).
- In a browser on testerp: the sidebar entry and every step were used in the recording of the tutorial video.
  The desktop icon was not looked at.
- Test data removed afterwards; counts back to before the deploy (docs/testerp-results-2026-12-17.md).

## Rollback

The only real rollback is: deploy the previous image, then **restore the database backup** from step A1 / B2
(`bench --site <site> restore <file>`), then `bench --site <site> migrate`. Deploying the old image alone does not
bring the old state back: fixtures never delete records, so this release's scripts, reports, permission rows and
workspace would stay, and the rows the clean-up removed would not come back.
