# Quickstart Validation: Task Management

## Prerequisites
- Python 3.12+ and `uv` installed.
- Node.js 20+ and `pnpm` installed.

## Setup
1. **Backend**:
   ```bash
   cd backend
   uv sync
   ```
2. **Frontend**:
   ```bash
   cd frontend
   pnpm install
   ```

## Validation Scenarios

### Scenario 1: Create and List Task via API
1. Start backend: `uv run fastapi dev src/api/main.py`
2. Send a POST request to `http://localhost:8000/tasks`.
3. Verify response contains `creation_date`.
4. Send a GET request to `http://localhost:8000/tasks`.
5. Verify the created task is returned.

### Scenario 2: UI Interaction
1. Start frontend: `pnpm run dev`
2. Open `http://localhost:5173`.
3. Fill the task form and submit.
4. Verify the task appears in the list.
