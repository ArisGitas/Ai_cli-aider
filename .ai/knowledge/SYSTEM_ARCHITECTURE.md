---
status: template
tier: 2
last_verified: never
verified_against: none
---

# System Architecture

> TEMPLATE — fill in during `PROJECT_INIT.md` steps 3 and 8. Trace real
> code, don't describe an assumed/typical architecture for this stack.

## Topology

[Fill in: every external system this project talks to (databases, other
services, third-party APIs, queues, caches) and how they connect — a
diagram or a table. For each: purpose, where the integration code lives
(real file path), how failure of that system affects this one.]

## Layers/boundaries that actually exist in this codebase

[Fill in: does this project actually separate routing from business logic
from data access? Where, concretely (real folder paths)? Don't assume a
standard layering (MVC, hexagonal, etc.) applies just because it's common
for this stack — verify it's actually how this codebase is organized.]

## Request/operation lifecycle (at least one real, traced example)

[Fill in: pick one real, representative flow (e.g. handling one incoming
API request, or one background job) and trace it through the actual code,
file by file, the way `PROJECT_INIT.md` step 3 describes. This should
read like a narrated walkthrough with real file references, not a
generic sequence diagram.]

## Synchronous vs. asynchronous work

[Fill in: what, in this project, happens inline in a request/response
cycle vs. dispatched to a background job/queue/worker? What's the actual
mechanism used for async work here, if any?]

## Scaling/deployment constraints worth knowing

[Fill in: any in-memory state, single-instance assumptions, or other
constraints that would break if this project were scaled horizontally
without change — only if actually found in the real code (e.g. an
in-process cache, an in-memory lock, a comment noting the limitation).
Don't speculate about constraints that haven't been verified.]
