# Task Manager

A simple Python console app to manage daily tasks.

Repository: https://github.com/yassine-tarki/task-manager

Current version: **Version 2** (Part 2 of the Git / GitHub project)

## Features

### Version 1

- **1. Add a task**: empty titles are rejected
- **2. Display tasks**: shows each task with its number and its status
- **3. Search**: finds tasks that contain a keyword
- **0. Exit**

### Version 2

- **4. Edit a task**: select a task by its number and replace its title
- **5. Delete a task**: select a task by its number, confirm with `y`, and remove it
- **6. Mark as completed**: a task is shown as `[To Do]` or `[Completed]`
- **7. Show the tasks to do**: lists only the tasks that are not completed yet
- **Saving (extension)**: tasks are saved in `tasks.json` and reloaded on the next run

A task number that does not exist shows a clear message and the program keeps running.

## How to run

Open the folder in VS Code, open `main.py` and click **Run Python File**.

The file `tasks.json` is created automatically next to `main.py` the first time a
task is added. Delete it to start again from an empty list.

## Steps completed

### Part 1

- [x] Wrote and tested `main.py`
- [x] Created the Git repository and first commits
- [x] Added the search feature
- [x] Published on GitHub (first push)
- [x] Updated the README (second push)

### Part 2

- [x] Added the Edit, Delete and Mark as completed features
- [x] Added saving to a JSON file (optional extension)
- [x] Tested every menu option, including wrong task numbers
- [x] Added option 7 on a separate branch, `feature/show-pending-tasks`
- [x] Opened, reviewed and merged Pull Request #1 into `main`
- [x] Retrieved the merged `main` with `git pull`

## Git workflow used

This part was done individually. The branch, Pull Request, review and merge below
were all carried out on this repository under the account `yassine-tarki`.

| Step | Command / action |
| --- | --- |
| Create the branch | `git switch -c feature/show-pending-tasks` |
| Record the change | `git add main.py` then `git commit` |
| Publish the branch | `git push -u origin feature/show-pending-tasks` |
| Open the Pull Request | [#1](https://github.com/yassine-tarki/task-manager/pull/1), targeting `main` |
| Review the changes | comment left on the Pull Request diff |
| Merge | merge commit `3e84050` on `main` |
| Update the local copy | `git switch main` then `git pull origin main` |
