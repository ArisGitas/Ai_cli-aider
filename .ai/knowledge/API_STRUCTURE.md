---
status: not applicable
tier: 3
last_verified: never
verified_against: none
---

# API Structure

> TEMPLATE — fill in by reading real route/endpoint definitions. If this
> project has no API surface (e.g. it's a library or a CLI tool), say so
> explicitly and skip the rest of this file rather than inventing one.

## API style

[Fill in: REST, GraphQL, RPC, CLI commands, message-based, or other —
whichever this project actually uses, verified from real code.]

## Where endpoints/commands are defined

[Fill in: the real folder/file convention this project uses for defining
its API surface, and how a new endpoint/command actually gets added
(verified by finding a real, existing example and reading it, not by
assuming a framework's documented convention is followed exactly).]

## The standard shape of a real endpoint/handler in this project

[Fill in: walk through one real, representative handler start to finish
— what does it check first (auth? input shape?), where does it delegate
business logic to, what does it return on success/failure. This should
be a real, quoted (or closely paraphrased with exact structure preserved)
example, not a generic REST-handler template.]

## Authentication/authorization on the API surface

[Fill in: how real endpoints in this project actually enforce who's
allowed to call them — the real mechanism, where it's implemented, and
whether it's applied consistently or varies. Cross-reference
`SECURITY_RULES.md` for the full picture.]

## Input validation convention

[Fill in: what real mechanism this project uses to validate incoming
data — a schema library, manual checks, framework-level validation — and
where that convention is defined/enforced.]

## Error response shape

[Fill in: what a real error response actually looks like in this
project — status codes used, body shape, whether it's consistent across
endpoints.]
