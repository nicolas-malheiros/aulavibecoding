# API Contracts: Task Management

## Task API

### 1. Create Task
`POST /tasks`

**Request Body**:
```json
{
  "description": "Buy groceries",
  "completion_date": "2026-06-15",
  "responsible": "John Doe"
}
```

**Response (201 Created)**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "description": "Buy groceries",
  "completion_date": "2026-06-15",
  "responsible": "John Doe",
  "creation_date": "2026-06-08T10:00:00Z"
}
```

### 2. List Tasks
`GET /tasks`

**Response (200 OK)**:
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "description": "Buy groceries",
    "completion_date": "2026-06-15",
    "responsible": "John Doe",
    "creation_date": "2026-06-08T10:00:00Z"
  }
]
```
