#!/usr/bin/env python3
"""Terminal navigation, creation, and editing exercise."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
MESSAGE_REL_PATH = Path("data") / "messages" / "message.md"
SETTINGS_REL_PATH = Path("data") / "config" / "settings.json"
EXPECTED_STATUS = "ready"
DEFAULT_TITLE = "Message Board"
HEADING_RE = re.compile(r"^#{1,6}\s+\S")
HEADING_MISSING_SPACE_RE = re.compile(r"^#{1,6}[^#\s]")


def fail(step: int, title: str, details: str, instructions: list[str]) -> None:
    sys.stdout.flush()
    if step > 1:
        print(file=sys.stderr)
    print(f"[ERROR] Step {step} of 2: {title}", file=sys.stderr)
    print(file=sys.stderr)
    print(details, file=sys.stderr)
    print(file=sys.stderr)
    print("To fix this:", file=sys.stderr)
    for idx, line in enumerate(instructions, start=1):
        print(f"  {idx}. {line}", file=sys.stderr)
    sys.exit(1)


def load_message() -> str:
    message_path = BASE_DIR / MESSAGE_REL_PATH

    if message_path.is_dir():
        fail(
            step=1,
            title="Expected a file, but found a directory!",
            details=f"  {MESSAGE_REL_PATH} is a directory, not a Markdown file.",
            instructions=[
                "Navigate into the `data/messages` directory.",
                "Remove the `message.md` directory and create a Markdown file named `message.md` containing a heading (for example: `# Hello from Cloud Shell`).",
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    if not message_path.exists():
        fail(
            step=1,
            title="Missing Markdown file!",
            details=f"  Expected file not found: {MESSAGE_REL_PATH}",
            instructions=[
                "Navigate into the `data/messages` directory.",
                "Create a Markdown file named `message.md` with a heading (for example: `# Hello from Cloud Shell`).",
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    try:
        content = message_path.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError) as exc:
        fail(
            step=1,
            title="Could not read file!",
            details=f"  Unable to read {MESSAGE_REL_PATH} as plain text ({exc}).",
            instructions=[
                "Navigate into the `data/messages` directory.",
                "Replace `message.md` with a plain text Markdown file containing a heading (for example: `# Hello from Cloud Shell`).",
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    if not content:
        fail(
            step=1,
            title="Empty Markdown file!",
            details=f"  The file `{MESSAGE_REL_PATH}` exists, but it has no text inside it.",
            instructions=[
                "Navigate into the `data/messages` directory.",
                "Edit `message.md` and add a Markdown heading (for example: `# Hello from Cloud Shell`).",
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    lines = [line.strip() for line in content.splitlines()]
    if not any(HEADING_RE.match(line) for line in lines):
        if any(HEADING_MISSING_SPACE_RE.match(line) for line in lines):
            details = (
                f'  Found a line starting with `#` in `{MESSAGE_REL_PATH}`, '
                'but Markdown headings require a space after `#` '
                '(for example: `# Hello from Cloud Shell`).'
            )
        else:
            details = (
                f"  The file `{MESSAGE_REL_PATH}` has content, "
                "but no Markdown heading was found."
            )
        fail(
            step=1,
            title="Missing Markdown heading!",
            details=details,
            instructions=[
                "Navigate into the `data/messages` directory.",
                "Edit `message.md` to include a heading starting with `# ` (for example: `# Hello from Cloud Shell`).",
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    print(f"[OK] Step 1 of 2 passed: Found valid Markdown in {MESSAGE_REL_PATH}")
    return content


def load_settings() -> dict[str, Any]:
    settings_path = BASE_DIR / SETTINGS_REL_PATH

    if settings_path.is_dir():
        fail(
            step=2,
            title="Expected a file, but found a directory!",
            details=f"  {SETTINGS_REL_PATH} is a directory, not a JSON file.",
            instructions=[
                "Navigate into the `data/config` directory.",
                'Replace the `settings.json` directory with a JSON file containing `{"title": "Message Board", "status": "ready"}`.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    if not settings_path.exists():
        fail(
            step=2,
            title="Missing JSON configuration file!",
            details=f"  Expected file not found: {SETTINGS_REL_PATH}",
            instructions=[
                "Navigate into the `data/config` directory.",
                'Create a JSON file named `settings.json` containing `{"title": "Message Board", "status": "ready"}`.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    try:
        raw_text = settings_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        fail(
            step=2,
            title="Could not read configuration file!",
            details=f"  Unable to read {SETTINGS_REL_PATH} as UTF-8 text ({exc}).",
            instructions=[
                "Navigate into the `data/config` directory.",
                'Ensure `settings.json` is a valid JSON file containing `"status": "ready"`.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        fail(
            step=2,
            title="Invalid JSON syntax!",
            details=(
                f"  Could not parse `{SETTINGS_REL_PATH}` as JSON "
                f"(line {exc.lineno}, column {exc.colno}: {exc.msg})."
            ),
            instructions=[
                "Navigate into the `data/config` directory.",
                "Fix the JSON syntax in `settings.json` (use double quotes around keys and strings, separate fields with commas, and avoid trailing commas).",
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    if not isinstance(data, dict):
        fail(
            step=2,
            title="Invalid JSON structure!",
            details=f"  `{SETTINGS_REL_PATH}` must contain a JSON object (`{{ ... }}`).",
            instructions=[
                "Navigate into the `data/config` directory.",
                'Edit `settings.json` so it contains a JSON object with `"status": "ready"`.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    if "status" not in data:
        fail(
            step=2,
            title='Missing "status" key!',
            details=f'  No `"status"` key was found in `{SETTINGS_REL_PATH}`.',
            instructions=[
                "Navigate into the `data/config` directory.",
                'Edit `settings.json` and add `"status": "ready"` inside the JSON object.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    status = data["status"]
    if not isinstance(status, str):
        fail(
            step=2,
            title='Invalid "status" value!',
            details=(
                f'  In `{SETTINGS_REL_PATH}`, `"status"` must be a JSON string '
                f'(got {json.dumps(status)}).'
            ),
            instructions=[
                "Navigate into the `data/config` directory.",
                'Edit `settings.json` and set `"status": "ready"`.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    if status.strip().lower() != EXPECTED_STATUS:
        fail(
            step=2,
            title="Configuration is broken!",
            details=(
                f'  In `{SETTINGS_REL_PATH}`, `"status"` is set to {json.dumps(status)} '
                f'(expected "{EXPECTED_STATUS}").'
            ),
            instructions=[
                "Navigate into the `data/config` directory.",
                f'Edit `settings.json` and change `"status": {json.dumps(status)}` to `"status": "{EXPECTED_STATUS}"`.',
                "Navigate back to `terminal-exercise` and run `python3 app.py` again.",
            ],
        )

    print(f"[OK] Step 2 of 2 passed: Validated {SETTINGS_REL_PATH}")
    return data


def main() -> None:
    message = load_message()
    settings = load_settings()
    raw_title = settings.get("title")
    title = (
        raw_title.strip()
        if isinstance(raw_title, str) and raw_title.strip()
        else DEFAULT_TITLE
    )
    border = "=" * max(40, len(title) + 4)

    print()
    print(border)
    print(f"  {title}")
    print(border)
    print(message)
    print(border)
    print()
    print("Success! You navigated, created, and edited the files from the terminal.")


if __name__ == "__main__":
    main()
