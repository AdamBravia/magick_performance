# Permissions in Magick Performance

"HR" in this app means **HR Manager** or **System Manager** (approved by Adam on 16 Dec 2026). **HR User**
alone is not HR here. Administrator can do everything.

## Rights per role and document (level 0, from `fixtures/custom_docperm.json`)

| Document | Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Print / E-mail | Only own records |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Performance Settings | HR Manager | yes | yes | yes | yes | yes | yes | yes | yes | yes | |
| Performance Settings | System Manager | yes | yes | yes | yes | | | | yes | yes | |
| Performance Settings | HR User | yes | | | | | | | yes | yes | |
| Performance Settings | Line Manager | yes | | | | | | | | | |
| Performance Settings | Employee | yes | | | | | | | | | |
| KRA and Goal Setup | HR Manager | yes | yes | yes | yes | | | | yes | yes | |
| KRA and Goal Setup | System Manager | yes | yes | yes | yes | | | | yes | yes | |
| KRA and Goal Setup | Line Manager | yes | yes | | | yes | | | yes | yes | |
| KRA and Goal Setup | Employee | yes | yes | yes | | | | | | yes | yes |
| Performance Evaluation | HR Manager | yes | yes | yes | yes | yes | yes | yes | yes | yes | |
| Performance Evaluation | System Manager | yes | yes | yes | yes | yes | yes | yes | yes | yes | |
| Performance Evaluation | HR User | yes | | | | | | | | | |
| Performance Evaluation | Line Manager | yes | yes | | | | | | | | |
| Performance Evaluation | Employee | yes | yes | yes | | | | | | | yes |

Notes:
- HR User has no row at all on KRA and Goal Setup.
- Nobody except Administrator can cancel or amend an approved goal sheet (open point, see the test report).
- The goal-sheet rows still give the "share" right; sharing a record gives access past the per-record rule
  below (open point).
- After every migrate the app deletes any other Custom DocPerm row on these three documents, so the site ends
  with exactly this table. The migrate log names each row it removes.

## Which records each role sees

Two layers decide this:

1. **Lists, reports and link searches** use the Permission Query scripts:
   - Goal sheets and evaluations: HR (HR Manager, System Manager) see all; a line manager sees their own and
     those of the people who report to them directly; everyone else only their own.
   - Performance Settings: HR Manager, System Manager and HR User see all; everyone else sees the settings of
     their own company.
   - A user with no Employee record: nothing.
2. **Opening, saving, printing a single record** also passes the check in `permissions.py`. It lets in HR, the
   record's employee (or the user who created the record), and the employee's line manager from the Employee
   record. Everyone else is refused, even if they know the record's name. For Performance Settings, a non-HR
   user can open only the settings of their own company.

The Employee role is "only own records", so an employee sees only goal sheets and evaluations they created
themselves or that the blast made for them. A record HR typed in for them stays invisible to them.

## What else the server enforces

- Goal sheet approval: the Approve button is for the role Line Manager only. A non-HR user must be the
  employee's line manager from the Employee record, not the employee, and the sheet must be Pending Manager
  Approval; the API submit is refused otherwise. HR cannot approve (no Approve step and no submit right for HR
  Manager), so in practice only the line manager (or Administrator) approves.
- Evaluation:
  - A non-HR user can only start their own evaluation.
  - For non-HR users: Draft and Revision Requested can be saved only by the employee, Submitted by Employee only
    by the line manager. Finalized: only HR. HR can save in every state (not their own record).
  - The employee cannot write the manager's fields (manager ratings, adjusted progress, feedback,
    recommendation, reason, adjustment notes); the line manager cannot change the employee's own ratings,
    progress and notes.
  - Nobody rates their own evaluation, HR included (except on records from before 2026, where HR keeps full rights: open point).
  - For non-HR saves of an existing evaluation: rows added by hand are dropped, progress is cut to the range
    0-100, and the goal sheet and employee cannot be changed.
  - Renaming is off on all three documents.

## Reports

| Report | Opens for | What it shows |
|---|---|---|
| Cycle Progress | HR Manager, System Manager | one row per appraisee of a cycle, with the next action |
| Score Distribution | HR Manager, System Manager | per department: average, lowest, highest and band counts (Finalized only) |
| Recommendations | HR Manager, System Manager | Promotion / Raise / Maintain / PIP list |
| Manager Queue | HR Manager, System Manager, Line Manager | goal sheets and evaluations waiting for a manager; a line manager sees only their own queue |

## What HR User can and cannot do

- Can: read Performance Settings (and run reports on it), read evaluations they are allowed to see by the rules
  above (their own, or their team's if they are also a line manager).
- Cannot: change evaluations, open goal sheets of others, run the four reports, press Blast Email, change a
  Finalized evaluation or a result from before 2026.
- Not tested with an account that has HR User only.

## Results from before 2026

The 2025 results were typed in by HR, one by one; their state "Draft" is only a label. For any evaluation whose
cycle year (as stored in the database) is before 2026 (approved by Adam on 16 Dec 2026):

- Only HR can save it. Everyone else gets "The {year} results were typed in by HR. Only HR can change them."
- An HR save keeps every typed value: the scores, totals, final score, ratings, recommendation, reason,
  feedback and notes. Nothing is recalculated and no rows are added. The band stays as typed (empty).
- Moving the record to a newer goal sheet is refused for non-HR.
- Fields that ERPNext copies from the Employee record (name, department, designation, reports to, users) are
  probably copied again on that save, so they would show today's values (not tested; open point).
