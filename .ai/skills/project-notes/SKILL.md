---
name: project-notes
description: Format and rules for .ai/notes.md, the project memory file. Use when creating or updating project notes.
note: How the AI keeps .ai/notes.md - where every page, component, API and model is and what it connects to.
keywords: [notes.md, project notes, .ai folder, document the project, project memory]
enabled: true
always: false
---
# Project notes (.ai/notes.md)

.ai/notes.md is the project's memory. Future tasks read it first, so they find the right files without searching.
You write it. The user's own files in .ai/ are instructions: follow them, do not edit them unless asked.

## When to update
In the SAME task, right after you:
- add, move, rename or delete a page/screen, component, hook, API route, model/table, service, store, util
- add a dependency, environment variable, script or important config
- make a decision the next task must know (for example "prices are stored in cents")
If the file does not exist, create it with the template below. Fill only the sections that apply.

## Template
# Project notes
Short description of the project (1-2 lines). Stack: e.g. Next.js 15, TypeScript, Tailwind, Prisma.

## Run and test
- Dev: npm run dev
- Test: npm test
- Check: npm run lint, npx tsc --noEmit

## Pages / screens
- Cart page (/cart): src/app/cart/page.tsx
  - uses: src/components/CartList.tsx, src/hooks/useCart.ts
  - data: GET /api/cart -> src/app/api/cart/route.ts

## Components
- CartList: src/components/CartList.tsx - list of cart items; used by: src/app/cart/page.tsx

## Hooks / state
- useCart: src/hooks/useCart.ts - cart state (Zustand store src/store/cart.ts)

## API / server
- GET/POST /api/cart: src/app/api/cart/route.ts -> service src/server/cart.ts -> table cart_items

## Data models
- CartItem (prisma/schema.prisma): id, productId, quantity, priceCents

## Config and environment
- STRIPE_SECRET_KEY in .env (see .env.example)

## Decisions
- Money is stored as integer cents.

## Rules for entries
- One line per item: "Name: exact/path/file.ext - what it is". Sub-lines for "uses", "used by", "data".
- Exact paths relative to the project root, copied from the real files. Check with glob if unsure.
- Short. No code blocks, no long explanations.
- Update, do not duplicate: edit the existing entry when something changes; remove entries of deleted files.
- Never write passwords, tokens or keys.
