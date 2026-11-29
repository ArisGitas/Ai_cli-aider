---
status: not applicable
tier: 3
last_verified: never
verified_against: none
---

# Database Structure

> TEMPLATE — fill in by reading the real schema (migration files, ORM
> models, or a live schema dump) — never assume a schema shape from the
> project's domain alone.

## Database engine(s) and access method

[Fill in: which real database technology (or technologies) this project
uses, and how the code talks to it — ORM name and version, query builder,
or raw driver. Note if there is more than one database/environment (e.g.
separate dev/prod instances) and how the code distinguishes between
them — this has been a real source of incidents in other projects
(applying a change to only one of several live databases), so if this
project has more than one real database instance, say so explicitly here.]

## Core entities

[Fill in: a table of the real, significant data models/tables — name,
purpose, and its most important relationships. Don't enumerate every
column of every table here unless the project is small enough that doing
so is genuinely useful — link to the real schema file instead of
duplicating it wholesale.]

| Entity | Purpose | Key relationships |
|---|---|---|
| [ ] | | |

## Migration process

[Fill in: how schema changes are actually made in this project — the
real command(s), whether migrations are auto-generated or hand-written,
and critically: how many real database environments/instances exist that
a migration must be applied to, and how that's actually done here.]

## Constraints/relationships enforced at the database level

[Fill in, only if real: any place this project relies on the database
itself to enforce a rule (foreign key behavior, unique constraints,
check constraints) rather than application code — these are often
load-bearing and easy to accidentally break by "simplifying" in a future
change.]

## Known data-integrity risks

[Fill in, only if genuinely found: any place where consistency depends on
application code getting something right every time (e.g. a
multi-table write that isn't wrapped in a transaction) — cross-reference
`../failures/LESSONS_LEARNED.md` once populated.]
