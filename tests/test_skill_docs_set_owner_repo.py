#!/usr/bin/env python3
"""Every skill doc that uses $OWNER_REPO tells the reader to set it.

With an empty value `gh ... --repo ""` does not fail inside a git repo: it
silently acts on the repository of the current folder, so a pasted command can
label, close or comment on issues in the wrong repo.
"""

import re
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
SKILLS = REPO_ROOT / "skills"

USES = re.compile(r"\$\{?OWNER_REPO\b")
SETS = re.compile(r"\bOWNER_REPO=")


def test_every_doc_using_owner_repo_says_to_set_it():
    docs = [p for p in SKILLS.rglob("*.md") if USES.search(p.read_text(encoding="utf-8"))]
    assert docs, "no skill doc uses $OWNER_REPO: this test checks nothing"
    missing = [
        str(p.relative_to(REPO_ROOT))
        for p in docs
        if not SETS.search(p.read_text(encoding="utf-8"))
    ]
    assert not missing, f"these docs use $OWNER_REPO without saying to set it: {missing}"
