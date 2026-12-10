# Evaluator Guide

This guide maps each Git workflow assignment task to its repository evidence.

## Repository and setup

- Repository: https://github.com/ste-reo/git-workflow-and-basic-commands
- Default branch: `main`
- Global/local Git identity commands: see the README
- Repository ignores Python caches, virtual environments, editor files, environment
  files, and build/test artifacts in [.gitignore](../.gitignore)

## Branching and commits

- Feature example: https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1
- Test feature: https://github.com/ste-reo/git-workflow-and-basic-commands/pull/8
- Documentation feature: https://github.com/ste-reo/git-workflow-and-basic-commands/pull/9
- Final rubric documentation: https://github.com/ste-reo/git-workflow-and-basic-commands/pull/10
- The README explains creating, updating, reviewing, pushing, cleaning, and merging
  short-lived feature branches.

## Merge conflict

The conflict-resolution commit is
[`b73886c`](https://github.com/ste-reo/git-workflow-and-basic-commands/commit/b73886ca868cbaf393dfdfc6dd4ad47f6bab2ce7).
The README explains Git conflict markers, resolution, staging, testing, committing,
and pushing the resolved feature branch.

## Fork and Pull Request collaboration

- In-repository merged PR: https://github.com/ste-reo/git-workflow-and-basic-commands/pull/1
- Fork-based PR submitted for review:
  https://github.com/octocat/Spoon-Knife/pull/42502
- Fork source: `ste-reo/Spoon-Knife`
- Fork source branch: `docs/add-learner-note`
- Target: `octocat/Spoon-Knife`, branch `main`

The fork PR demonstrates cross-repository collaboration. It remains open and is
not represented as a merge.

## GitHub features

- Issue: https://github.com/ste-reo/git-workflow-and-basic-commands/issues/2
- Release: https://github.com/ste-reo/git-workflow-and-basic-commands/releases/tag/v1.0.0
- Branch protection screenshot:
  [branch-protection-main.png](screenshots/branch-protection-main.png)

## Testing

Run:

```bash
python3 -m unittest discover -s tests -v
```

GitHub Actions runs the test suite for pushes to `main` and pull requests targeting
`main`. The workflow is [.github/workflows/tests.yml](../.github/workflows/tests.yml).
