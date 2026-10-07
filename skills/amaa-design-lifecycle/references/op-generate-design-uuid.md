---
operation: generate-design-uuid
---

# Generate Design UUID




## Contents

- When to Use
- Prerequisites
- Procedure
- Checklist
- Examples
- UUID Format Rules
- Error Handling

## When to Use

Use this operation when:
- Creating a new design document that needs a unique identifier
- Registering a design in the design index
- Linking design documents to implementation artifacts
- Ensuring traceability from requirements to implementation

## Prerequisites

- Python 3.8+ installed
- Run from the project root (the scripts default `--project-root` to the current directory)
- Access to the UUID generation script at `scripts/amaa_design_uuid.py`
- Understanding of the UUID format requirements

## Procedure

### Step 1: Understand the UUID Format

Design UUIDs follow the pattern:

```
PREFIX-TYPE-YYYYMMDD-HEX8
```

Components:
- **PREFIX**: Project prefix from patterns.md (`uuid_prefix:`, default PROJ)
- **TYPE**: Document type (SPEC, PLAN, ADR — the script's argparse choices; "design" is not a type the generator accepts)
- **YYYYMMDD**: Creation date
- **HEX8**: 8 hex chars from UUID v4 (`uuid4().hex[:8]`)

Example: `PROJ-SPEC-20260130-7f3a2b4c`

### Step 2: Generate UUID Using Script

Use the generation script to create a unique identifier:

```bash
python scripts/amaa_design_uuid.py --type spec
```

For a specific feature name:

```bash
python scripts/amaa_design_uuid.py --type spec --prefix DESIGN   # --prefix overrides the patterns.md prefix (uppercased)
```


### Step 3: Manual UUID Generation (Fallback)

If the script is unavailable, generate manually:

1. Determine the type: `design`
2. Create the feature slug: lowercase, kebab-case, no special characters
3. Get today's date: `YYYYMMDD` format
4. Generate unique suffix: 6 random alphanumeric characters

```bash
# Manual generation example
DATE=$(date +%Y%m%d)
SUFFIX=$(cat /dev/urandom | LC_ALL=C tr -dc 'a-z0-9' | head -c 6)
echo "design-feature-name-${DATE}-${SUFFIX}"
```

## Checklist

Copy this checklist and track your progress:

- [ ] Identify the document type (design, pdr, spec, etc.)
- [ ] Determine the feature name for the slug
- [ ] Run UUID generation script
- [ ] Verify UUID is unique in design index
- [ ] Record UUID in design document frontmatter

## Examples

```bash


### Example: UUID in Document Frontmatter

  ]
}
```

### Example: UUID in Document Frontmatter

```yaml
---
uuid: PROJ-SPEC-20260130-7f3a2b4c
title: "Payment Gateway Integration Design"
status: draft
created: 2026-01-30
updated: 2026-01-30
---
```

### Example: UUID in Design Index

```json
{
  "designs": [
    {
      "uuid": "PROJ-SPEC-20260130-7f3a2b4c",
      "title": "Payment Gateway Integration Design",
      "status": "draft",
      "created": "2026-01-30",
      "path": "docs_dev/design/PROJ-SPEC-20260130-7f3a2b4c.md"
    }
  ]
}
```
### Example: Generate a SPEC UUID

```bash
python scripts/amaa_design_uuid.py --type spec
# (prints one line: PROJ-SPEC-20260130-7f3a2b4c)
```
## UUID Format Rules

| Rule | Description | Valid Example | Invalid Example |
|------|-------------|---------------|-----------------|
| Date format | YYYYMMDD | `20260130` | `2026-01-30`, `01302026` |
| Hex suffix | Exactly 8 hex chars | `7f3a2b4c` | `abc` (too short), `abcdefghij` (too long), `xyz` (non-hex) |
| No spaces | Entire UUID has no spaces | `PROJ-SPEC-20260130-7f3a2b4c` | `PROJ SPEC 20260130 7f3a2b4c`

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| Script not found | Missing amaa_design_uuid.py | Check script path; restore from backup |
| UUID collision | Generated UUID already exists | Regenerate with different suffix |
| Invalid type | Unknown document type | Use valid type: design, pdr, spec, feature, decision, architecture |
| Invalid characters | Special characters in feature name | Use only lowercase letters, numbers, hyphens |
| Index not found | design/requirements/index.json missing | Create index file first |

## Related Operations

- [op-create-design-document.md](op-create-design-document.md) - Uses UUID during document creation
- [op-manage-state-transitions.md](op-manage-state-transitions.md) - UUID required for state management
