# Research: Task Management

## Decisions & Rationale

### 1. Backend Infrastructure (FastAPI + uv + SQLite)
- **Decision**: Use `uv` for lightning-fast package management and `SQLModel` for ORM.
- **Rationale**: `uv` significantly reduces setup time. `SQLModel` (from the creator of FastAPI) provides excellent Pydantic integration, making it ideal for DDD entities that need to be serialized.
- **Alternatives Considered**: Standard `pip` (slower), raw `SQLAlchemy` (more verbose).

### 2. Frontend Infrastructure (React + pnpm + MUI)
- **Decision**: Use `pnpm` for disk-efficient package management and Vite for build tooling.
- **Rationale**: `pnpm` avoids redundant package copies. MUI provides high-quality accessible components out of the box.
- **Alternatives Considered**: `npm`/`yarn` (less efficient), Tailwind (rejected per general preference for MUI in this project).

### 3. Hexagonal Architecture Mapping
- **Decision**: 
    - **Domain**: Pure Python classes (or SQLModel without DB deps) in `backend/src/domain`.
    - **Application**: Protocols/Interfaces (Ports) and Use Cases in `backend/src/application`.
    - **Infrastructure**: SQLAlchemy implementations (Adapters) in `backend/src/infrastructure`.
- **Rationale**: Ensures the business logic is independent of SQLite or FastAPI specifics.

## Best Practices
- **SQLite**: Use WAL mode for better concurrency.
- **DDD**: Domain entities should handle their own validation (e.g., using Pydantic).
- **Frontend**: Component composition for MUI elements to keep UI code DRY.
