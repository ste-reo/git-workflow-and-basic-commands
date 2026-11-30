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

A branch is an independent line of development in a Git repository. Branching allows
you to work on a new feature, bug fix, or documentation update without directly
changing the stable `main` branch.

In this project, I created a feature branch called `feature/add-cli-greeting`. I used
this branch to add a farewell message feature to the greeting application.

The branching workflow was:

1. I stayed on the stable `main` branch.
2. I created a new feature branch with `git checkout -b feature/add-cli-greeting`.
3. I made changes to `src/app.py`.
4. I staged the changes with `git add`.
5. I committed the changes with a descriptive commit message.
6. I pushed the feature branch to GitHub with `git push -u origin feature/add-cli-greeting`.
7. I opened a Pull Request to propose merging the feature into `main`.

Feature branches keep unfinished or experimental work separate from `main`. This means
`main` can remain stable while new functionality is being developed. After the feature
is reviewed and merged, the feature branch can be deleted.

## Remote Sync and GitHub Push

A remote repository is a version of the project stored on GitHub. In this project, the
remote repository is called `origin`.

`git push` sends local commits from the local repository to GitHub. Before pushing, the
changes must first be committed locally. A push does not upload unsaved or unstaged
changes; it uploads commits that already exist in the local Git history.

`git pull` downloads new commits from GitHub and updates the local branch. This keeps
the local repository synchronized with the remote repository. I used `git pull origin main`
after merging Pull Requests on GitHub so that my local `main` branch contained the latest
changes.

`git fetch` downloads changes from the remote repository but does not automatically merge
them into the local branch. `git status` shows whether the local branch is ahead of,
behind, or in sync with its remote counterpart.

In this project, I pushed feature branches and documentation updates to GitHub. After
merging Pull Requests, I pulled the updated `main` branch locally to ensure that my local
copy matched the remote repository.

## Pull Request and Collaboration Workflow

A Pull Request (PR) is a request to merge changes from one branch into another branch.
It is commonly used to propose changes from a feature branch into the `main` branch.

A Pull Request allows collaborators to review the changes before they are merged. Reviewers
can inspect the changed files, leave comments, suggest improvements, request changes, and
approve the work. This makes collaboration safer because changes are discussed before they
become part of the main project.

In this project, I used the following Pull Request workflow:

1. Created a feature branch.
2. Made and committed changes on the feature branch.
3. Pushed the feature branch to GitHub.
4. Opened a Pull Request from `feature/add-cli-greeting` into `main`.
5. Reviewed the changed files in the Pull Request.
6. Merged the Pull Request into `main`.
7. Pulled the updated `main` branch locally.

I also practiced the fork-based collaboration workflow. I forked `octocat/Spoon-Knife`,
created a branch in my fork, pushed a change to my fork, and opened a Pull Request to the
original repository: https://github.com/octocat/Spoon-Knife/pull/42502

This demonstrates how an external contributor can work on their own copy of a project and
propose changes back to the original repository through a Pull Request.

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

- Pull Request #1 merged the farewell feature into `main`.
- Pull Request #3 added submission evidence and the branch protection screenshot.
- Pull Request #4 expanded the README documentation.
- Issue #2 tracks a planned task to add unit tests.
- Release `v1.0.0` marks the first stable version.
- Branch protection requires a Pull Request before changes can be merged into `main`.
