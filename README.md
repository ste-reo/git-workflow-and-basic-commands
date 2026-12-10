# Git Workflow and Basic Commands

This project demonstrates a practical Git and GitHub workflow, including repository
setup, initial commits, branching, feature development, remote synchronization,
GitHub pushes, Pull Requests, collaboration, merge conflicts, Issues, Releases,
and branch protection.

## Evaluator Quick Index

Start with these direct links; the sections below explain the implementation.

| Requirement | Evidence |
|---|---|
| Public repository | [GitHub repository](https://github.com/ste-reo/git-workflow-and-basic-commands) |
| Repository setup and identity | [Repository setup and identity](#repository-setup-and-initial-commit) |
| Staging and atomic commits | [Commit workflow](#review-stage-and-commit-focused-changes) |
| Branch isolation | [Feature branch example: PR #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1) |
| Merge conflict resolution | [Resolution commit `b73886c`](https://github.com/ste-reo/git-workflow-and-basic-commands/commit/b73886ca868cbaf393dfdfc6dd4ad47f6bab2ce7) |
| Pull Request collaboration | [Merged PR #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1), [PR #8](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/8), [PR #9](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/9), [PR #10](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/10) |
| Fork-and-PR workflow | [Fork-based PR](https://github.com/octocat/Spoon-Knife/pull/42502) and [fork workflow instructions](#for-repositories-where-a-contributor-cannot-push-branches-to-the-original-repository) |
| Issue tracking | [Issue #2](https://github.com/ste-reo/git-workflow-and-basic-commands/issues/2) |
| Release and tag | [Release `v1.0.0`](https://github.com/ste-reo/git-workflow-and-basic-commands/releases/tag/v1.0.0) |
| Branch protection | [Branch protection screenshot](docs/screenshots/branch-protection-main.png) |
| Automated tests and CI | [Test workflow](.github/workflows/tests.yml), [unit and CLI tests](tests/test_app.py) |
| Submission evidence summary | [Submission evidence](docs/submission-evidence.md) |
| Evaluator guide | [One-page evaluator guide](docs/evaluator-guide.md) |

## Repository Setup and Initial Commit

### Repository setup concepts

- `git init` creates local repository metadata in `.git/`.
- `git clone` copies an existing GitHub repository and configures `origin`.
- `git remote -v` confirms the remote repository URLs.
- `git status` compares the working tree, index, and current branch.
- `git log` displays committed snapshots and merge history.
- `git add` moves selected changes into the index.
- `git commit` creates an immutable snapshot with the configured Git identity.
- `git push` sends commits and branch references to a remote.
- `git pull` fetches and integrates remote changes, or it stops with `--ff-only`
  when local and remote histories cannot be safely fast-forwarded.

I created a local Git repository and initialized it with `git init`. I then created
the project files, staged them with `git add`, and recorded the first snapshot with
`git commit`.

### Configure Git identity

Configure an identity once per machine for commits attributed to the correct user:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global --get user.name
git config --global --get user.email
```

Use the name and email associated with the GitHub account. `git config --local`
can override these values for one repository when a separate identity is required.
The identity affects commit attribution; it does not authenticate GitHub pushes.
GitHub authentication can be verified separately with `gh auth status`.

The initial commit included the project README, a Python application entry point,
and a `.gitignore` file. The `.gitignore` prevents unnecessary files such as Python
cache folders, secret files, and editor settings from being tracked in the repository.

I connected the local repository to GitHub using a remote named `origin`. This made
it possible to push local commits to the GitHub repository and share the project
history online.

## Branching and Feature Work

A branch is a movable name for a commit, not a separate copy of the project. `HEAD`
identifies the currently checked-out branch or commit. A feature branch gives one focused
change its own commits while `main` remains the shared integration branch. This repository
uses short-lived branches named by purpose, such as `feature/add-cli-greeting` or
`docs/fork-pr-evidence`.

### Branching concepts

- `main` is the stable integration branch.
- A feature branch isolates implementation work from `main`.
- `git switch -c` creates and checks out a branch.
- A commit belongs to the branch currently checked out.
- `git branch -a` lists local and remote-tracking branches.
- `git merge-base` identifies the common base of two histories.
- A short-lived branch should be deleted after its Pull Request is merged.
- Branch protection prevents bypassing review and integration rules on `main`.

### Start isolated work

Start from an up-to-date `main` so the branch includes the latest merged changes:

```bash
git switch main
git fetch origin
git pull --ff-only origin main
git switch -c feature/add-cli-greeting
```

`git fetch` updates remote-tracking references without changing the working files.
`git pull --ff-only` advances local `main` only when it can do so without creating a merge
commit; it stops rather than guessing if histories have diverged. `git switch -c` creates
the feature branch at the current commit and checks it out. Changes and commits made on
this branch do not move `main`.

### Review, stage, and commit focused changes

After editing the relevant file, inspect the complete and staged diffs before committing:

```bash
git status --short
git diff
git add src/app.py
git diff --cached
git diff --cached --check
git commit -m "Add farewell message feature"
git show --stat --oneline HEAD
```

`git status` shows untracked, modified, and staged paths. `git add` selects paths for the
next commit; it does not commit them. `git diff --cached` lets you verify exactly what the
commit will contain, and `git diff --cached --check` detects whitespace errors. A commit
records only staged changes. Keeping each commit focused makes review and later history
inspection easier. If a change spans multiple unrelated concerns, stage and commit them
separately.

Push the branch and set its upstream on the first push:

```bash
git push -u origin feature/add-cli-greeting
```

`-u` records the remote tracking branch, allowing later pushes to use `git push` without
repeating the remote and branch names. Additional fixes for the same PR are committed on
this branch and pushed; GitHub updates the existing PR automatically.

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
before merging, enable a branch protection rule for `main` that requires the
`Python tests / test` status check. Requiring a check prevents a merge when the
workflow fails or is still running.

## Remote Sync and GitHub Push

The working tree contains checked-out files, the index contains changes selected for the
next commit, and the local repository stores committed history. A remote is a named
GitHub repository URL; `origin` is this project's remote. A remote-tracking branch such
as `origin/main` is Git's local record of the branch last observed on that remote. It is
updated by fetching, not by editing it directly.

### Remote synchronization concepts

- `git fetch` downloads objects and updates remote-tracking references.
- `git pull --ff-only` fast-forwards local `main` without creating an unintended merge commit.
- `git push` sends committed branch history to the remote.
- `git push -u` also sets the upstream tracking relationship.
- `git status -sb` compares local and remote-tracking branch positions.
- `git log --oneline --graph --decorate --all` visualizes branches and merges.
- Fetching does not replace working-tree changes or stage files.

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

A Pull Request (PR) asks collaborators to review and integrate commits from a source branch
into a target branch. In the GitHub PR form, **base** is the destination branch and
**compare** (or **head**) is the source branch. For this project, a normal feature PR uses
`main` as the base and a branch such as `feature/add-cli-greeting` as the compare branch.
Selecting these correctly matters: reversing them proposes changes in the wrong direction.

### Open and review a PR

After pushing the feature branch, create the PR in GitHub:

1. Select the repository and choose **Compare & pull request** for the pushed branch.
2. Set **base** to `main` and **compare** to the feature branch.
3. Give the PR a specific title and describe the problem, implementation, and validation.
   Link related Issues with text such as `Closes #2` when the PR completes that issue.
4. Review the **Files changed** tab to confirm the proposed diff contains only the intended
   files. The PR displays the commits and changes that would be integrated into `main`.
5. A reviewer checks correctness, scope, readability, and test results. They may comment,
   approve, or request changes. A request for changes is addressed by editing the same
   feature branch, adding a new focused commit, and pushing it; the PR then updates.
6. Merge only after review and any configured status checks pass. The merge method
   (merge commit, squash, or rebase) determines how the source commits are represented in
   the destination history.

A PR is a review and integration mechanism; opening it does not itself change `main`.
Branch protection can enforce PR review and required CI checks, but the applicable rules
depend on the repository settings.

### Complete and synchronize the workflow

After GitHub confirms the merge, update the local branch and remove the finished feature
branch:

```bash
git switch main
git pull --ff-only origin main
git branch -d feature/add-cli-greeting
git fetch --prune origin
git status -sb
```

`git branch -d` deletes the local branch only when Git recognizes it as merged.
`git fetch --prune` removes stale remote-tracking references after a remote feature branch
has been deleted. `git status -sb` confirms the local branch is synchronized.

The merged [PR #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1)
is a concrete example: `feature/add-cli-greeting` added `farewell()` and printed a
farewell after the greeting, and the PR targeted `main`. The later
[PR #8](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/8) added unit and
CLI tests through the same feature-branch and review process. These PR pages show the
source branch, base branch, discussion, checks, and merge result.

For repositories where a contributor cannot push branches to the original repository,
use the fork-and-pull-request model. A fork is a GitHub-hosted copy under the contributor's
account. In this model, `origin` is the contributor's fork and `upstream` is the original
repository. Create the fork through GitHub, then clone it and configure both remotes:

```bash
git clone https://github.com/<your-account>/<repository>.git
cd <repository>
git remote add upstream https://github.com/<original-owner>/<repository>.git
git remote -v
git fetch upstream
git switch -c feature/my-change upstream/main
# edit and test the change
git status
git add <changed-files>
git diff --cached
git commit -m "Describe the change"
git push -u origin feature/my-change
```

The `git remote -v` check confirms the `origin` and `upstream` URLs. The branch is created
from `upstream/main` so it starts from the original repository's current main branch; the
feature branch is pushed to the contributor's `origin`. Open the PR with the original
repository's `main` as the base and `<your-account>:feature/my-change` as the compare
branch. This is a cross-repository PR, different from the in-repository PR #1 example.
The project has the following external fork contribution evidence:

- PR: [octocat/Spoon-Knife#42502](https://github.com/octocat/Spoon-Knife/pull/42502)
- Source (my fork): `ste-reo/Spoon-Knife`, branch `docs/add-learner-note`
- Target (original repository): `octocat/Spoon-Knife`, branch `main`
- Status: open as of 2026-11-30; it demonstrates submitting a cross-repository PR for
  review, not a merge.

When the upstream repository changes, fetch it and update the local base before starting
another feature branch. Do not push commits directly to the original repository when
working under the fork model.

## Merge Conflict Handling

A merge conflict occurs when Git cannot automatically combine changes, commonly because
two branches changed overlapping lines. This project deliberately created a conflict by
changing the same return statement in `src/app.py`: one branch used `Hello`, while `main`
used `Welcome`. Git recorded the resolution in commit
[`b73886c`](https://github.com/ste-reo/git-workflow-and-basic-commands/commit/b73886ca868cbaf393dfdfc6dd4ad47f6bab2ce7).

For a PR workflow, resolve new conflicts on the feature branch so `main` remains protected:

```bash
git fetch origin
git switch feature/my-change
git merge origin/main
git status
```

When Git reports a conflict, `git status` lists the unmerged paths. Open each path and
inspect the conflict block: Git places the current version after the
`&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD` marker, separates the alternatives with `=======`, and places
the incoming version after the `&gt;&gt;&gt;&gt;&gt;&gt;&gt; origin/main` marker.

`HEAD` is the current feature branch in this example; `origin/main` is the incoming
version. These markers are instructions for resolving the content, not part of the final
file. Choose the correct behavior, combine the versions if appropriate, and remove all
markers. Then validate and complete the merge:

```bash
git diff --check
python -m unittest discover -s tests -v
git add src/app.py
git diff --cached
git merge --continue
git push
```

The pushed resolution updates the existing PR. Recheck the PR diff and CI results before
merging. If the resolution is wrong, do not hide it with another merge; inspect the file
and correct it on the feature branch. Avoid `git reset --hard` when it could discard
uncommitted work.

## GitHub Features Used

- [Pull Request #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1)
  merged the farewell feature into `main`.
- [Pull Request #3](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/3)
  added submission evidence and the branch protection screenshot.
- [Pull Request #4](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/4)
  expanded the README documentation.
- [Issue #2](https://github.com/ste-reo/git-workflow-and-basic-commands/issues/2)
  tracked unit tests for the greeting functions and was closed by merged PR #8.
- [Release `v1.0.0`](https://github.com/ste-reo/git-workflow-and-basic-commands/releases/tag/v1.0.0)
  marks the first stable version.
- [Branch protection screenshot](docs/screenshots/branch-protection-main.png) documents
  the historical `main` branch rule requiring a Pull Request before changes are
  merged. Repository administrators should also require the `Python tests / test`
  status check and at least one approving review for stronger protection.
