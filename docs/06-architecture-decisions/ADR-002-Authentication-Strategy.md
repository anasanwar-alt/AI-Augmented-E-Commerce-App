# ADR-002: JWT Authentication Strategy

## Status
Approved

## Context
We need a stateless, secure authentication mechanism for an Angular SPA calling a RESTful ASP.NET Core Web API. Token storage on the client is a common source of real-world vulnerabilities (XSS-based token theft), so this needs a concrete, unambiguous decision rather than a vague "store it securely" — for both implementation consistency and security review.

## Decision
1. **Token generation:** The backend generates a signed JWT on successful login (US-2a). Claims: `sub` (user id), `email`, `role`.
2. **Signature:** HMAC SHA-256, using a symmetric key read from configuration (`appsettings`/environment) — never hardcoded in source.
3. **Storage:** The frontend stores the token **in memory only**, as a private field in an Angular `AuthService` (e.g., a `BehaviorSubject` or plain field, not `localStorage`/`sessionStorage`). It is never written to any persistent browser storage.
4. **Transport:** An Angular `HttpInterceptor` attaches `Authorization: Bearer <token>` to outgoing API requests once the user is authenticated.
5. **Validation:** The API validates the token on every protected request via standard JWT bearer middleware (see ADR for role enforcement in `US-3a`).

### Alternatives Considered
- **`localStorage`:** Simplest, persists across page reloads, and is what most tutorials default to. Rejected as the default because it is readable by any injected script (XSS) — accepting that risk by default isn't warranted when an equally simple alternative (in-memory) avoids it.
- **`httpOnly` cookie + CSRF token:** The strongest option against XSS, but requires backend cookie issuance, `SameSite`/CORS-with-credentials configuration, and CSRF token handling. That is meaningfully more scope than this milestone budgets for. Revisit if this project ever moves past demo/MVP scope.

**Accepted trade-off:** because the token lives only in memory, a hard page refresh logs the user out. This is an intentional, accepted limitation for this milestone — persisting a session across reloads would require a refresh-token flow or `httpOnly` cookies, both explicitly out of scope for now.

## Consequences
- **Pros:** Stateless, scales simply, matches SPA industry norms, and is not vulnerable to XSS-based token theft the way `localStorage` is.
- **Cons:** No session persistence across a page reload (accepted trade-off above). Token revocation before expiration still requires a future mechanism (e.g., a blacklist or refresh-token rotation) if ever needed — out of scope for the initial phase.
