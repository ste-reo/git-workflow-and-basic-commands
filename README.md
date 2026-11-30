# Git Workflow and Basic Commands

This project demonstrates a practical Git and GitHub workflow, including branching,
commits, remote synchronization, merge conflicts, Pull Requests, Issues, Releases,
and branch protection.

## Project purpose

The project contains a simple Python greeting application. It accepts a name as a
command-line argument and prints a greeting and farewell message.

## Project contents

- `README.md`: project documentation
- `.gitignore`: ignores Python cache files, secrets, and editor artifacts
- `docs/workflow.md`: Git workflow notes
- `src/app.py`: greeting application entry point
- `docs/screenshots/branch-protection-main.png`: branch protection evidence
- `docs/submission-evidence.md`: links to the repository's GitHub artifacts

## Getting started

Run the application with:

```bash
python3 src/app.py Victor
```

Expected output:

```text
Welcome, Victor!
Goodbye, Victor!
```

## Branching and feature work

A branch is an independent line of development. It lets you work on a new feature
without changing the stable `main` branch until the work is ready.

In this project:

1. `main` is the stable branch.
2. I created `feature/add-cli-greeting` for the farewell feature.
3. I made small commits on the feature branch.
4. I pushed the branch to GitHub.
5. I opened a Pull Request to propose merging the feature into `main`.

A feature branch keeps experimental or incomplete work separate from `main`.
If something goes wrong, `main` still contains the last known stable version.
After the feature is reviewed and merged, the feature branch can be deleted.

## Remote sync and GitHub push

A remote repository is a copy of the project hosted on GitHub. In this project,
the remote is named `origin`.

- `git remote add origin <repository-url>` connects a local repository to GitHub.
- `git push` sends local commits to the remote repository.
- `git pull` downloads new commits from the remote repository and updates the local branch.
- `git fetch` downloads remote changes but does not automatically merge them.
- `git status` shows whether the local branch is ahead of, behind, or in sync with the remote.

Before pushing, I committed my changes locally. After pushing, the same history was
available on GitHub. Before continuing work, I used `git pull origin main` to make
sure my local `main` branch matched the remote `main` branch.

## Pull request and collaboration workflow

A Pull Request (PR) is a request to merge changes from one branch into another.
It lets teammates review the changes, leave comments, request changes, and approve
or merge the work.

In this project, I used this workflow:

1. Created a feature branch.
2. Made and committed changes.
3. Pushed the branch to GitHub.
4. Opened a Pull Request from `feature/add-cli-greeting` into `main`.
5. Reviewed the changed files in the PR.
6. Merged the PR into `main`.
7. Pulled the updated `main` branch locally.

I also practiced the fork-based collaboration workflow. I forked
`octocat/Spoon-Knife`, created a branch in my fork, pushed a change, and opened a
Pull Request to the original repository:
https://github.com/octocat/Spoon-Knife/pull/42502

This shows how contributors work on their own copy of a project and propose changes
back to the original repository.

## Merge conflict handling

I created a conflict on purpose. Both `main` and `feature/add-cli-greeting` changed the
same `return` line in `src/app.py` (`Hello` on the feature branch, `Welcome` on `main`).

When `git merge feature/add-cli-greeting` reported the conflict, I:

1. Ran `git status` to find the conflicted file.
2. Opened `src/app.py` and found the `<<<<<<<`, `=======` and `>>>>>>>` markers.
3. Kept the `Welcome` version and removed all conflict markers.
4. Staged the file with `git add src/app.py`.
5. Committed the result as "Resolve merge conflict between main and feature branch".
6. Pushed the merge to GitHub.

## GitHub features used

- Pull Request #1: merged the farewell feature into `main`.
- Pull Request #3: added submission evidence and the branch protection screenshot.
- Issues: tracks a planned task to add unit tests.
- Releases: `v1.0.0` marks the first stable version.
- Branch protection: `main` requires a Pull Request before merging.