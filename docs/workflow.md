# Git Workflow

This project uses a feature-branch workflow.

## Main branch

The `main` branch contains stable project code.

## Feature branches

New work is developed on branches such as:

```text
feature/add-cli-greeting
```

Feature branches allow changes to be developed and reviewed without directly
modifying `main`.

## Commit strategy

Changes are committed in small, atomic units. Each commit represents one
logical change, such as adding documentation, creating a feature, or resolving
a merge conflict.

## Merge process

After a feature branch is complete, it is pushed to GitHub and proposed through
a Pull Request. After review, the Pull Request is merged into `main`.

## Automated tests

Run the Python unit and command-line tests locally with:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs this command for pushes to `main` and pull requests that
target `main`. A failing test makes the workflow fail. Repository administrators
can require the `Python tests / test` status check in branch protection settings
to block merging until the workflow passes.
