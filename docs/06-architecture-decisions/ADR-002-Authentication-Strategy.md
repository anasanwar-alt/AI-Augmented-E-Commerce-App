# ADR-002: JWT Authentication Strategy

## Status
Approved

## Context
We need a stateless, secure authentication mechanism suitable for a single-page application (Angular SPA) interacting with a RESTful Web API.

## Decision
We will use JSON Web Token (JWT) Bearer authentication:
1. **Token Generation:** The backend will generate a signed JWT upon successful user login. The JWT will contain standard claims (`sub`, `email`, `jti`) and custom role claims (`role`).
2. **Signature:** Tokens will be signed with a symmetric security key using the HMAC SHA-256 algorithm.
3. **Storage:** The frontend will temporarily store the token in memory/browser storage and attach it to outgoing requests via an Angular HTTP Interceptor as an `Authorization: Bearer <token>` header.
4. **Validation:** The API will validate tokens on every protected request using standard JWT middleware.

## Consequences
- **Pros:** Stateless architecture makes scaling simpler, matches industry standards for SPAs, and is easy to set up.
- **Cons:** Token revocation prior to expiration requires specialized implementations (like blacklists or refresh tokens), which are out of scope for the initial phase.
