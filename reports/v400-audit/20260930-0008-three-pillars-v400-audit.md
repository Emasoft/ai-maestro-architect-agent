# 3-pillars v4.0.0 conformance audit — ai-maestro-architect-agent

Date: 2026-09-30 (audit run ~00:08 +0200). READ-ONLY conformance audit of ~/Code/EMASOFT-ARCHITECT-AGENT/ai-maestro-architect-agent against 3-pillars-spec v4.0.0 (ai-maestro, governance-rules head a40fdce19) and the 2026-09-24 owner rulings: (a) `refused` is a COLUMN, not a folder; (b) `failed` cards STAY OPEN/retryable — archiving a failed card is a separate definitive act reserved to MANAGER/CHIEF-OF-STAFF; (c) ratified vocabulary is 22 board columns (19 lifecycle + 3 exception); LEGAL `column:` set is 27 (five bracket values: proposal/planned/refused/completed/cancelled). Pre-3.0.0 cards entered todo/design/backburner on or before 2026-08-23 are grandfathered (3P-KAN-21).

## Summary verdict

**PASS with 3 findings (0 HIGH, 1 MED, 2 LOW).** The shipped governance-teaching surfaces are fully aligned to v4.0.0 vocabulary and failed/refused semantics: the main agent persona, all five sub-agents, and the kanban skill teach 22/27 exactly, teach `failed` is non-terminal and never archived, and list `refused` as a bracket VALUE. The board itself is clean: zero cards in the open zone, and all 18 archived cards carry legal column values. The residue is (1) the board-hygiene test suite, which encodes pre-4.0.0 folder semantics for `refused` and treats `completed`/`cancelled` as its ALWAYS_TERMINAL set without the 22-board columns, and (2) CI/CD skill references that teach GitHub branch-protection payloads with `required_linear_history` and `required_approving_review_count: 1` — git-practice content, judged in context, but they contradict the ratified baseline a downstream repo would be pointed at.

## Findings

| Severity | File:line | What | Why it violates v4.0.0 |
|---|---|---|---|
| MED | tests/test_board_hygiene.py:40,51-53,88-90,146-149 | Test suite encodes `refused` as folder-only: comment "`refused` -> belongs in refused/, never tasks/", `card_is_terminal()` returns True for column `refused`, and the terminal-control asserts `card_is_terminal("refused", "publish") is True` | 2026-09-24 ruling (a): `refused` is a live COLUMN (an exception-adjacent board value in the 27-value legal set), not a folder-only state. A card set `column: refused` in design/tasks/ is a legal board state, but this suite reds on it and its docstring teaches the folder reading. Tooling asserting refused cannot be a live column is exactly the flagged pattern. Also: ALWAYS_TERMINAL = {completed, cancelled, superseded} omits nothing from the 22 (correct), but the REFUSED special-case predates ruling (a). |
| LOW | skills/amaa-cicd-design/references/op-configure-branch-protection.md:55-57,181-184 | Teaches branch protection with `required_approving_review_count: 1` and `required_linear_history: true` | Contradicts the ratified baseline pair (2026-08-08 USER rulings: `required_linear_history` removed; review count 0, since GitHub forbids self-approval). Judged in context: this is generic git-protection teaching for downstream projects, not the kanban baseline itself, hence LOW not MED — but a repo configured from this reference drifts from the janitor-enforced baseline and re-fires it. |
| LOW | skills/amaa-cicd-design/references/op-enforce-tdd-pipeline.md:125 and skills/amaa-cicd-design-ops/references/gh-cli-scripts.md:39 and skills/amaa-cicd-design/references/gh-cli-scripts.md:58 | Same two stale settings (`required_approving_review_count: 1`; gh-cli-scripts.md:39 also pairs it with a protection payload) repeated in three more references | Same violation as above, repeated across the CI/CD skill surface; each is a copy-paste payload a user could run verbatim, each deviating from the ratified baseline. |

Not flagged: agents/ai-maestro-architect-agent-main-agent.md:709 mentions `required_linear_history` — but as a member of the `baseline-history-protect` rule LIST in the ratified-baseline description; in context it is the canonical teaching of what the baseline pair contains, consistent with the governance-rules baseline as enforced. The task brief warned this cliff.toml-shaped hit should be judged in context; cliff.toml itself has no required/linear mention. Reports under reports/ (e.g. reports/plugin-self-audit/20260816_170123+0200-axis2-governance.md:21 "17-column vocabulary") are dated evidence artefacts of their time, not shipped governance teaching — not flagged.

## Grandfathered-notes (pre-3.0.0 cards NOT flagged, with why)

- design/tasks/ is EMPTY (only .gitkeep) and design/proposals/ and design/refused/ are empty — no open-zone card exists to be grandfathered or flagged.
- design/archived/ (18 cards): every `column:` value is inside the 27-value legal set: complete (6YT0RQZE, G5YIPLBD, G4OVFAJI, ZT5TP8YO), completed (SGW7EITB, VOA81T1C, JKBVDN7G, M3RV5THO, WDM195GD, QW4ISL8Z, DMIRQOCD, ET0STPKK, HN65IC8P, TYB3Q1NJ, K4Y86M6G), published (536c42e3, 364ccafc, RQETHEMJ). `complete` on an archived card is legal under v4.0.0 release-via:none terminal semantics (and cards archived before the AS-ITSELF ruling keep their column); `completed`/`published` are bracket/terminal values. No value outside the legal 27 exists anywhere in design/.
- design/requirements/PRRD.md:38 references the v2 column: schema and proposals/tasks lifecycle — conformant, not a card.
- The two legacy v1 UUID-id archived cards (536c42e3, 364ccafc) are grandfathered per TRDD-ET0STPKK / governance-audit-rulings memory: renaming would break inbound references.

## Clean areas

- agents/ai-maestro-architect-agent-main-agent.md:527-559: teaches the exact v4.0.0 canon — 22 columns (19 lifecycle + 3 exception), 27-value legal set with the five bracket values, superseded-is-not-bracket, 3P-KAN-21 grandfathering, and ruling (b) verbatim: "`failed` is **not** terminal and is never archived: it stays in design/tasks/ and returns to dev when its blocker clears. Giving up on one is an explicit cancelled — that, not a failed-archive, is the way out."
- agents/amaa-{planner,documentation-writer,modularizer-expert,cicd-designer,api-researcher}.md: all five teach "22 columns (19 lifecycle + 3 exception)" per 3-pillars.
- skills/amaa-prrd-trdd-kanban/SKILL.md:44,136: teaches 22-column transition rules (3-pillars 3.0.0); no stale 17/19-column counts, no failed-archive path, no refused-as-folder teaching anywhere in the skill.
- CHANGELOG.md:86 records the 17-column retirement — historical statement, correct.
- commands/ and hooks/: zero hits for any stale pattern (17-column, 19-column, binary daemon exit, SERVER_ABSORBED_TASKS, required_linear_history, approving_review_count 1, failed-archive, refused-folder).
- README.md: no vocabulary or count claims to violate.
- "binary daemon exit" and "SERVER_ABSORBED_TASKS": zero hits repo-wide (excluding .git and reports/ evidence) — clean.
EOF-OF-REPORT
