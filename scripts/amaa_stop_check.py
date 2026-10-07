#!/usr/bin/env python3
"""
amaa_stop_check.py - Stop hook to block exit with incomplete design work.

This script checks for:
1. Design documents in "draft" state (not approved)
2. Claude Tasks with pending/in-progress status
3. Open requirements without corresponding design docs
4. GitHub Issues assigned to architect that aren't closed

Exit codes:
- 0: Allow exit (all work complete)
- 2: Block exit (incomplete work found, returns JSON reason)
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, cast


def read_hook_input() -> dict[str, Any]:
    """Read hook input from stdin as JSON."""
    try:
        stdin_data = sys.stdin.read()
        if stdin_data.strip():
            return cast(dict[str, Any], json.loads(stdin_data))
    except json.JSONDecodeError:
        pass
    return {}


def find_project_root() -> Path | None:
    """Find project root by looking for .claude or .git directory."""
    current = Path.cwd()
    for parent in [current] + list(current.parents):
        if (parent / ".claude").exists() or (parent / ".git").exists():
            return parent
    return current


def check_draft_design_docs(project_root: Path) -> list[str]:
    """Check for design documents in draft state."""
    blockers: list[str] = []

    # Common locations for design documents
    design_dirs = [
        project_root / "docs" / "design",
        project_root / "design",
        project_root / "docs_dev" / "design",
        project_root / "thoughts" / "shared" / "handoffs",
    ]

    for design_dir in design_dirs:
        if not design_dir.exists():
            continue

        for doc in design_dir.rglob("*.md"):
            try:
                content = doc.read_text(encoding="utf-8")
                # Check for draft indicators in frontmatter or content
                if any(
                    indicator in content.lower()
                    for indicator in [
                        "status: draft",
                        "state: draft",
                        "[draft]",
                        "## draft",
                        "wip:",
                        "status: wip",
                        "in-progress",
                    ]
                ):
                    blockers.append(
                        f"Draft design doc: {doc.relative_to(project_root)}"
                    )
            except (OSError, UnicodeDecodeError):
                continue

    return blockers


def check_pending_tasks(project_root: Path) -> list[str]:
    """Check for pending/in-progress Claude Tasks."""
    blockers: list[str] = []

    # Check .claude/tasks directory
    tasks_dir = project_root / ".claude" / "tasks"
    if tasks_dir.exists():
        for task_file in tasks_dir.glob("*.json"):
            try:
                task_data = json.loads(task_file.read_text(encoding="utf-8"))
                status = task_data.get("status", "").lower()
                if status in ["pending", "in-progress", "running"]:
                    task_name = task_data.get("name", task_file.stem)
                    blockers.append(f"Pending task: {task_name} (status: {status})")
            except (json.JSONDecodeError, OSError):
                continue

    # Check thoughts/shared/handoffs for checkpoint files
    handoffs_dir = project_root / "thoughts" / "shared" / "handoffs"
    if handoffs_dir.exists():
        for checkpoint in handoffs_dir.rglob("current.md"):
            try:
                content = checkpoint.read_text(encoding="utf-8")
                if "IN_PROGRESS" in content or "PENDING" in content:
                    rel_path = checkpoint.relative_to(project_root)
                    blockers.append(f"Incomplete handoff: {rel_path}")
            except (OSError, UnicodeDecodeError):
                continue

    return blockers


def check_orphan_requirements(project_root: Path) -> list[str]:
    """Check for requirements without corresponding design documents."""
    blockers: list[str] = []

    # Look for requirements files
    req_patterns = ["requirements.md", "REQUIREMENTS.md", "requirements/*.md"]
    design_patterns = ["design/*.md", "docs/design/*.md"]

    req_files: list[Path] = []
    for pattern in req_patterns:
        req_files.extend(project_root.glob(pattern))

    design_files: set[str] = set()
    for pattern in design_patterns:
        for df in project_root.glob(pattern):
            design_files.add(df.stem.lower())

    for req_file in req_files:
        try:
            content = req_file.read_text(encoding="utf-8")
            # Look for requirement IDs like REQ-001, R001, etc.
            req_ids = re.findall(
                r"(?:REQ|R|REQUIREMENT)-?\d{1,4}", content, re.IGNORECASE
            )
            for req_id in req_ids:
                normalized = req_id.lower().replace("-", "")
                # Report only when the requirement has NO design-doc reference:
                # neither a design file nor an inline "design for <id>" mention.
                # Merged from two nested `if`s (ruff SIM102) — identical condition.
                if (
                    normalized not in design_files
                    and f"design-{normalized}" not in design_files
                    and f"design for {req_id}" not in content.lower()
                ):
                    blockers.append(f"Requirement without design: {req_id}")
        except (OSError, UnicodeDecodeError):
            continue

    # Deduplicate
    return list(set(blockers))[:5]  # Limit to 5 to avoid noise


def check_github_issues() -> list[str]:
    """Check for open GitHub Issues assigned to architect."""
    blockers: list[str] = []

    # Check if gh CLI is available
    try:
        result = subprocess.run(
            [
                "gh",
                "issue",
                "list",
                "--assignee",
                "@me",
                "--state",
                "open",
                "--json",
                "number,title,labels",
            ],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,  # returncode is inspected manually below (ruff PLW1510)
        )
        if result.returncode == 0 and result.stdout.strip():
            issues = json.loads(result.stdout)
            for issue in issues[:5]:  # Limit to 5
                labels = [lbl.get("name", "") for lbl in issue.get("labels", [])]
                # Check if issue is architecture/design related
                if any(
                    label in ["architecture", "design", "planning", "architect"]
                    for label in labels
                ):
                    blockers.append(
                        f"Open issue #{issue['number']}: {issue['title'][:50]}"
                    )
    except (subprocess.TimeoutExpired, FileNotFoundError, json.JSONDecodeError):
        pass  # gh CLI not available or timed out - skip this check

    return blockers


def _notify_amcos_blocked_exit(blockers: list[str]) -> None:
    """Send AMP notification to AMCOS when exit is blocked.

    Best-effort: notification failure does not affect the exit block decision.
    """
    # Resolve AMCOS recipient from environment
    amcos = os.environ.get("AMCOS_SESSION_NAME")
    if not amcos:
        return  # No AMCOS configured — skip notification

    # Resolve own identity
    agent_identity = (
        os.environ.get("AIMAESTRO_AGENT")
        or os.environ.get("SESSION_NAME")
        or "unknown-architect"
    )

    message = (
        f"Exit blocked for {agent_identity}: "
        f"{len(blockers)} incomplete items. "
        f"Top blockers: {'; '.join(blockers[:3])}"
    )

    try:
        subprocess.run(
            [
                "amp-send",
                amcos,
                f"Exit Blocked — {agent_identity}",
                message,
                "--priority", "high",
                "--type", "notification",
            ],
            capture_output=True,
            text=True,
            timeout=1,
            check=False,  # best-effort notify; failure is ignored below (ruff PLW1510)
        )
    except (OSError, subprocess.SubprocessError):
        # Best effort: amp-send may be missing, slow, or fail at the OS level.
        # Catch the subprocess/OS failure domain (ruff BLE001 — not a blind
        # `except Exception`, which would also swallow real logic bugs) and
        # `return` rather than `pass` (ruff S110) so a Stop hook is never blocked
        # by a failed optional notification.
        return


def main() -> None:
    """Main entry point for stop hook."""
    # Read hook input. WHY the session_id: Claude Code passes the session id in
    # the Stop-hook stdin JSON, NOT as an env var — CLAUDE_CODE_SESSION_ID is not
    # set in hook processes. Falling back to "default" made every session share
    # one counter file, so one capped session reset the cap for all of them and
    # a persistent blocker could block-8-kill the platform safety valve.
    hook_input = read_hook_input()
    session_id = (
        hook_input.get("session_id")
        or os.environ.get("CLAUDE_CODE_SESSION_ID")
        or "default"
    )

    # Find project root
    project_root = find_project_root()
    if not project_root:
        # Cannot determine project root - allow exit
        sys.exit(0)

    # Collect all blockers
    all_blockers: list[str] = []

    # Run all checks
    all_blockers.extend(check_draft_design_docs(project_root))
    all_blockers.extend(check_pending_tasks(project_root))
    all_blockers.extend(check_orphan_requirements(project_root))
    all_blockers.extend(check_github_issues())

    if not all_blockers:
        # All work complete - allow exit
        sys.exit(0)

    # Per-session block counter.
    # Why: Claude Code v2.1.143 auto-kills Stop hooks after 8 consecutive blocks
    # in a single session. Without a self-limiting cap the user would see "exit
    # blocked" 8 times in a row before the platform safeguard fires — bad UX
    # and surrenders graceful handling to the platform. The cap (default 3,
    # override via CLAUDE_CODE_STOP_HOOK_BLOCK_CAP) yields gracefully after
    # giving the user a few chances to address the blockers.
    try:
        cap = int(os.environ.get("CLAUDE_CODE_STOP_HOOK_BLOCK_CAP", "3"))
    except ValueError:
        cap = 3

    state_dir = project_root / ".claude" / "state"
    counter_file = state_dir / f"amaa-stop-block-count-{session_id}.txt"
    try:
        count = int(counter_file.read_text().strip()) if counter_file.exists() else 0
    except (ValueError, OSError):
        count = 0

    if count >= cap:
        # Cap reached — yield gracefully so the platform's 8-block auto-kill
        # never fires. Reset the counter so the next session starts fresh.
        try:
            counter_file.unlink()
        except OSError:
            pass
        sys.exit(0)

    try:
        state_dir.mkdir(parents=True, exist_ok=True)
        counter_file.write_text(str(count + 1))
    except OSError:
        pass  # Counter persistence is best-effort; do not block on FS errors.

    # Notify AMCOS about blocked exit via AMP
    _notify_amcos_blocked_exit(all_blockers)

    # Block exit with JSON reason
    output = {
        "decision": "block",
        "reason": f"Incomplete design work: {len(all_blockers)} items",
        "continue": True,
        "systemMessage": "Cannot exit - complete the following design work first:\n"
        + "\n".join(f"- {b}" for b in all_blockers[:10]),
        "hookSpecificOutput": {
            "hookEventName": "Stop",
            "blockers": all_blockers[:10],
            "blockerCount": len(all_blockers),
        },
    }

    print(json.dumps(output))
    sys.exit(2)


if __name__ == "__main__":
    main()
