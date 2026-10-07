---
operation: create-design-document
---

# Create New Design Document




## Contents

- [When to Use](#when-to-use)
- [Prerequisites](#prerequisites)
- [Procedure](#procedure)
- [Checklist](#checklist)
- [Examples](#examples)
- [Error Handling](#error-handling)
- [Related Operations](#related-operations)

## When to Use

Use this operation when:
- Starting a new design effort from scratch
- Requirements have been received from AMCOS or directly from user
- A new feature, system, or architectural change needs to be documented

## Prerequisites

- Access to design document templates at `templates/design-template.md`
- Write access to design directories (`docs_dev/design/`, `design/requirements/`)
- Requirements document or clear understanding of what needs to be designed
- Understanding of the GUUID format for unique identification

## Procedure

### Step 1: Generate Design UUID

Generate a unique identifier for the design document using the UUID generation script.
The UUID follows the format: `PREFIX-TYPE-YYYYMMDD-HEX8` (e.g. `PROJ-DESIGN-20260130-7f3a2b4c`; prefix from patterns.md, default PROJ) — the validator rejects anything else.

```bash
python scripts/amaa_design_uuid.py --type design
```


### Step 2: Create Design Document from Template

Copy the design template to the appropriate directory and rename it with the generated UUID.

```bash
cp templates/design-template.md docs_dev/design/design-<name>-<date>-<id>.md
```

### Step 3: Populate Required Frontmatter

Update the frontmatter section with required fields:

```yaml
---
uuid: PROJ-DESIGN-20260130-7f3a2b4c
title: "Feature Name Design"
status: draft
created: 2026-01-30
updated: 2026-01-30
author: "Your Name"
type: design
---
```

### Step 4: Set State to DRAFT

The initial state must always be DRAFT. This is set in the frontmatter `status` field.

### Step 5: Register in Design Index

Add the new design to the design index file:

```bash
python scripts/amaa_design_uuid.py --file docs/design/specs/PROJ-DESIGN-20260130-7f3a2b4c.md --type SPEC
```

This updates `design/requirements/index.json` with the new entry.

### Step 6: Complete Design Content

Fill in the template sections:
- Overview / Problem Statement
- Requirements Summary
- Proposed Architecture
- Component Breakdown
- Data Flow Diagrams
- API Specifications
- Implementation Notes
- Testing Strategy
- Risk Assessment

### Step 7: Notify Stakeholders

After creating the design document, notify relevant stakeholders that a new design is available for input.

## Checklist

Copy this checklist and track your progress:

- [ ] Generate design UUID using `amaa_design_uuid.py`
- [ ] Copy template to `docs_dev/design/` with UUID-based filename
- [ ] Populate all required frontmatter fields
- [ ] Verify status is set to `draft`
- [ ] Register the design: its `uuid:` frontmatter field is written (registration step above)
- [ ] Complete all template sections with design content
- [ ] Add data flow diagrams if applicable
- [ ] Document API specifications if applicable
- [ ] Include risk assessment section
- [ ] Notify stakeholders of new design

## Examples

### Example: Create Authentication System Design

```bash
# Step 1: Generate UUID
python scripts/amaa_design_uuid.py --type design
# (actually: PREFIX-TYPE-DATE-8HEX on one line, e.g. PROJ-DESIGN-20261007-38667f0e — default prefix PROJ from uuid.py, patterns.md-overridable)

# Step 2: Create document
cp templates/design-template.md docs_dev/design/PROJ-DESIGN-20260130-7f3a2b4c.md

# Step 3: Register in index
python scripts/amaa_design_uuid.py --file docs/design/specs/PROJ-DESIGN-20260130-7f3a2b4c.md --type SPEC
# ADDED: docs/design/specs/PROJ-DESIGN-20260130-7f3a2b4c.md -> PROJ-DESIGN-20260130-7f3a2b4c
```

### Example: Frontmatter for New Design

```yaml
---
uuid: PROJ-DESIGN-20260130-7f3a2b4c
title: "User Authentication System Design"
status: draft
created: 2026-01-30
updated: 2026-01-30
author: "Architect Team"
type: design
description: "Design document for implementing secure user authentication with OAuth2 and JWT"
tags: [security, authentication, oauth, jwt]
---
```

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| UUID generation failed | Script not found or Python not available | Verify Python 3.8+ is installed; check script path |
| Template not found | Missing template file | Restore template from backup or create from skeleton |
| Permission denied | No write access to directory | Check directory permissions; ensure write access |
| Index registration failed | Malformed index.json or duplicate UUID | Validate JSON syntax; regenerate UUID if duplicate |
| Frontmatter validation error | Missing required fields | Add all required fields: uuid, title, status, created, updated |

## Related Operations

- [op-generate-design-uuid.md](op-generate-design-uuid.md) - UUID generation details
- [op-manage-state-transitions.md](op-manage-state-transitions.md) - State transition rules
- [op-submit-design-review.md](op-submit-design-review.md) - Next step after draft completion
