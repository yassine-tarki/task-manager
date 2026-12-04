# Part 2 — what to send

## 1. Attach this file

- `report/Part2_Report.docx` — the report (2 pages plus two appendices)

## 2. Message to paste into Blackboard (or the email body)

> Subject: Git / GitHub Project – Part 2 – Task Manager
>
> Dear Professor,
>
> Please find attached my report for Part 2 of the Git/GitHub project.
>
> The work was done individually, as you allowed, so there is no partner pair and
> no reciprocal contribution in a second repository. Section 5 of the report sets
> out exactly what that means for the collaboration requirement in section 2 of
> the brief.
>
> Repository: https://github.com/yassine-tarki/task-manager
> Pull Request: https://github.com/yassine-tarki/task-manager/pull/1
>
> The repository is public, so no access request is needed. Version 2 adds Edit,
> Delete, Mark as completed and a "show the tasks to do" option, plus saving to a
> JSON file, and keeps the Part 1 options. Each feature is a separate commit. The
> option 7 improvement went through a branch, a Pull Request targeting `main`, a
> review comment and a merge, and the branch was kept so the history stays visible.
>
> Appendix A of the report is a transcript of a full session in the terminal, and
> Appendix B lists the branches, the Pull Request and the commits.
>
> Kind regards,
> [your name]

## 3. Before you send

- [ ] Replace **Student** and **Student ID** on page 1 of the report
- [ ] Replace `[your name]` at the end of the message above
- [ ] Insert the six screenshots in section 6 of the report (links below)
- [x] Repository is public — the teacher can open it without being added
- [x] Links in the report and in the message are correct

## 4. The six screenshots

Open each page, screenshot it, and paste it into section 6 of the report.

| # | What to capture | Page |
| --- | --- | --- |
| 1 | The two branches, `main` and `feature/show-pending-tasks` | https://github.com/yassine-tarki/task-manager/branches |
| 2 | Pull Request #1 with its title, description and "Merged" badge | https://github.com/yassine-tarki/task-manager/pull/1 |
| 3 | The review comment on the Pull Request | https://github.com/yassine-tarki/task-manager/pull/1#pullrequestreview-6193670330 |
| 4 | The commit list on `main`, showing one commit per feature | https://github.com/yassine-tarki/task-manager/commits/main |
| 5 | The graph: the branch leaving `main` and merging back | https://github.com/yassine-tarki/task-manager/network |
| 6 | `main.py` on `main`, with the Version 2 functions | https://github.com/yassine-tarki/task-manager/blob/main/main.py |

A seventh capture of the program running in VS Code is worth adding if you have
time, though Appendix A already shows a full session.

## 5. If the teacher asks about the commit hashes

Pull Request #1 records its merge commit as `3e84050`, but the merge commit on
`main` is `6e8246f`. The two differ because the commit messages were edited after
the merge (to remove the `Co-Authored-By` trailers), which changes every hash. The
content of the files is unchanged.
