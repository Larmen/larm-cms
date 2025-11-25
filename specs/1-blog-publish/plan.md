```markdown
# Implementation Plan: Blog Publish (P1)

**Branch**: `1-blog-publish` | **Date**: 2025-11-25 | **Spec**: `spec.md`
**Input**: Feature specification from `/specs/1-blog-publish/spec.md`

## Summary

Deliver a minimal, reliable implementation of the P1 user story: an admin interface (web UI or CLI) where authenticated Authors can create posts, save drafts, and publish them to a public site with stable URLs (slugs). The MVP focuses on correctness, portability (export/import), and a tiny operational surface.

## Technical Context (MVP choices)

- **Project Type**: Single project serving admin and public endpoints (or static renderer for public pages).
- **Storage**: Lightweight file-backed store or a small transactional database—keep content portable and easy to export.
- **Authentication**: Simple password-based accounts for Authors and Admins for MVP.
- **UI**: Minimal HTML admin pages (server-rendered) or a tiny SPA; CLI can be provided as an alternative for authors who prefer terminal workflows.
- **Testing**: Acceptance/integration tests for create/publish/unpublish and export/import flows.
- **Target Platform**: Linux-friendly server (development and deployment should run locally via small launch script).

## Constitution Check

This plan follows the project constitution: content-first, minimal API surface, test-before-ship, and required integration tests for publish/restore.

## Project Structure

Single-project layout (recommended):

```
src/
├── admin/             # admin UI handlers/templates or small SPA
├── public/            # public renderer / templates
├── models/            # Post, User, ExportPackage models
├── services/          # storage, export/import, auth, slug generator
└── cli/               # optional CLI for authoring and export/import

tests/
├── integration/       # create/publish/export/import flows
└── unit/              # model and service unit tests

data/                  # file-backed store or local DB files
``` 

**Structure Decision**: Single-project for rapid iteration and easy deployment.

## Minimal Implementation Steps (high level)

1. Implement storage layer with basic CRUD for posts and simple transactions (atomic publish/unpublish).
2. Implement `Post` model and slug generation.
3. Implement auth (Author/Admin) and session handling for admin actions.
4. Build admin endpoints/UI for create/edit/draft/publish/unpublish/delete.
5. Build public renderer or static page generator for published posts.
6. Implement export/import CLI or endpoints.
7. Add integration tests that exercise create→publish→public render and export→delete→import→restore.

## Complexity Tracking

This plan targets minimal complexity. If storage, media hosting, or heavy UI requirements arise, revisit scope and add a plan iteration.

## Performance & Constraints

- Optimize for correctness and observable publishing behavior over throughput.
- Media upload size limits and request timeouts should be enforced by configuration.

## Deliverables for P1 (MVP)

- Storage service with CRUD and atomic publish operation
- Auth with Author/Admin roles
- Admin UI or CLI to create/edit/publish/unpublish/delete posts
- Public rendering for published posts (server-side or static files)
- Export/import mechanism for posts
- Integration tests for main flows

``` 