<!--
Sync Impact Report:
- Version change: v1.2.0 -> v1.3.0
- List of modified principles:
  - Technological Requirements: Added 'uv' for Python and 'pnpm' for Node.js package management.
- Added sections: None
- Removed sections: None
- Templates requiring updates:
  - .specify/templates/plan-template.md (✅ updated)
- Follow-up TODOs: None
-->

# aulavibecoding Constitution

## Core Principles

### I. Tech Stack (React + MUI + FastAPI)
The project MUST use React with Material UI (MUI) for the frontend and FastAPI for the backend.
Rationale: Ensures a modern, consistent, and performant user interface with a fast and typed backend.

### II. Architecture & Structure (Monolithic DDD + Hexagonal)
The project MUST be organized as a monolith. The backend code MUST reside in the `backend/` directory and the frontend code in the `frontend/` directory. It MUST follow Domain-Driven Design (DDD) and Hexagonal Architecture principles. Business logic must be decoupled from external concerns like databases, APIs, or UI frameworks.
Rationale: Simplifies deployment and management as a single unit while maintaining a clear separation of concerns and architectural integrity.

### III. Ubiquitous Language
Every time the domain model or instructions are updated, the Ubiquitous Language MUST be reviewed and updated. This language MUST be consistent across the codebase, tests, and documentation.
Rationale: Eliminates ambiguity between technical and business stakeholders and ensures code reflects the domain.

### IV. Testing Discipline (Utility Tests)
Utility tests MUST always be performed. Every utility function, helper, or cross-cutting concern MUST have dedicated unit tests to ensure correctness and prevent regressions.
Rationale: Ensures the reliability of fundamental building blocks that support the main business logic.

### V. Continuous Validation
All implementation plans, specifications, and tasks must be validated against the principles defined in this constitution.
Rationale: Maintains architectural integrity throughout the development lifecycle.

## Technological Requirements
- **Frontend**: React (TypeScript), Material UI (MUI) in `/frontend`.
- **Backend**: FastAPI (Python), Pydantic for data validation in `/backend`.
- **Database**: SQLite (Mandatory).
- **Package Management**: `uv` for Python (Backend), `pnpm` for Node.js (Frontend).
- **Architecture**: Domain-Driven Design (DDD), Hexagonal (Ports & Adapters).
- **Testing**: Pytest (Backend), Vitest/Jest (Frontend).

## Development Workflow
1. **Research & Strategy**: Always start by understanding the domain and mapping it to the hexagonal architecture.
2. **Ubiquitous Language Update**: Update the domain terminology before starting any implementation.
3. **Test-First (Utility)**: Implement utility tests before or alongside core logic.
4. **Validation**: Every step must be verified against this constitution.

## Governance
This constitution supersedes all other practices within the project. Amendments require a version bump following semantic versioning. All Pull Requests and implementation plans must be reviewed for compliance with these principles.

**Version**: 1.3.0 | **Ratified**: 2026-06-08 | **Last Amended**: 2026-06-08
