#!/usr/bin/env python3
"""
amaa_send_message.py - AI Maestro message sending wrapper.

Sends messages to other agents via the AMP CLI (amp-send).

Usage:
    python amaa_send_message.py --to <agent> --subject <s> --message <m>
    python amaa_send_message.py --to <agent> -s <subject> -m <msg> --priority high
    python amaa_send_message.py --to <agent> -s <subject> --type request -m <msg>

Environment:
    AIMAESTRO_AGENT - Governance-aware agent identity (preferred, set by AI Maestro)
    SESSION_NAME - Legacy/manual sender agent name override (auto-detected from tmux if not set)
"""

import argparse
import json
import os
import subprocess
import sys


def get_session_name() -> str:
    """Get current agent identity from environment or tmux."""
    # 1. AIMAESTRO_AGENT — governance-aware identity set by AI Maestro
    agent_name = os.environ.get("AIMAESTRO_AGENT")
    if agent_name:
        return agent_name
    # 2. SESSION_NAME — legacy/manual override
    session_name = os.environ.get("SESSION_NAME")
    if session_name:
        return session_name
    # 3. tmux session name
    try:
        result = subprocess.run(
            ["tmux", "display-message", "-p", "#S"],
            capture_output=True, text=True, timeout=5, check=False,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    # No identity found — fail visibly
    print("WARNING: No agent identity. Set AIMAESTRO_AGENT or SESSION_NAME.", file=sys.stderr)
    return "unknown-agent"


def send_message(
    to: str,
    subject: str,
    message: str,
    priority: str = "normal",
    msg_type: str = "notification",
) -> dict[str, str]:
    """Send message via AMP CLI (amp-send).

    Args:
        to: Recipient agent name (full session name like 'libs-svg-svgbbox')
        subject: Message subject
        message: Message content
        priority: Message priority (normal, high, urgent)
        msg_type: Message type (notification, request, response, status)

    Returns:
        Dict with 'status' key on success, or 'error' key on failure.
    """
    try:
        result = subprocess.run(
            [
                "amp-send",
                to,
                subject,
                message,
                "--priority",
                priority,
                "--type",
                msg_type,
            ],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        if result.returncode == 0:
            return {"status": "sent"}
        return {
            "error": result.stderr.strip()
            or f"amp-send exited with code {result.returncode}"
        }
    except FileNotFoundError:
        return {"error": "amp-send not found on PATH"}
    except subprocess.TimeoutExpired:
        return {"error": "amp-send timed out after 30 seconds"}
    # exception converted to checked bool/tuple and propagated as exit code by the caller
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}


def main() -> None:
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Send message via AMP CLI")
    parser.add_argument(
        "--to",
        required=True,
        help="Recipient agent name (full session name)",
    )
    parser.add_argument(
        "--subject",
        required=True,
        help="Message subject",
    )
    parser.add_argument(
        "--message",
        required=True,
        help="Message content",
    )
    parser.add_argument(
        "--priority",
        choices=["normal", "high", "urgent"],
        default="normal",
        help="Message priority (default: normal)",
    )
    parser.add_argument(
        "--type",
        dest="msg_type",
        choices=["notification", "request", "response", "status"],
        default="notification",
        help="Message type (default: notification)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output raw JSON response",
    )

    args = parser.parse_args()

    result = send_message(
        to=args.to,
        subject=args.subject,
        message=args.message,
        priority=args.priority,
        msg_type=args.msg_type,
    )

    if "error" in result:
        # WHY before the json print: with --json the old code printed the error
        # payload and returned exit 0, so a caller chaining on the exit code
        # treated a failed send as delivered. The exit code must not depend on
        # the output format.
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"ERROR: {result['error']}", file=sys.stderr)
        sys.exit(1)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Message sent successfully")


if __name__ == "__main__":
    main()
