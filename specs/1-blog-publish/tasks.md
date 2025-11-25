```markdown
---
description: "Task list for implementing P1: Create & Publish Post"
---

# Tasks: Blog Publish (P1)

**Input**: `spec.md`, `plan.md`

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Initialize project structure and repo layout (`src/`, `tests/`, `data/`).
- [ ] T002 Add basic dev scripts: `start`, `test`, `export`, `import`.
- [ ] T003 [P] Create a small local data folder `data/` and a storage adapter interface in `src/services/storage`.

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T010 Implement `Post` model in `src/models/post.*` with attributes defined in spec.
- [ ] T011 Implement storage adapter with CRUD operations for posts (`src/services/storage/*`).
- [ ] T012 Implement slug generation service (`src/services/slug.*`) and test collision behavior.
- [ ] T013 Implement authentication scaffold (`src/services/auth.*`) with simple password-based accounts and role checks.
- [ ] T014 Add integration test harness scaffolding (`tests/integration/__init__.py` or equivalent).

## Phase 3: User Story 1 - Create & Publish (Priority: P1) 🎯 MVP

**Goal**: Admin authors can create posts, save drafts, publish to public site, and view them.

### Tests (write first)

- [ ] T020 [P] Add integration test `tests/integration/test_publish_flow.*` that covers: create draft → publish → public render.
- [ ] T021 Unit tests for `slug` and `storage` behaviors.

### Implementation Tasks

- [ ] T030 [US1] Implement admin create/edit endpoints or CLI command `create-post` (`src/admin/*` or `src/cli/*`).
- [ ] T031 [US1] Implement publish endpoint/command that performs atomic publish (set status and published_at).
- [ ] T032 [US1] Implement public renderer to serve published posts at stable URLs (`/posts/:slug`).
- [ ] T033 [US1] Implement media handling placeholder (store media references) and limit enforcement.
- [ ] T034 [US1] Add logging and error handling for publish/unpublish operations.

## Phase 4: Export/Import (P1 supporting)

- [ ] T040 [US1] Implement export command/endpoint that generates a portable package for posts (JSON + media references) in `src/services/export.*`.
- [ ] T041 [US1] Implement import command/endpoint to restore exported posts (detect duplicates by slug or id).

## Phase 5: Polish & Delivery

- [ ] T050 Update `quickstart.md` with basic admin usage, export/import steps, and backup notes.
- [ ] T051 Run integration tests, fix any failures.
- [ ] T052 Add basic CI job to run tests (optional for MVP but recommended).

## Dependencies & Execution Order

- Foundation tasks (T010-T014) must complete before US1 implementation (T030-T034).
- Tests (T020-T021) should be authored before implementation to enable test-first development.

## Notes

- Keep tasks small and focused. Each task should include exact file paths when implemented.
- If UI work grows beyond minimal server-rendered pages, create a new task group for a small SPA.

``` 