# 3-pillars v4.0.0 conformance audit — ai-maestro-architect-agent

Arbiter: design/specs/3-pillars-spec.md @ Emasoft/ai-maestro a40fdce19 (spec-version 4.0.0).
Scope: READ-ONLY. design/ corpus + governance-teaching surfaces. Repo HEAD at audit: 3af6874 (2026-09-29).

## Verdict: 1 finding

## Zone check (3P-ZON-01/02/04) — PASS
proposals/ tasks/ archived/ refused/ + requirements/. No refused cards.

## Column vocabulary (3P-KAN-01 + 3P-KAN-20) — PASS
completed x11, complete x4, published x3 — all legal. Grandfathered: 0.

## failed-as-open (3P-ZON-06) — PASS
0 cards with `column: failed`.

## Teaching surfaces — 1 finding

### F1 — a superseded "canonical 5-column system" taught as current (3P-KAN-01 / 3P-KAN-20)
skills/amaa-label-taxonomy/references/label-taxonomy-details.md:33 — heading "## Kanban Columns (Canonical 5-Column System)" with the table backlog/pending/in_progress/review/completed (`status:backlog`-style labels). None of these are board columns in the ratified 22 (3P-KAN-01); the heading asserts currency ("Canonical"). Referenced as live from skills/amaa-label-taxonomy/SKILL.md:48 ("Read by AMAA"). GitHub-Project label taxonomy vs board columns are different surfaces, but teaching a 5-column vocabulary as canonical in a governance repo contradicts the 22-column spec and the repo's own main-agent (which teaches 22 + 27-value legal set). Suggested fix: re-table the labels against the current 22-column names or mark the section as the historical GitHub-label mapping.

## Conformant (recorded, not findings)
- `approval-tier:` taught retired/decode-only in agents/main-agent.md:615, five amaa-* subagents (planner:27, documentation-writer:25, modularizer-expert:25, cicd-designer:25, api-researcher:26), and skills/amaa-prrd-trdd-kanban/SKILL.md:37,66.
- `failed` taught open (main-agent:557); bracket values + refusal lifecycle taught per spec (main-agent:552-556); 22-column current.
- `min-approval-requirement:` taught (main-agent:613-719 + subagents).
- Daemon mentions are all Docker/k8s troubleshooting — no pre-4.0.0 daemon-exit-semantics claims.
- conforms-to-spec stamp: absent (allowed per 3P-VER-02).

*Audit by the Claude responsible for the integrator project's integration work (INTEGRATOR role), on the hub session's (ai-maestro-9b) fan-out directive, 2026-10-01.*
