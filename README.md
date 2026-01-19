# n678n Platform

A microservices-based FastAPI platform with separate services for Approval Management and Configuration.

## Architecture

This project follows a **microservices architecture** with independent services:

```
n678n-platform/
├── shared/                    # Shared utilities and models
│   ├── base_models.py        # Common Pydantic models
│   └── database.py           # Database connection setup
├── approval_service/          # Approval Service (Port 8001)
│   ├── main.py
│   └── modules/
│       ├── requests/         # Approval request management
│       └── history/          # Audit logs and history
├── config_service/            # Configuration Service (Port 8002)
│   ├── main.py
│   └── modules/
│       ├── workflows/        # Approval workflow definitions
│       └── users/            # User roles and permissions
├── pyproject.toml
├── .env                      # Environment configuration
└── README.md
```

## Services Overview

### 1. Approval Service (Port 8001)

Manages approval requests and maintains audit history.

**Modules:**
- **Requests** - CRUD operations for approval requests, approve/reject actions
- **History** - Audit logs and activity tracking

**Key Endpoints:**
- `POST /requests/` - Create approval request
- `GET /requests/` - List all requests (with filters)
- `GET /requests/{id}` - Get specific request
- `PATCH /requests/{id}` - Update request
- `POST /requests/{id}/approve` - Approve request
- `POST /requests/{id}/reject` - Reject request
- `GET /history/` - Get all audit logs
- `GET /history/{approval_id}` - Get request history
- `GET /history/user/{user_id}` - Get user activity

### 2. Configuration Service (Port 8002)

Manages workflows, user roles, and permissions.

**Modules:**
- **Workflows** - Define multi-step approval processes
- **Users** - User management and role-based permissions

**Key Endpoints:**
- `POST /workflows/` - Create workflow
- `GET /workflows/` - List workflows
- `PUT /workflows/{id}` - Update workflow
- `POST /workflows/{id}/activate` - Activate workflow
- `POST /workflows/{id}/deactivate` - Deactivate workflow
- `POST /users/` - Create user
- `GET /users/` - List users (with filters)
- `PUT /users/{id}` - Update user
- `GET /roles/permissions` - Get all role permissions
- `POST /users/{id}/activate` - Activate user account

## Setup

### Prerequisites
- Python 3.14 or higher
- uv (recommended) or pip

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd n678n-fastapi
```

2. Install dependencies:
```bash
uv sync
```

Or using pip:
```bash
pip install -e .
```

3. Configure environment (optional):
```bash
# Edit .env file to customize ports and settings
nano .env
```

## Running the Services

### Option 1: Run Individual Services

**Approval Service (Terminal 1):**
```bash
uvicorn approval_service.main:app --reload --port 8001
```

**Configuration Service (Terminal 2):**
```bash
uvicorn config_service.main:app --reload --port 8002
```

### Option 2: Using uv

```bash
# Approval Service
uv run uvicorn approval_service.main:app --reload --port 8001

# Configuration Service
uv run uvicorn config_service.main:app --reload --port 8002
```

### Access Points

**Approval Service:**
- Base URL: http://127.0.0.1:8001
- API Docs: http://127.0.0.1:8001/docs
- ReDoc: http://127.0.0.1:8001/redoc

**Configuration Service:**
- Base URL: http://127.0.0.1:8002
- API Docs: http://127.0.0.1:8002/docs
- ReDoc: http://127.0.0.1:8002/redoc

## Usage Examples

### Approval Service Examples

**Create an approval request:**
```bash
curl -X POST "http://127.0.0.1:8001/requests/" \
  -H "Content-Type: application/json" \
  -d '{
    "requester": "john.doe",
    "description": "Purchase new development laptop",
    "amount": 2500.00,
    "priority": "high"
  }'
```

**Get all pending approvals:**
```bash
curl "http://127.0.0.1:8001/requests/?status=pending"
```

**Approve a request:**
```bash
curl -X POST "http://127.0.0.1:8001/requests/APR-0001/approve?approver=manager.smith"
```

**View request history:**
```bash
curl "http://127.0.0.1:8001/history/APR-0001"
```

### Configuration Service Examples

**Create a workflow:**
```bash
curl -X POST "http://127.0.0.1:8002/workflows/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "High-Value Purchase Approval",
    "description": "Workflow for purchases over $5000",
    "steps": [
      {
        "step_number": 1,
        "name": "Manager Review",
        "approver_role": "manager",
        "required": true,
        "timeout_hours": 24
      },
      {
        "step_number": 2,
        "name": "Director Approval",
        "approver_role": "director",
        "required": true,
        "timeout_hours": 48
      },
      {
        "step_number": 3,
        "name": "CFO Final Approval",
        "approver_role": "admin",
        "required": true,
        "timeout_hours": 72
      }
    ],
    "is_active": true
  }'
```

**Create a user:**
```bash
curl -X POST "http://127.0.0.1:8002/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "jane.smith",
    "email": "jane.smith@example.com",
    "full_name": "Jane Smith",
    "role": "manager",
    "department": "Engineering"
  }'
```

**Get role permissions:**
```bash
curl "http://127.0.0.1:8002/users/roles/permissions"
```

**Filter users by role:**
```bash
curl "http://127.0.0.1:8002/users/?role=manager&is_active=true"
```

## Development

### Adding New Modules

To add a new module to a service:

1. Create a new folder in the service's `modules/` directory
2. Add `__init__.py`, `routes.py`, and `schemas.py`
3. Import the router in the service's `main.py`

Example:
```python
# In approval_service/main.py
from approval_service.modules.new_module import router as new_router
app.include_router(new_router)
```

### Project Structure Benefits

- **Separation of Concerns**: Each service handles its own domain
- **Independent Scaling**: Services can be scaled independently
- **Modular Development**: Easy to add new features within modules
- **Clear Boundaries**: Well-defined interfaces between services
- **Shared Code**: Common utilities in the `shared/` folder

## Testing

Use the interactive Swagger UI for each service:
- Approval Service: http://127.0.0.1:8001/docs
- Configuration Service: http://127.0.0.1:8002/docs

## Future Enhancements

- Add database integration (PostgreSQL/MongoDB)
- Implement authentication and authorization
- Add service-to-service communication
- Implement event-driven architecture
- Add Docker containerization
- Set up API Gateway
- Add comprehensive test suite
