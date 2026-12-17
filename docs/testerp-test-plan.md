# Test on testerp (prepared 17 Dec 2026)

From 17 Dec 2026 the app is tested on testerp, not on the laptop lab (Adam: "gaperlu local docker lagi pake
testerp aja", with no extra AWS cost). This page is the plan; nothing below has been done yet except the reading
in "testerp today" and step 1.

## How the code reaches testerp

- The image workflow `frappe-image` (infra repo `nuos-infrastructure-devops`) takes magick_performance from
  **General-Magick-Industries/magick_performance, branch main**, not from AdamBravia/magick_performance where
  pull request #2 is.
- That `main` is at e88f5c1 (12 Jun 2026). Branch `fix/2026-12-16-reports-workspace` (209245e) sits on top of it:
  a fast-forward of 60 commits (4 from the September QA, 56 from 15-17 Dec).
- A push to the app repo does not start a build. After the code is on that `main`: GitHub → infra repo →
  Actions → frappe-image → Run workflow → `main`. It builds one image with the newest commit of all seven apps,
  rolls it out to `erp-trial` and runs `bench build` + `bench migrate --skip-failing`.
- Cost: no new AWS resource (same pods, same volume). The only addition is one more image in ECR, as with every
  deploy. Nothing is scaled up.
- Production is not touched: it is deployed by Terraform with a fixed image tag, and promotion is on hold.

## testerp today (read with GET only, 17 Dec 2026, counts only)

| What | testerp now | after the deploy (expected) |
|---|---|---|
| magick_performance | June version (e88f5c1) | 209245e |
| Server Scripts of the module | 6 | 12 |
| Client Scripts of the module | 7 (incl. the old "KRA and Goal Setup"; "Rating Criteria Auto" off) | 11 from the fixture + the old one = 12 |
| Custom DocPerm rows (Settings / goal sheet / evaluation) | 4 / 4 / 11 | 23 in all, as `fixtures/custom_docperm.json` |
| Line Manager on goal sheets | read, write, create, delete, submit, cancel, amend | read, write, create, submit, cancel, amend (no delete) |
| The six notifications | all disabled | the fixture has them enabled (F32): expect them on after the migrate |
| Reports Cycle Progress, Score Distribution, Manager Queue, Recommendations | none | 4 |
| Performance Settings field Evaluation Deadline | missing | present |
| Workflow State "Cancelled", action "Cancel" | exist already | unchanged |
| Default outgoing mail account | "Trial ERPNext" | unchanged |
| Performance Settings | 3 (2025, 2026, 2027), all draft | unchanged |
| Goal sheets | 13 (5 approved, 2 cancelled) | unchanged |
| Evaluations | 5 (1 Finalized, 2 before 2026, none submitted) | unchanged |
| Shares on the three documents | 0 | 0 |
| Active employees | 114: 65 without Reports To, 13 without a user | unchanged |
| Test accounts with Adam's plus-addresses | none | three to create (step 4) |

Adam's own testerp account has HR Manager, System Manager, HR User, Line Manager and Employee, so it cannot stand
in for a plain employee or a plain line manager.

## Steps (each needs Adam's go-ahead; he clicks where a page changes data)

1. **Code to the deploy branch.** Done 17 Dec 2026: branch `fix/2026-12-16-reports-workspace` is on
   General-Magick-Industries/magick_performance, pull request
   https://github.com/General-Magick-Industries/magick_performance/pull/1 into `main` (61 commits, no conflicts).
   Adam merges it; the merge alone builds nothing.
2. **Backup of testerp** before the build: `bench --site testerp.globalmagicko.com backup` in the `erp-trial-app`
   pod (Rancher → nonprod-frappe → the pod → Execute Shell). Write down the file names.
3. **Build and roll out:** Run workflow `frappe-image` on `main`. Before that, compare the other six apps' commits
   in the run summary with `app-versions.txt` of the image testerp runs now: anything new there comes along.
   Read the `erp-trial-bench-build` log to the end (`--skip-failing` hides failed patches).
4. **Right after the migrate:** disable the six Magick Performance notifications again (Notification list), unless
   Adam wants them on. Check the "after" column above. Create three test users with Adam's plus-addresses
   (employee, line manager, HR Manager) and two test employees in one company, the employee reporting to the
   manager; use a far cycle year (2099) for the test cycle.
5. **Test cycle** (as in `docs/test-report-2026-12-16.md`, pass 3): settings, Blast Email, goal sheet, reject and
   revise, approve, evaluation, revision, finalize, HR change of a Finalized evaluation. Every mail goes to a
   plus-address; the queue worker on testerp sends at once, so only test accounts take part.
6. **New this week: cancel and correct** (not yet run anywhere):
   - line manager: Actions → Cancel on the approved test goal sheet → status Cancelled;
   - line manager: Amend → copy `...-2099-1`, status Draft, opens for the employee, the old goals are in it;
   - employee corrects and sends it; line manager approves; an evaluation can be started from the copy;
   - refused: employee and HR get no Cancel action, and an API cancel by them is refused; the line manager cannot
     cancel their own goal sheet; a cancel while an evaluation exists is refused with the HR message.
7. **Pre-2026 rule:** as HR, open one of the 2 evaluations from before 2026 and save it without changes; every
   score and the header must stay the same (compare with the backup).
8. **Clean up:** delete the test cycle, test employees and test users, or list what stays.

## Before a real cycle (not part of the test)

65 of 114 active employees on testerp have no Reports To, and 13 have no user. With this release only the line
manager from Reports To can approve a goal sheet or finalize an evaluation, so those people would be stuck. If
production looks the same, HR fills Reports To (and the managers' users and the Line Manager role) first.
