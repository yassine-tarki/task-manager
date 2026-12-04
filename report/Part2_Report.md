# Git / GitHub Project – Part 2

**Course:** Collaborative Tools with Git / GitHub — Year 1, Semester 1
**Student:** Yassine Tarki
**Student ID:** *(to complete)*
**Date:** 4 December 2026
**Repository:** https://github.com/yassine-tarki/task-manager
**Pull Request:** https://github.com/yassine-tarki/task-manager/pull/1

## 1. Team format

This part was completed **individually**, with the teacher's agreement that the
project could be submitted on an individual basis. There is therefore no partner
pair and no second repository. The branch, Pull Request, review and merge in
section 4 were all carried out on my own repository, under `yassine-tarki`.

## 2. Version 2 of the application

Version 2 extends Part 1 in the same `main.py` and the same repository. The Part 1
options (Add, Display, Search, Exit) are unchanged.

| Option | Feature | Behaviour |
| --- | --- | --- |
| 1 | Add a task | Rejects an empty title |
| 2 | Display | Shows each task as `number. [status] title` |
| 3 | Search | Finds tasks containing a keyword, ignoring upper/lower case |
| 4 | **Edit a task** | Selects a task by its number and replaces its title |
| 5 | **Delete a task** | Selects a task by its number, asks `y/n`, then removes it |
| 6 | **Mark as completed** | Switches a task from `[To Do]` to `[Completed]` |
| 7 | **Show the tasks to do** | Lists only the tasks not completed yet |
| 0 | Exit | Ends the program |

**Saving (optional extension).** The list is written to `tasks.json` after every
change and read back at startup, so tasks survive from one run to the next. A
missing file, an unreadable file, or a Part 1 file with no `completed` field is
handled with a warning instead of an error.

**Task numbers that do not exist.** Options 4, 5 and 6 share one helper,
`ask_task_number()`. It prints a clear message and returns to the menu when the
list is empty, when the answer is not a whole number, or when the number is outside
the range. The program never stops on a wrong answer.

## 3. Testing

Every option was tested from the terminal. Each case below returns to the menu with
a readable message and no crash.

| Case tested | Result |
| --- | --- |
| Empty title on Add | `Error: the title cannot be empty.` |
| Task number `99` on a 3-task list | `Error: task number 99 does not exist (choose from 1 to 3).` |
| Letter `x` instead of a number | `Error: please type a task number (a whole number).` |
| Options 4, 5, 6 on an empty list | `The task list is empty.` |
| Delete answered `n`, then `y` | Cancelled and list unchanged; then removed |
| Marking an already completed task | `This task is already marked as completed.` |
| Quit and restart the program | Tasks and their status reloaded from `tasks.json` |
| `tasks.json` corrupted on purpose | Warning shown, program starts with an empty list |

## 4. Git / GitHub workflow

The Version 2 features were committed one by one on `main`. A further improvement
(option 7) was then taken through the full branch and Pull Request cycle.

| Step | Command / action |
| --- | --- |
| 1. Branch separate from `main` | `git switch -c feature/show-pending-tasks` |
| 2. Record the change | `git add main.py` then `git commit` |
| 3. Publish the branch | `git push -u origin feature/show-pending-tasks` |
| 4. Pull Request targeting `main` | Pull Request #1 |
| 5. Review the changes | Comment on the Pull Request listing what was checked in the diff |
| 6. Merge | Merge commit `6e8246f` on `main` |
| 7. Update the local copy | `git switch main` then `git pull origin main` |

The branch was deliberately **not** deleted after the merge, so the contribution
branch, the Pull Request and the merge commit all stay visible in the repository.

| Commit | Message |
| --- | --- |
| `6d63811` | Add task editing feature |
| `b40ffa3` | Add task deletion feature |
| `93c6f15` | Add mark as completed feature |
| `2a673b2` | Save and reload tasks using a JSON file |
| `fd09af6` | Update README for version 2 |
| `6f7a665` | Add an option to show only the tasks to do *(on the branch)* |
| `6e8246f` | Merge pull request #1 *(branch merged into `main`)* |

Each feature is a separate commit, so the history shows what was added at each step.

## 5. What was not done

Section 2 of the brief asks for a reciprocal collaboration between two pairs. As
the work was done individually, that exchange did not take place: there is no
contribution from another student in this repository and no Pull Request of mine in
another student's repository. What is demonstrated instead is the same workflow on
my own repository — a branch separate from `main`, a Pull Request targeting `main`,
a review comment, a merge, and `git pull` to update the local copy.

## 6. Evidence

Appendix A is a transcript of a full session in the terminal, showing every
Version 2 option in use. Appendix B lists the state of the repository: the two
branches, the Pull Request with its review and merge, and the commits on `main`.

![The two branches of the repository: `main` and the contribution branch](screenshots/01-branches.png)

![Pull Request #1, merged into `main`](screenshots/02-pull-request.png)

![The review comment left on the Pull Request](screenshots/03-review.png)

![The commits on `main`, one per feature](screenshots/04-commits.png)

![The branch leaving `main` and being merged back](screenshots/05-graph.png)

![`main.py` on `main` after the merge](screenshots/06-main-py.png)

## Appendix A — Terminal session

Recorded from a real run. The repeated menu is shown as `[menu]` after the first
time, to keep the transcript short.

```
=== TASK MANAGER ===
1. Add a task   2. Display   3. Search
4. Edit a task   5. Delete a task   6. Mark as completed
7. Show the tasks to do   0. Exit
Your choice: 1
Task title: Revise the Git commands
Task added successfully.

[menu]
Your choice: 1
Task title: Finish the Python report
Task added successfully.

[menu]
Your choice: 1
Task title: Read chapter 4
Task added successfully.

[menu]
Your choice: 2
--- Your tasks ---
1. [To Do] Revise the Git commands
2. [To Do] Finish the Python report
3. [To Do] Read chapter 4

[menu]
Your choice: 4
--- Your tasks ---
1. [To Do] Revise the Git commands
2. [To Do] Finish the Python report
3. [To Do] Read chapter 4
Task number: 3
Current title: Read chapter 4
New title: Read chapters 4 and 5
Task updated successfully.

[menu]
Your choice: 6
--- Your tasks ---
1. [To Do] Revise the Git commands
2. [To Do] Finish the Python report
3. [To Do] Read chapters 4 and 5
Task number: 1
Task "Revise the Git commands" marked as completed.

[menu]
Your choice: 2
--- Your tasks ---
1. [Completed] Revise the Git commands
2. [To Do] Finish the Python report
3. [To Do] Read chapters 4 and 5

[menu]
Your choice: 7
--- Tasks still to do ---
2. Finish the Python report
3. Read chapters 4 and 5

[menu]
Your choice: 5
--- Your tasks ---
1. [Completed] Revise the Git commands
2. [To Do] Finish the Python report
3. [To Do] Read chapters 4 and 5
Task number: 2
Really delete "Finish the Python report"? (y/n): y
Task "Finish the Python report" deleted successfully.

[menu]
Your choice: 2
--- Your tasks ---
1. [Completed] Revise the Git commands
2. [To Do] Read chapters 4 and 5

[menu]
Your choice: 4
--- Your tasks ---
1. [Completed] Revise the Git commands
2. [To Do] Read chapters 4 and 5
Task number: 99
Error: task number 99 does not exist (choose from 1 to 2).

[menu]
Your choice: 0
Goodbye!
```

## Appendix B — Repository evidence

```
Repository : https://github.com/yassine-tarki/task-manager  (public)
Branches   : feature/show-pending-tasks, main

Pull Request #1
  Title     : Add an option to show only the tasks to do
  URL       : https://github.com/yassine-tarki/task-manager/pull/1
  From      : feature/show-pending-tasks  ->  main
  State     : MERGED
  Opened    : 2026-12-04T17:34:00Z
  Merged    : 2026-12-04T17:34:43Z
  Author    : yassine-tarki
  Review    : 1 review (state: COMMENTED, by "yassine-tarki")

Commits on main (newest first)
  212c768  04 Dec 2026  Update the commit references after rewriting the history
  93a2864  04 Dec 2026  Add the Part 2 report
  4281f57  04 Dec 2026  Document option 7 and the Git workflow used
  6e8246f  04 Dec 2026  Merge pull request #1 from yassine-tarki/feature/show-pending-tasks
  6f7a665  04 Dec 2026  Add an option to show only the tasks to do
  fd09af6  04 Dec 2026  Update README for version 2
  1e74872  04 Dec 2026  Show the empty list message only once
  2a673b2  04 Dec 2026  Save and reload tasks using a JSON file
  93c6f15  04 Dec 2026  Add mark as completed feature
  b40ffa3  04 Dec 2026  Add task deletion feature
  6d63811  04 Dec 2026  Add task editing feature
  82d3daa  15 Nov 2026  Remove .gitignore
```
