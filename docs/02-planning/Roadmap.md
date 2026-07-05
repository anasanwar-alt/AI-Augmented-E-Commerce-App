# Roadmap

A coarse, top-level view of milestone sequence for the whole application. This is intentionally shallow — detailed user stories and stage plans for a milestone are only written once that milestone starts (see `UserStories.md`'s "How to read this document" note). Order may shift slightly as earlier milestones surface lessons, but the overall shape should hold.

| # | Milestone | Focus | Key Capabilities | Status |
|---|---|---|---|---|
| 1 | Solution Initialization & Secure Authentication | Project scaffolding, database foundation, registration/login | Backend + frontend scaffolding, JWT auth, role-based route protection | In Progress — see `Milestone1.md` |
| 2 | Product Catalog & Category Management | Everything users and admins need around products | Browse/search/filter/view products, categories, admin CRUD for products & categories | Not Started |
| 3 | Shopping Cart & Checkout | Turning browsing into an order | Add/remove/update cart items, place an order | Not Started |
| 4 | Order Management | Post-purchase visibility for both sides | Customer order history, admin order view + status updates | Not Started |
| 5 | Hardening & Deployment | Making the MVP demo-ready | Dockerized deployment, closing gaps in automated test coverage, AI-assisted documentation pass, responsive-UI polish | Not Started |

## Why this grouping
- **Catalog + admin product/category management are one milestone**, not split across catalog and admin milestones — they share the same domain entities (`Product`, `Category`), so building customer read-paths and admin write-paths together avoids modeling the same entities twice in separate milestones.
- **Cart/Checkout is separated from Order Management** — checkout is about creating an order from a cart; order management is about what happens to it afterward (history, status, admin visibility). They're different concerns even though they sound adjacent.
- **Hardening & Deployment is last**, not continuous, because Docker/test-coverage/doc-polish are meaningfully easier to do once the full domain model exists, rather than repeatedly re-touched after every milestone.

Full functional detail per capability lives in `docs/01-requirements/FunctionalRequirements.md` and `Scope.md`; this table exists only to show the sequence.
