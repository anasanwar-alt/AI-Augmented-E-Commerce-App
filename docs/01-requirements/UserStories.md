# User Stories - Authentication & Registration

## US-1: Customer Registration
**As a** new customer,  
**I want to** register an account by providing my email, password, first name, and last name,  
**So that** I can login, browse items, save carts, and place orders.

### Acceptance Criteria
1. The email must be a valid format and unique within the system.
2. The password must be at least 8 characters long, containing at least one uppercase letter, one lowercase letter, one number, and one special character.
3. Upon successful registration, the user is assigned the `Customer` role by default.
4. An appropriate success message is displayed, and the user is redirected to the Login page.
5. Password must be securely hashed on the backend using BCrypt or Argon2 (or ASP.NET Core Identity's default PBKDF2 with SHA-256).

---

## US-2: User Login
**As a** registered customer or administrator,  
**I want to** authenticate using my email and password,  
**So that** I can access role-specific functionality.

### Acceptance Criteria
1. Providing correct credentials returns a JSON Web Token (JWT) containing user identity and role claims.
2. Providing incorrect credentials returns a clear, secure error message (e.g., "Invalid email or password").
3. The JWT token has a configured expiration time (e.g., 1 hour).
4. The client app stores the token securely (e.g., memory or LocalStorage/sessionStorage) and attaches it to subsequent API requests.

---

## US-3: Route & Resource Protection
**As a** system owner,  
**I want to** restrict access to API endpoints and frontend views based on user roles,  
**So that** customers cannot access administrative endpoints and unauthenticated users cannot access checkouts.

### Acceptance Criteria
1. Frontend guards prevent access to `/admin/*` routes for users without the `Administrator` role.
2. Frontend guards prevent access to `/checkout` or `/orders` for unauthenticated guests.
3. Backend endpoints enforce role checks (`[Authorize(Roles = "Administrator")]` or `[Authorize(Roles = "Customer")]`).
4. Requests without valid JWTs return HTTP 401 Unauthorized or HTTP 403 Forbidden.
