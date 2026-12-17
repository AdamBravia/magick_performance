# Test on testerp (plan of 17 Dec 2026, now a record)

From 17 Dec 2026 the app is tested on testerp, not on the laptop lab (Adam: "gaperlu local docker lagi pake
testerp aja", with no extra AWS cost). This page was the plan; every step below has been done. Results:
`docs/testerp-results-2026-12-17.md`. Deploy record: `DEPLOY.md`, "Where it runs now".

## How the code reaches testerp

- The image workflow `frappe-image` (infra repo `nuos-infrastructure-devops`) takes magick_performance from
  **General-Magick-Industries/magick_performance, branch main**, not from AdamBravia/magick_performance.
- A push or a merge to the app repo builds nothing. After the code is on that `main`: GitHub → infra repo →
  Actions → frappe-image → Run workflow → `main`. It builds one image with the newest commit of all seven apps,
  rolls it out to `erp-trial` and runs `bench build` + `bench migrate --skip-failing`.
- Cost: no new AWS resource (same pods, same volume); one more image in ECR per build. Nothing was scaled up.
- Production is not touched: it is deployed by Terraform with a fixed image tag, and promotion is on hold.

## testerp before and after (read 17 Dec 2026, counts only)

| What | before the deploy | after |
|---|---|---|
| magick_performance | June version (e88f5c1) | release 2, GMI `main` 372b1ff, image arm64-20261217-r6 |
| Server Scripts / Client Scripts / notifications of the module | 6 / 7 / 6 | 12 / 11 / 6 equal to the code (content hash per record). The old June client script "KRA and Goal Setup" was on testerp before the deploy; a migrate does not remove it |
| The six notifications | all disabled | still disabled after the migrate (Frappe keeps the site's Enabled flag); switched on by hand for the tests, off again after the clean-up |
| Reports Cycle Progress, Score Distribution, Manager Queue, Recommendations | none | 4 |
| Performance Settings field Evaluation Deadline | the plan listed it as missing | present (used in the video) |
| Default outgoing mail account | "Trial ERPNext" | unchanged |
| Performance Settings / goal sheets / evaluations | 3 / 13 / 5 | 3 / 13 / 5 after the clean-up |
| Active employees | 114: 65 without Reports To, 13 without a user | unchanged |

Adam's own testerp account has HR Manager, System Manager, HR User, Line Manager and Employee, so it cannot stand
in for a plain employee or a plain line manager; test accounts on Adam's own mail domain were used instead.

## Steps, as done

1. **Code to the deploy branch.** GMI pull requests
   https://github.com/General-Magick-Industries/magick_performance/pull/1 (merge 56bd3a2, image r5) and
   https://github.com/General-Magick-Industries/magick_performance/pull/2 (release 2, merge 372b1ff, image r6).
2. **Backup of testerp** before the build: `20261217_175843-testerp_globalmagicko_com-database.sql.gz`.
3. **Build and roll out:** frappe-image on `main`; the bench-build log was read to the end, no failed patch.
4. **After the migrate:** the column above was checked. Test users: an employee, a line manager, an HR Manager who
   also holds Employee and Line Manager, and a System Manager; test employees in MAGICKPRO SERVICES SINGAPORE (0
   real active employees). The HR test account's automatic "Employee" User Permission was removed (it cut its
   reports to one employee).
5. **Test cycle through the API** (cycle 2092): 87 of 87 checks passed, including reject and revise, approve,
   evaluation, revision, finalize, HR change of a Finalized evaluation, HR's own records, reports and lists.
6. **Cancel and correct:** passed (cancel by the line manager, copy -1 as Draft for the employee with the old goals,
   second copy refused, employee and HR refused, cancel refused while an evaluation exists, no mail).
7. **Pre-2026 rule:** of the 2 evaluations from 2025, one saved with no field changed; the other cannot be saved by
   anyone because its required Employee Progression Notes is empty (nothing changed).
8. **Browser run for the tutorial video** (cycle 2099): every step clicked, each step after Blast Email opened from
   its mail link. Found there: no read on Workflow and on Report for ordinary roles on testerp, and the wrong
   percent column of the band table (see the results page).
9. **Clean-up:** all test records, employees, User Permissions and users deleted; notifications off; counts back to
   3 / 13 / 5.

## Before a real cycle (not part of the test)

- 65 of 114 active employees on testerp have no Reports To, and 13 have no user. Only the line manager from Reports
  To can approve a goal sheet or finalize an evaluation, so those people would be stuck. If production looks the
  same, HR fills Reports To (and the managers' users and the Line Manager role) first.
- Read rights the app needs on Frappe doctypes (Workflow, Report, Kanban Board, Flow): since release 3 the app's
  patch adds them on migrate (`docs/permissions.md`, "Read rights on Frappe doctypes (release 3)"). An Employee
  User Permission on an HR account still limits the Employee list and documents ("What else HR has to keep right").
