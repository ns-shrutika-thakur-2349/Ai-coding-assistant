import subprocess

from servers.git.models import GitResponse


def _run_git_command(args: list[str]) -> GitResponse:
    try:
        result = subprocess.run(
            ["git"] + args,
            capture_output=True,
            text=True,
        )

        return GitResponse(
            success=result.returncode == 0,
            output=result.stdout if result.stdout else result.stderr,
        )

    except Exception as e:
        return GitResponse(
            success=False,
            output=str(e),
        )


def git_status():
    """Show the current git status."""
    return _run_git_command(["status"])


def git_log(limit: int = 10):
    """Show recent commits."""
    return _run_git_command(
        ["log", "--oneline", f"-{limit}"]
    )


def git_branch():
    """List all branches."""
    return _run_git_command(["branch"])


def git_diff():
    """Show current changes."""
    return _run_git_command(["diff"])