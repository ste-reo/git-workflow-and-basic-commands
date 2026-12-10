# Git Workflow Reference

This project uses short-lived feature branches and Pull Requests to integrate
work into `main`.

## Feature branch lifecycle

Start from an up-to-date `main`, create one branch per focused change, inspect
the diff, and commit only the intended files:

```bash
git switch main
git fetch origin
git pull --ff-only origin main
git switch -c feature/my-change
git status --short
git diff
git add <changed-files>
git diff --cached
git diff --cached --check
git commit -m "Describe the change"
git push -u origin feature/my-change
```

`git fetch` updates remote-tracking references without integrating them.
`git pull --ff-only` updates local `main` only when the remote history can be
fast-forwarded. `git switch -c` creates and checks out the feature branch.
`git add` selects changes in the index, and `git diff --cached` reviews that
selection before the commit. The first push uses `-u` to configure the upstream
tracking branch.

## Pull Request lifecycle

Open a PR after pushing the branch. Set the base to `main` (the target) and the
compare/head branch to `feature/my-change` (the source). Include a summary,
test commands and results, and links to related Issues. Review the complete
**Files changed** diff before requesting review.

Reviewers can comment, approve, or request changes. Address requested changes
on the same feature branch and push another commit; GitHub updates the existing
PR. Confirm any applicable checks before merging. A PR does not change `main`
until a maintainer merges it.

After merge:

```bash
git switch main
git pull --ff-only origin main
git branch -d feature/my-change
git fetch --prune origin
git status -sb
```

The project examples include [PR #1](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1),
which merged the farewell feature, and [PR #8](https://github.com/ste-reo/git-workflow-and-basic-commands/pull/8),
which added automated tests and CI.

## Fork and upstream workflow

When contributors cannot push to the original repository, fork it on GitHub,
clone the fork as `origin`, and add the source repository as `upstream`:

```bash
git clone https://github.com/<your-account>/<repository>.git
cd <repository>
git remote add upstream https://github.com/<original-owner>/<repository>.git
git fetch upstream
git switch -c feature/my-change upstream/main
# edit, test, stage, and commit the change
git push -u origin feature/my-change
```

Open the PR with the original repository's `main` as the base and
`<your-account>:feature/my-change` as the compare branch. `origin` is the
contributor's fork; `upstream` is the original repository. The external
[Spoon-Knife PR](https://github.com/octocat/Spoon-Knife/pull/42502) demonstrates
this cross-repository model.

## Conflict resolution

To incorporate new `main` changes into an in-progress PR, merge `origin/main`
into the feature branch:

```bash
git fetch origin
git switch feature/my-change
git merge origin/main
git status
```

Edit each conflicted file, choose or combine the intended changes, and remove
all `<<<<<<<`, `=======`, and `>>>>>>>` markers. Then run tests, stage the
resolved paths, and complete the merge:

```bash
git diff --check
python -m unittest discover -s tests -v
git add <resolved-files>
git diff --cached
git merge --continue
git push
```

The updated branch refreshes the existing PR; review its diff and CI status
again before merging. The historical conflict exercise is recorded in commit
[`b73886c`](https://github.com/ste-reo/git-workflow-and-basic-commands/commit/b73886ca868cbaf393dfdfc6dd4ad47f6bab2ce7).

## Automated tests

Run the Python unit and CLI tests locally with:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs this command for pushes to `main` and PRs targeting `main`.
A failed test makes the workflow fail. Repository administrators can require
the `Python tests / test` status check in branch protection settings.

## Git identity and authentication

Set the author identity once per development machine:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global --get user.name
git config --global --get user.email
```

Use repository-local configuration only when a project requires a different
identity. Verify GitHub authentication separately with `gh auth status`.
