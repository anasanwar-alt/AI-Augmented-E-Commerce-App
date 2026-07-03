# Milestone 1: Solution Initialization & Secure Authentication

This document outlines the scope, deliverables, and acceptance criteria for Milestone 1.

## Scope & Objective
Establish the technical foundation of both backend and frontend applications, set up the SQL Server database schema, and implement core user authentication (registration and login) using JWT tokens.

## Deliverables

### 1. Project Scaffolding
- **Backend:** Setup of ASP.NET Core 8.0/9.0 Clean Architecture solution with four projects:
  - `Domain`
  - `Application`
  - `Infrastructure`
  - `Api`
- **Frontend:** Scaffolding of a new Angular 17/18 app with Core, Shared, and Feature structures.

### 2. Database Integration
- Configure Entity Framework Core with SQL Server.
- Create migration schemas for `Users` and `Roles` tables.
- Seed default roles (`Customer`, `Administrator`) and a default Admin user.

### 3. Authentication & Authorization API
- Implement `POST /api/auth/register` (Customer registration).
- Implement `POST /api/auth/login` (Authentication yielding JWT).
- Setup JWT authentication middleware in Web API.

### 4. SPA Authentication UI
- Design clean login and registration components in Angular.
- Implement an authentication service and interceptor to inject JWT tokens into outbound requests.
- Protect routes with Angular Guards.

## Acceptance Criteria
- Code compilation contains zero errors on both backend and frontend.
- API endpoints are testable via Swagger.
- Integration tests confirm that protected routes reject unauthorized requests.
