# Git / GitHub Project – Part 2

**Course:** Collaborative Tools with Git / GitHub — Year 1, Semester 1
**Student:** Yassine Tarki *(replace with your full name as registered)*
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
| 6. Merge | Merge commit `3e84050` on `main` |
| 7. Update the local copy | `git switch main` then `git pull origin main` |

The branch was deliberately **not** deleted after the merge, so the contribution
branch, the Pull Request and the merge commit all stay visible in the repository.

| Commit | Message |
| --- | --- |
| `e59d3fe` | Add task editing feature |
| `4e48659` | Add task deletion feature |
| `88f0cea` | Add mark as completed feature |
| `d358591` | Save and reload tasks using a JSON file |
| `64075bf` | Update README for version 2 |
| `fe368ad` | Add an option to show only the tasks to do *(on the branch)* |
| `3e84050` | Merge pull request #1 *(branch merged into `main`)* |

Each feature is a separate commit, so the history shows what was added at each step.

## 5. What was not done

Section 2 of the brief asks for a reciprocal collaboration between two pairs. As
the work was done individually, that exchange did not take place: there is no
contribution from another student in this repository and no Pull Request of mine in
another student's repository. What is demonstrated instead is the same workflow on
my own repository — a branch separate from `main`, a Pull Request targeting `main`,
a review comment, a merge, and `git pull` to update the local copy.

## 6. Screenshots

*(Insert your screenshots here. Suggested captures: the two branches on GitHub; Pull
Request #1 with its "Merged" badge; the review comment; the commit list on `main`
showing the merge commit; the commit graph; the program running in the terminal.)*
