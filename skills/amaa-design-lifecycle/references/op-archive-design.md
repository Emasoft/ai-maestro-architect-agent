---
operation: archive-design
---

# Complete and Archive Design




## Contents

- When to Use
- Prerequisites
- Procedure
- Checklist
- Examples
- Summary
- Error Handling

## When to Use

Use this operation when:
- All requirements from the design have been implemented
- Implementation has been verified and tested
- The design document needs to be archived for historical reference
- The project or feature is complete

## Prerequisites

- Design document is in IMPLEMENTED, DEPRECATED, or SUPERSEDED state
- All implementation tasks are complete
- Verification testing has passed
- No outstanding deviations require resolution

## Procedure

### Step 1: Verify All Requirements Implemented

Check that every requirement in the design has been implemented:

```bash
# Verify completion against the checklist below
```

This checks:
- All requirements have linked artifacts
- All tasks are marked complete
- No blocking issues remain

### Step 2: Create Completion Report

Generate a final report documenting the implementation:

```bash
# Write the completion report per the template below
```

The report includes:
- Requirements coverage summary
- Deviations summary
- Implementation timeline
- Lessons learned

### Step 3: Archive to Historical Folder

The `archive` subcommand is the only way to reach ARCHIVED — never the `status` subcommand.
It transitions the state and moves the document in one step:

```bash
python scripts/amaa_design_lifecycle.py archive --uuid <UUID> --reason "Implementation complete"
```

This:
- Moves the document to `<design_root>/archive/` (design_root from patterns.md; default `docs/design`)
- Updates the design index with archived status
- Preserves all history and metadata

### Step 4: Final State - ARCHIVED

The design is now in terminal ARCHIVED state. It serves as:
- Historical reference
- Template for similar future designs
- Documentation for maintenance teams

## Checklist

Copy this checklist and track your progress:

- [ ] Verify all requirements are implemented
- [ ] Confirm all tasks are complete
- [ ] Run final verification: the completion checklist below
- [ ] Generate completion report
- [ ] Review completion report with stakeholders
- [ ] Archive design document via the `archive` subcommand (moves to `<design_root>/archive/` and transitions to ARCHIVED)
- [ ] Notify stakeholders of completion

## Examples

### Example: Archive Authentication Design

```bash
# Step 1: Verify completion
# Verify completion against the checklist below
# Step 2: Create completion report
# Write the completion report per the template below
# write the report yourself; it lives wherever the template directs — no tool prints a path

# Step 3: Archive (the archive subcommand — only reachable from IMPLEMENTED/DEPRECATED/SUPERSEDED)
python scripts/amaa_design_lifecycle.py archive --uuid PROJ-DESIGN-20260130-7f3a2b4c --reason "Implementation complete"
# Reason: Implementation complete
# (no further output — the path above IS the printed location)
```

### Example: Completion Report Format

```markdown
# Design Completion Report

**Design UUID:** PROJ-DESIGN-20260130-7f3a2b4c
**Title:** User Authentication System Design
**Completed:** 2026-02-20

## Summary

The user authentication system design has been fully implemented. All 4 requirements
have been satisfied with 2 documented deviations.

## Requirements Coverage

| Requirement | Status | Artifact |
|-------------|--------|----------|
| REQ-AUTH-001 | Complete | src/auth/service.py |
| REQ-AUTH-002 | Complete | src/auth/token_manager.py |
| REQ-AUTH-003 | Complete | src/auth/password.py |
| REQ-AUTH-004 | Complete | src/auth/service.py |

## Deviations Summary

| # | Description | Impact |
|---|-------------|--------|
| 1 | Added rate limiting | Low |
| 2 | Token expiry reduced | Low |

## Timeline

- **Design Created:** 2026-01-30
- **Review Completed:** 2026-02-05
- **Approved:** 2026-02-05
- **Implementation Started:** 2026-02-06
- **Implementation Completed:** 2026-02-18
- **Archived:** 2026-02-20

Total Duration: 21 days

## Lessons Learned

1. Rate limiting should be considered in initial design
2. Security team should review designs earlier in process
3. Module breakdown was accurate - implementation followed design closely
```

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| Verification failed | Outstanding requirements | Complete all requirements before archival |
| Incomplete tasks | Tasks still in progress | Finish all implementation tasks |
| Invalid state transition | Design not in IMPLEMENTED/DEPRECATED/SUPERSEDED state | Must reach IMPLEMENTED (or DEPRECATED/SUPERSEDED) before archiving |
| Archive failed | Permission denied | Check write access to the archive directory |
| Report generation failed | Missing data | Ensure all tracking data is present |

## Related Operations

- [op-track-implementation.md](op-track-implementation.md) - Previous step in workflow
- [op-manage-state-transitions.md](op-manage-state-transitions.md) - State transition rules
- [op-create-design-document.md](op-create-design-document.md) - Start new design cycle
