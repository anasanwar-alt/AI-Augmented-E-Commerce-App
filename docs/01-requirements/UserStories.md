# User Stories

## How to read this document

- Stories are grouped by **epic** (e.g., Authentication & Registration). Epics are added as the project reaches the milestone that covers them — this file is not written far ahead of implementation.
- Each story carries a numeric epic ID with a layer suffix: `a` = backend, `b` = frontend (e.g., `US-1a`, `US-1b`). This is a deliberate split: the API and UI for a capability are independently testable and independently deliverable, with a clear ownership boundary between them, so each one is reviewable as its own small, self-contained change.
- **Dependencies** name the story (or ADR) that must exist first. They define build order across stages.
- **Status** tracks progress: `Not Started`, `In Progress`, or `Done`. A story is only marked `Done` once its stage has been verified and merged (see `docs/02-planning/Milestone1.md` for the stage/branching workflow).
- Acceptance criteria are written to be directly testable — each one should be checkable by reading code, running the app, or running a test, without guesswork.

---

## Epic: Authentication & Registration

Covers: account registration, login, and role-based access protection (Functional Requirements: Customer #1–2, Administrator #1, System #1–2).

### US-1a: Registration API Endpoint (Backend)
**Status:** Not Started
**As a** client application (the Angular SPA),
**I want** a `POST /api/auth/register` endpoint that validates and creates a new Customer account,
**So that** new users can be registered securely from the frontend.

**Dependencies:** Users/Roles schema and seeded `Customer` role must exist (Milestone 1 scaffolding).

**Acceptance Criteria**
1. Endpoint accepts a JSON body: `{ email, password, firstName, lastName }`.
2. Email must be a valid format and unique, case-insensitive, among existing users; a duplicate returns `409 Conflict` with message `"Email already registered."`.
3. Password must be at least 8 characters and include an uppercase letter, a lowercase letter, a digit, and a special character; violations return `400 Bad Request` with field-level error details.
4. First name and last name are required, 1–100 characters; violations return `400 Bad Request`.
5. Password is hashed before persistence using ASP.NET Core Identity's default hasher (PBKDF2-HMAC-SHA256); the plaintext password is never persisted or logged.
6. The new user is assigned the `Customer` role by default; no client-supplied role field is accepted or honored.
7. On success, returns `201 Created` with a minimal DTO (`id`, `email`, `firstName`, `lastName`) — never the password or its hash.
8. Unhandled server errors return `500` with a generic message; no stack traces or internal details are leaked to the client.

---

### US-1b: Registration UI (Frontend)
**Status:** Not Started
**As a** new visitor,
**I want** a registration form where I can enter my email, password, and name,
**So that** I can create an account without leaving the browser.

**Dependencies:** US-1a (a real endpoint to call; a mocked contract may substitute temporarily).

**Acceptance Criteria**
1. Form fields: email, password, confirm password, first name, last name — all required.
2. Client-side validation mirrors the backend rules (email format, password complexity, matching confirm-password) with inline error messages shown before submit.
3. Submit calls `POST /api/auth/register`; the submit button is disabled and shows a loading state while the request is pending.
4. On `201 Created`, a success message is shown and the user is redirected to `/login`.
5. On `409 Conflict`, an inline error appears on the email field: `"This email is already registered."`.
6. On `400 Bad Request`, field-level errors from the API response are mapped onto the corresponding form fields.
7. On a network error or `500`, a non-blocking generic error banner is shown (`"Something went wrong, please try again."`).

---

### US-2a: Login API Endpoint (Backend)
**Status:** Not Started
**As a** client application,
**I want** a `POST /api/auth/login` endpoint that authenticates a user and issues a JWT,
**So that** the SPA can access role-protected resources on the user's behalf.

**Dependencies:** US-1a (a user must be able to register before logging in); ADR-002 (JWT strategy).

**Acceptance Criteria**
1. Endpoint accepts `{ email, password }`.
2. Valid credentials return `200 OK` with `{ token, expiresAt, user: { id, email, firstName, lastName, role } }`.
3. The JWT contains `sub` (user id), `email`, and `role` claims, signed with HMAC SHA-256 using a secret read from configuration (never hardcoded in source).
4. Token expiration is configurable via `appsettings` (default: 60 minutes).
5. Invalid email or password returns `401 Unauthorized` with a single generic message (`"Invalid email or password"`) that does not reveal which field was wrong.
6. The endpoint allows anonymous access (no auth required to call it).

**Notes:** Login rate-limiting / account lockout is explicitly deferred — not required for this milestone.

---

### US-2b: Login UI (Frontend)
**Status:** Not Started
**As a** registered user,
**I want** a login form where I enter my email and password,
**So that** I can access my account and role-specific features.

**Dependencies:** US-2a; ADR-002 (token storage decision must be finalized before implementing storage).

**Acceptance Criteria**
1. Form fields: email, password — both required, basic format validation before submit.
2. Submit calls `POST /api/auth/login`; the button is disabled and shows a loading state while pending.
3. On `200 OK`, the JWT is stored per the ADR-002 storage decision, and the user is redirected to the homepage (or the originally requested protected route, if any).
4. On `401 Unauthorized`, a single generic inline error is shown (`"Invalid email or password"`) — it must not indicate whether the email exists.
5. On a network error or `500`, a generic error banner is shown.
6. An HTTP interceptor attaches `Authorization: Bearer <token>` to all outgoing API requests once the user is logged in.

---

### US-3a: Backend Route & Resource Protection
**Status:** Not Started
**As a** system owner,
**I want** API endpoints to enforce role-based authorization,
**So that** customers cannot invoke administrative operations and anonymous users cannot access protected resources.

**Dependencies:** US-2a (JWT issuance must exist before it can be validated).

**Acceptance Criteria**
1. Endpoints intended only for administrators are decorated with `[Authorize(Roles = "Administrator")]`.
2. Endpoints intended for authenticated customers are decorated with `[Authorize(Roles = "Customer")]` or `[Authorize]` as appropriate.
3. Requests without a valid, well-formed JWT return `401 Unauthorized`.
4. Requests with a valid JWT but an insufficient role return `403 Forbidden`.
5. Public endpoints (registration, login, product browsing) remain accessible without a token.
6. The role claim is read only from the validated JWT — never trusted from a request body or custom header.

---

### US-3b: Frontend Route Guards
**Status:** Not Started
**As a** system owner,
**I want** the Angular app to prevent unauthenticated or under-privileged users from navigating to protected views,
**So that** the UI never exposes screens the user can't actually use.

**Dependencies:** US-2b (auth service and token storage must exist); US-3a (backend enforcement must exist so the guard isn't the only line of defense).

**Acceptance Criteria**
1. An `authGuard` blocks navigation to `/checkout` and `/orders` for unauthenticated users, redirecting to `/login` and preserving the original target URL for post-login redirect.
2. An `adminGuard` blocks navigation to `/admin/**` for any user without the `Administrator` role, redirecting to the homepage.
3. Guards read auth/role state from the auth service (derived from the stored JWT), not from transient UI state.
4. A logged-out or under-privileged user attempting a protected route never sees a flash of protected content before the redirect occurs.
