# Data Model: Task Management

## Entities

### Task
Represents a discrete unit of work.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `id` | UUID | Unique identifier | Mandatory |
| `description` | String | Details of the task | Min length 1 |
| `completion_date` | Date | Target date for completion | Mandatory |
| `responsible` | String | Person assigned to the task | Mandatory |
| `creation_date` | DateTime | When the task was inserted | Immutable, auto-generated |

## State Transitions
- **Created**: Initial state upon insertion.
- *(Note: In v1, we focus on creation and listing, so complex state transitions like "In Progress" or "Done" are omitted but the model is extensible).*
