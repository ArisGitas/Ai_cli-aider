---
status: template
tier: 2
last_verified: never
verified_against: none
---

# Data Flow

> TEMPLATE — fill in during `PROJECT_INIT.md` step 8. Describes how data
> actually moves through this specific system, traced from real code.

## Primary data flows

[Fill in: for each major operation this system performs (e.g. "user
submits a form," "a scheduled job runs," "an external webhook arrives"),
trace where the data enters, what transforms/validates it, where it's
persisted, and what (if anything) it triggers downstream. One subsection
per flow, each grounded in real file references.]

### Flow: [name]
- **Entry point**: [real file/function]
- **Validation**: [real mechanism, real file, or "none found"]
- **Transformation**: [what happens to the data, where]
- **Persistence**: [where/how it's stored, if at all]
- **Downstream effects**: [what else reacts to this data changing, if anything]

## State that lives outside the primary database

[Fill in, only if real: caches, in-memory state, session stores, external
system state this project treats as a secondary source of truth. Note
how it's kept in sync (or the fact that it isn't, if that's a real,
observed risk).]

## Data this project treats as sensitive

[Fill in: what data, if any, is handled with special care in this
codebase (PII, secrets, payment data, etc.) and what real mechanism
exists for that — encryption, masking, access restriction. Cross-
reference `SECURITY_RULES.md`. Leave empty if not yet determined.]
