# A simple greeting application used to demonstrate the Git workflow.

import sys


def greet(name: str) -> str:
    """Return a greeting message for the provided name."""
    return f"Welcome, {name}!"


def farewell(name: str) -> str:
    """Return a farewell message for the provided name."""
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    # Use the first command-line argument as the name, if provided.
    name = sys.argv[1] if len(sys.argv) > 1 else "Git Workflow Learner"
    print(greet(name))
    print(farewell(name))
