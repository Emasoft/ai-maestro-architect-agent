# Changelog

All notable changes to this project will be documented in this file.
## [2.18.1] - 2027-01-01

### Bug Fixes

- Tell the reader to set OWNER_REPO in 15 docs
- Keep the table of contents at the top of edge-case-protocols

### Documentation

- Adopt 3-pillars spec 4.0.0 (TRDD-6YT0RQZE)

## [2.18.0] - 2027-01-01

### Bug Fixes

- Require ai-maestro-plugin 3.x (#29)

## [2.17.22] - 2027-01-01

### Bug Fixes

- Resolve 10 code-review findings across scripts, skills docs, and tests
- Add missing `status` subcommand at 7 doc sites + stale output lines (review findings F1/F3/F6)
- Move the CPV pin to v5.39.8, add a secret scan, stop trailing spaces in the changelog
- Multi-repo compliance + governance v3 across 31 files

### Documentation

- Replace phantom output lines with the scripts' real stdout (review findings R1/R2/R3)
- Fix residual phantom outputs found by third adversarial review (F1-F4)
- Fix --format flag, bare-call, GUUID premise, and archive output (fourth review F1-F5)
- Fix _v0001 first-version output, collision remedy, legacy checklist qualifier (fifth review F1-F3)
- Gap-safe sequence rule, checklist scoping, dual-flow search example (sixth review F1-F3)
- Strip .md suffix in sequence recipe — grep $-anchor missed real filenames (self-check before seventh review)
- Relabel sequence-recipe output to real semantics (seventh review F2)
- Version-suffix hardening, octal note, and the durable meta-lesson (eighth review F1/F2/Q5)
- Witness clause, copy-safe octal note, sed-order pin (ninth review F1-F3)
- Fix invalid example UUIDs — hex segment was 6 chars, validator demands 8 (tenth review F1 + self-check)
- All example UUIDs now validator-valid; fictional format pattern replaced with the real one
- Fix phantom --type design (argparse rejects it), wrong --output flag, ADDED type mismatch (eleventh review F1-F3)
- Last generator-context PROJ-DESIGN literals → PROJ-SPEC; cp path aligned; CWD lines (twelfth review F1-F3, F7)
- Add project-root CWD prerequisite to op-generate-design-uuid (missed file from previous commit)
- Record the review chain's deferred list and close it (thirteenth review verdict: STOP)
- Complete the deferral ledger per the closing review (all four items, trigger wording, audited CWD claim)
- Fix skill examples that wrote or marked files executable inside the checkout
- Clear the markdown findings the new CPV version reports
- Name the repo variables without the undefined agent folder
- Bring over the repo and owner flags the branch merge missed
- State when the old CPV pin failed, not that it always did

### Features

- Update amaa-design-lifecycle skill with AI Maestro project scripts

### Miscellaneous

- Ignore credential files (janitor TRDD-V4DQJ1NV)
- Ignore generated janitor memory reports
- Track the sanitized final reports

### Styling

- End one report with a newline
- Two line breaks in archived card DMIRQOCD

### Merge

- Feature/project-script-references into main

## [2.17.21] - 2026-10-02

### Bug Fixes

- V4.0.0 refused-is-a-column + ratified baseline payloads

## [2.17.20] - 2026-09-29

### Refactor

- Delete dead do_bump() — stale twin of the fixed path

## [2.17.19] - 2026-09-29

### Bug Fixes

- README drift-fail tightened and made tree-clean (review round 3)

## [2.17.18] - 2026-09-29

### Bug Fixes

- Stage README.md with the release commit
- Review round-2 findings on the changelog/README wave

## [2.17.17] - 2026-09-29

### Bug Fixes

- Changelog headings render as headings, not code blocks

## [2.17.16] - 2026-09-29

### Miscellaneous

- TRDD-6YT0RQZE complete — v2.17.15 published, close-out done

## [2.17.15] - 2026-09-29

### Bug Fixes

- Executable bit on test_template_self_id.py — ruff EXE001 gate (TRDD-6YT0RQZE)

### Documentation

- Run_git_cliff docstring matches the --prepend invocation (TRDD-G4OVFAJI follow-up)
- Call-site comment names the real flags (TRDD-G4OVFAJI follow-up 2)
- Caveat replaced with the measured fresh-file fact (TRDD-G4OVFAJI follow-up 3)
- Add TRDD-6YT0RQZE — adopt GOV-R41 + G1.2 bylines + 3.0.0 citation fix (issue 27)
- TRDD-6YT0RQZE todo — wave starting
- TRDD-6YT0RQZE dev — workers dispatching
- TRDD-6YT0RQZE — unblock-when to frontmatter, owner id corrected (review round 3)
- TRDD-6YT0RQZE — body prose predicate removed (frontmatter field is canonical)
- Cite 3-pillars spec 3.0.0 (pushed canon) in sub-agents + kanban skill (TRDD-6YT0RQZE)
- TRDD-6YT0RQZE — acceptance-report requirements recorded on-card (review finding 6c)
- TRDD-6YT0RQZE — predicate trigger/action wording, placeholder project-id note (review round 4)
- TRDD-6YT0RQZE testing — suite 407 passed/3 skipped, acceptance report posted (issue 27 comment 5889515893)
- README version 2.17.14 + complete 27-skill inventory (TRDD-6YT0RQZE docs pass)
- TRDD-6YT0RQZE ai_review — canonical pipeline publish next (v2.17.15)
- TRDD-6YT0RQZE — implementation-commits populated before archive freeze

### Features

- Cite GOV-R41 by number; align failed-card teaching to pushed spec 3.0.0 (TRDD-6YT0RQZE)
- PRRD G1.2 byline in every GitHub post-body template; AMP self-id modeled (TRDD-6YT0RQZE)

### Memory

- Trim ATOM-7KWW-K57Q desc to the 200-char cap
- Split oversized ATOM-S4SF-VMIJ into two facts (janitor split pass)

## [2.17.14] - 2026-09-28

### Bug Fixes

- Cliff --prepend not -o — regeneration was discarding tagged history

## [2.17.13] - 2026-09-28

### Documentation

- Backfill the 2.17.12 entry with the real ledger (TRDD-G4OVFAJI)

## [2.17.12] - 2026-09-28

Aligns the plugin to 3-pillars spec 4.0.0 and Claude Code 2.1.249–2.1.284 (TRDD-G4OVFAJI).

### Changed
- Kanban vocabulary: the retired 17-column teaching replaced with the ratified 22-column canon (19 lifecycle + 3 exception) across the persona, five sub-agents, and the kanban skill.
- Transition authority: the removed `design → dispatch` row replaced by the live `plan → dispatch` (assignee) path; the AMOA messaging edge sourced to governance-spec R6.5 (`arch-int-member-edges`), cross-checked 2026-09-28.
- Dead pointer to `~/.claude/rules/trdd-approval-tiers.md` replaced with the seeded overlay, qualified for non-seeded workdirs.
- Channel reference: six new version rows (2.1.251/260/261/271/277/284) and delivery-observable prose extended through 2.1.271 — a `SendMessage` result is not a read receipt.
- executor.py: todo-tools note updated to the 2.1.268 allowlist; the plan file remains the tracking artifact on every model.
- PROJECT wikimem: 4.0.0 canon atom + count-arithmetic lesson recorded (EHT).

### Bug Fixes
- Sync pyproject to 2.17.11 — CPV MAJOR version-mismatch gate

### Miscellaneous
- Update uv.lock
- V2.17.11 (TRDD-G4OVFAJI)
- V2.17.12
