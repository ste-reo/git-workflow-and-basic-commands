# Git Workflow and Basic Commands

This project demonstrates a practical Git and GitHub workflow, including repository
setup, initial commits, branching, feature development, remote synchronization,
GitHub pushes, Pull Requests, collaboration, merge conflicts, Issues, Releases,
and branch protection.

## Repository Setup and Initial Commit

I created a local Git repository and initialized it with `git init`. I then created
the project files, staged them with `git add`, and recorded the first snapshot with
`git commit`.

The initial commit included the project README, a Python application entry point,
and a `.gitignore` file. The `.gitignore` prevents unnecessary files such as Python
cache folders, secret files, and editor settings from being tracked in the repository.

I connected the local repository to GitHub using a remote named `origin`. This made
it possible to push local commits to the GitHub repository and share the project
history online.

## Branching and Feature Work

A branch is a lightweight, movable name for a commit; it is not a separate copy of the
entire project. `HEAD` identifies the branch (or commit) currently checked out. Creating
a feature branch gives new commits a separate history path, so work can be developed
without moving the stable `main` branch.

This project uses short-lived feature branches for one focused feature, fix, or
documentation change. The `main` branch is the shared stable branch, and changes reach it
through Pull Requests rather than direct feature work. The `feature/add-cli-greeting`
branch was used to add the `farewell()` function and print a farewell after the greeting.

The feature-branch workflow is:

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/add-cli-greeting
# edit and test the feature
git status
git add src/app.py
git commit -m "Add farewell message feature"
git push -u origin feature/add-cli-greeting
```

`git switch -c` creates the branch and checks it out. The index is the staging area:
`git add` selects the exact changes for the next snapshot, and `git commit` records those
staged changes in local history. Reviewing `git status` before staging and committing
helps keep commits focused. `-u` sets the remote tracking branch on the first push, so
later `git push` and `git pull` know which remote branch to use. After the Pull Request
is merged, switch back to `main`, pull its updated history, and delete the feature branch
when it is no longer needed.

## Testing and Continuous Integration

The application has dependency-free unit tests for `greet()` and `farewell()`,
including normal and empty-string inputs. Command-line tests verify both the
default name and a supplied name.

Run the test suite locally with Python 3:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the same command on pushes to `main` and on pull requests
targeting `main`. The workflow fails when any test fails. To enforce the check
before merging, configure the `Python tests / test` status check as required in
the repository's branch protection or ruleset settings.

## Remote Sync and GitHub Push

The working tree contains checked-out files, the index contains changes selected for the
next commit, and the local repository stores committed history. A remote is a named
GitHub repository URL; `origin` is this project's remote. A remote-tracking branch such
as `origin/main` is Git's local record of the branch last observed on that remote. It is
updated by fetching, not by editing it directly.

`git push` sends committed local history to the remote. It does not send uncommitted
working-tree edits or staged-but-uncommitted changes. Push a feature branch to make its
commits available for a Pull Request:

```bash
git push -u origin feature/add-cli-greeting
```

`git fetch origin` downloads remote branch and commit information but leaves the current
branch and working files unchanged. This lets you inspect incoming work before integrating
it. `git pull` fetches and then integrates the selected remote branch into the current
branch (by merge or rebase, depending on configuration). For the simple update after a
PR merge, `git pull --ff-only origin main` updates local `main` only when it can move
forward without creating a merge commit; if local and remote histories have diverged, it
stops so the difference can be inspected and handled deliberately.

Useful checks before and after syncing are:

```bash
git remote -v
git fetch origin
git status -sb
git log --oneline --graph --decorate --all
```

`git status -sb` indicates whether the current branch is ahead of, behind, or has
diverged from its tracking branch. In this project, feature and documentation commits
were pushed to GitHub; after each Pull Request merge, local `main` was synchronized with
the updated remote branch.

## Pull Request and Collaboration Workflow

A Pull Request (PR) proposes integrating commits from a source branch into a target
branch. On GitHub, the **base** is the destination and the **compare/head** is the branch
containing the proposed changes. A PR does not itself change `main`; it provides a place
to discuss the diff, review individual files, request or make changes, and run any
configured checks before a maintainer merges it. Keeping this review step between feature
work and `main` makes the change and its history visible to collaborators.

For this project, the collaboration workflow was:

1. Create a focused feature branch from an up-to-date `main`.
2. Make and test the change; stage only its relevant files and commit it with a
   descriptive message.
3. Push the branch to GitHub so collaborators can access the commits.
4. Open a PR with `main` as the base and the feature branch as the compare branch.
5. Inspect the PR diff and discussion, address requested changes with additional commits,
   and confirm applicable checks before merging.
6. Merge the reviewed PR, then synchronize local `main` and remove the finished branch.

The merged [PR #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1)
shows this process: `feature/add-cli-greeting` proposed the farewell-message change into
`main`. GitHub PRs preserve the review and merge record, while the commit history records
the resulting project snapshots.

For work in a repository where contributors do not have push access, use the
fork-and-pull-request model. A fork is a GitHub-hosted copy under the contributor's
account. The contributor clones their fork, adds the original repository as `upstream`,
and pushes a branch to their fork (`origin`):

```bash
git clone https://github.com/<your-account>/<repository>.git
cd <repository>
git remote add upstream https://github.com/<original-owner>/<repository>.git
git fetch upstream
git switch -c feature/my-change upstream/main
# make, stage, and commit the change
git push -u origin feature/my-change
```

Then open a PR with the original repository's `main` as the base and
`<your-account>:feature/my-change` as the compare branch. The [PR #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1)
above is an in-repository feature-branch example. The fork-based contribution is a
separate cross-repository PR, so its branch is hosted outside this submitted repository:

- PR: [octocat/Spoon-Knife#42502](https://github.com/octocat/Spoon-Knife/pull/42502)
- Source (my fork): `ste-reo/Spoon-Knife`, branch `docs/add-learner-note`
- Target (original repository): `octocat/Spoon-Knife`, branch `main`
- Status: open as of 2026-11-30; this demonstrates opening a PR for review, not a merge.

The merged PR #1 above separately demonstrates merging a feature branch into this
project's `main`.

## Merge Conflict Handling

I created a merge conflict on purpose. Both `main` and `feature/add-cli-greeting` changed
the same `return` line in `src/app.py`. The feature branch used `Hello`, while `main` used
`Welcome`.

When I ran `git merge feature/add-cli-greeting`, Git reported a conflict in `src/app.py`.
I opened the file and found Git conflict markers:

- `<<<<<<< HEAD`
- `=======`
- `>>>>>>> feature/add-cli-greeting`

I kept the `Welcome` version, removed all conflict markers, staged the resolved file with
`git add src/app.py`, and committed the resolution. I then pushed the merge to GitHub.

## GitHub Features Used

- [Pull Request #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1)
  merged the farewell feature into `main`.
- [Pull Request #3](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/3)
  added submission evidence and the branch protection screenshot.
- [Pull Request #4](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/4)
  expanded the README documentation.
- [Issue #2](https://github.com/ste-reo/git-workflow-and-basic-commands/issues/2)
  tracks the addition of unit tests for the greeting functions.
- [Release `v1.0.0`](https://github.com/ste-reo/git-workflow-and-basic-commands/releases/tag/v1.0.0)
  marks the first stable version.
- [Branch protection screenshot](docs/screenshots/branch-protection-main.png) documents
  the rule requiring a Pull Request before changes can be merged into `main`.
