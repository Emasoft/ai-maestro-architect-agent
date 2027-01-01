---
name: op-validate-effort-estimate
description: "Validate effort estimates."
---

# Operation: Validate Effort Estimate

## Contents

- Purpose
- When to Use
- Prerequisites
- Procedure
- Example
- Effort Guidelines
- Error Handling

## Purpose

Validate that the issue's effort label matches the actual complexity revealed by architecture analysis. Recommend adjustments if needed.

## When to Use

- After completing architecture breakdown
- When design reveals more complexity than initially estimated
- During architecture handoff to AMOA

## Prerequisites

- GitHub CLI (`gh`) installed and authenticated
- Target repo identified: `OWNER_REPO=<owner>/<repo>`
- Issue number to validate
- Completed architecture analysis with component count

> **Multi-Repo Rule**: All `gh` commands below MUST include `--repo "$OWNER_REPO"`.

## Procedure

### Step 1: Check Current Effort Label

```bash
CURRENT_EFFORT=$(gh issue view $ISSUE_NUMBER --repo "$OWNER_REPO" --json labels --jq '.labels[].name | select(startswith("effort:"))')
echo "Current effort: $CURRENT_EFFORT"
```

### Step 2: Count Affected Components

From architecture analysis, count components:

| Component Count | Recommended Effort |
|-----------------|-------------------|
| 1 component, clear pattern | `effort:s` (small) |
| 2-3 components, existing patterns | `effort:m` (medium) |
| Multiple components, new patterns | `effort:l` (large) |
| System-wide, new architecture | `effort:xl` (extra-large) |

### Step 3: Compare Current vs Recommended

```bash
# Example: 3 components found, current is effort:s
COMPONENT_COUNT=3
CURRENT="effort:s"

if [ $COMPONENT_COUNT -gt 2 ] && [ "$CURRENT" = "effort:s" ]; then
  RECOMMENDED="effort:m"
  echo "Recommend upgrade: $CURRENT -> $RECOMMENDED"
fi
```

### Step 4: Document Recommendation in Comment

```bash
gh issue comment $ISSUE_NUMBER --repo "$OWNER_REPO" --body "_Posted by the Claude developing the **ai-maestro-architect-agent** (the ARCHITECT role; via the shared owner gh auth)._

## Effort Validation

**Current:** \`$CURRENT_EFFORT\`
**Recommended:** \`$RECOMMENDED_EFFORT\`

**Rationale:** Architecture analysis reveals $COMPONENT_COUNT components affected:
- component:api
- component:database
- component:auth

This complexity suggests \`$RECOMMENDED_EFFORT\` is more appropriate."
```

### Step 5: Update Effort Label (if change needed)

```bash
gh issue edit $ISSUE_NUMBER --remove-label "$CURRENT_EFFORT" --add-label "$RECOMMENDED_EFFORT" --repo "$OWNER_REPO"
```

### Step 6: Verify Update

```bash
gh issue view $ISSUE_NUMBER --repo "$OWNER_REPO" --json labels --jq '.labels[].name | select(startswith("effort:"))'
```

## Example

**Scenario:** Issue #123 labeled `effort:s` but architecture reveals 3 components.

```bash
OWNER_REPO="myorg/backend-api"  # Always set target repo first

# Step 1: Check current effort
CURRENT=$(gh issue view 123 --repo "$OWNER_REPO" --json labels --jq '.labels[].name | select(startswith("effort:"))')
echo "Current: $CURRENT"
# Output: effort:s

# Step 2: Comment with recommendation
gh issue comment 123 --repo "$OWNER_REPO" --body "_Posted by the Claude developing the **ai-maestro-architect-agent** (the ARCHITECT role; via the shared owner gh auth)._

## Effort Validation

**Current:** \`effort:s\`
**Recommended:** \`effort:m\`

**Rationale:** Architecture analysis suggests effort:m due to 3 components affected (API, DB, Auth). Original estimate was for single-component change."

# Step 3: Update effort
gh issue edit 123 --remove-label "effort:s" --add-label "effort:m" --repo "$OWNER_REPO"

# Step 4: Verify
gh issue view 123 --repo "$OWNER_REPO" --json labels --jq '.labels[].name | select(startswith("effort:"))'
# Output: effort:m
```

## Effort Guidelines

| Effort | Time Estimate | Typical Scope |
|--------|---------------|---------------|
| `effort:s` | 1-2 hours | Single file, clear change |
| `effort:m` | 2-8 hours | Multiple files, one component |
| `effort:l` | 1-3 days | Multiple components, integration |
| `effort:xl` | 1+ week | System-wide, new architecture |

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| No effort label found | Never assigned | Recommend appropriate effort based on analysis |
| Multiple effort labels | Data error | Remove all, add single correct label |
| AMOA rejects change | Disagreement on estimate | Document rationale, defer to AMOA decision |

## Notes

- AMAA recommends effort changes but the ORCHESTRATOR has final authority
- Document all rationale in issue comments for transparency
- Consider both technical complexity and unknowns/risks
