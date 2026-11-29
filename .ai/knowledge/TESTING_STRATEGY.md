---
status: template
tier: 2
last_verified: never
verified_against: none
---

# Testing Strategy

> TEMPLATE — fill in by reading the real test setup (test runner config,
> real test files, real CI test job) — not by assuming a standard testing
> pyramid applies.

## Test runner(s) and real configuration

[Fill in: which real test tool(s) this project uses, and any
non-default configuration worth knowing (e.g. disabled parallelism due to
shared state, specific setup/teardown requirements).]

## What test tiers actually exist here

[Fill in: does this project distinguish unit vs. integration vs. E2E
tests? How, concretely (folder convention, naming convention, env-var
gating)? Which tiers run automatically (in CI, on every `test` command)
and which are opt-in/manual?]

## What CI actually runs

[Fill in: the real CI configuration — which jobs exist, what triggers
them, what real secrets/services (e.g. a database container) they
provision.]

## What is NOT covered by automated tests

[Fill in, honestly: which real, important parts of this system have no
automated test coverage, so a future task knows to verify those manually
rather than trusting a green test run to mean those paths are safe.]

## Real test-writing convention

[Fill in: a real example of a test file/case from this project, showing
its actual naming and structure convention — for a future task to
imitate.]
