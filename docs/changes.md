# Changes in pull request 2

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
| d101157, 6f89ff7 | A line manager could approve their own goal sheet | only the employee's line manager or HR approves | fixtures/workflow.json, server_script.json (new script "KRA and Goal Setup approval check") |
| 326a527 | An employee could start a colleague's evaluation; the pre-2026 rule could be escaped by re-linking; the manager could change the employee's own ratings; the employee could edit after submitting; extra rows could push the score over 5 | all refused or kept | fixtures/server_script.json |
| 2abe851, 44f4732, 473099e (deploy notes) | Deploy notes after the lab test | - | DEPLOY.md, server_script.json comments |
