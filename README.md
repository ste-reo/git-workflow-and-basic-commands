# Git Workflow and Basic Commands

This repository demonstrates a practical Git and GitHub workflow, including
repository setup, staging, commits, branching, merging, conflict resolution,
forking, Pull Requests, releases, and repository hygiene.

## Project purpose

This project shows how a developer can:

- Initialize and configure a Git repository
- Track and commit changes
- Use feature branches for isolated work
- Merge changes into the main branch
- Resolve merge conflicts
- Use `.gitignore` to exclude unnecessary files
- Tag a release
- Collaborate through GitHub Issues and Pull Requests

## Contents

- `src/app.py`: A simple demonstration application
- `docs/workflow.md`: Documentation of the Git workflow used
- `.gitignore`: Files and folders excluded from version control

## Branching strategy

This project uses a feature-branch workflow:

1. `main` holds stable, reviewed code.
2. New work is done on a feature branch such as `feature/add-cli-greeting`.
3. Changes are committed in small, atomic commits with descriptive messages.
4. The feature branch is pushed to GitHub and proposed through a Pull Request.
5. After review, the Pull Request is merged into `main`.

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
- Issues: tracks a planned task to add unit tests.
- Releases: `v1.0.0` marks the first stable version.
- Branch protection: `main` requires a Pull Request before merging.
