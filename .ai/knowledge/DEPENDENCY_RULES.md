---
status: template
tier: 3
last_verified: never
verified_against: none
---

# Dependency Rules

> TEMPLATE — fill in with the real import/dependency direction actually
> observed in this codebase (verify with real greps/reads across multiple
> files), plus the real policy (if any) for adding new third-party
> dependencies.

## Internal dependency direction

[Fill in: which internal modules/layers are allowed to depend on which,
as actually practiced — cross-reference `MODULE_MAP.md`. State this as a
verified observation ("checked N files, none violate this") rather than
an assumed rule.]

## What would violate this (if nothing does yet, say so)

[Fill in: concrete examples of the kind of import that would break the
established direction, so a future change can self-check against this
list.]

## Policy for adding new third-party dependencies

[Fill in, only if a real policy exists in this project (a documented
process, a pattern observed in PR history, or a stated preference from
the team) — otherwise leave explicitly noted as "not yet established."]

## Dependencies with known constraints

[Fill in, only if real: any dependency in this project pinned to a
specific version for a real, documented reason, or any dependency with
known breaking-change risk relevant to this project's usage of it.]
