from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
from .schemas import UserCreate, UserResponse, UserUpdate, RolePermissions

router = APIRouter(prefix="/users", tags=["Users & Roles"])

# In-memory storage for users
users_db = {
    "USR-0001": {
        "id": "USR-0001",
        "username": "admin",
        "email": "admin@example.com",
        "full_name": "System Administrator",
        "role": "admin",
        "department": "IT",
        "is_active": True,
        "created_at": datetime.now(),
        "updated_at": None
    }
}
user_counter = 1

# Role permissions configuration
roles_permissions = {
    "admin": {
        "role": "admin",
        "permissions": ["create", "read", "update", "delete", "approve", "manage_users", "manage_workflows"],
        "description": "Full system access"
    },
    "manager": {
        "role": "manager",
        "permissions": ["create", "read", "update", "approve"],
        "description": "Can approve requests and manage team submissions"
    },
    "director": {
        "role": "director",
        "permissions": ["read", "approve"],
        "description": "Can approve high-level requests"
    },
    "user": {
        "role": "user",
        "permissions": ["create", "read"],
        "description": "Can create and view own requests"
    }
}


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate):
    """Create a new user"""
    global user_counter
    
    # Check if username already exists
    for existing_user in users_db.values():
        if existing_user["username"] == user.username:
            raise HTTPException(status_code=400, detail="Username already exists")
    
    user_counter += 1
    user_id = f"USR-{user_counter:04d}"
    
    user_data = {
        "id": user_id,
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role,
        "department": user.department,
        "is_active": True,
        "created_at": datetime.now(),
        "updated_at": None
    }
    
    users_db[user_id] = user_data
    return user_data


@router.get("/", response_model=List[UserResponse])
async def get_all_users(role: str = None, department: str = None, is_active: bool = None):
    """Get all users with optional filtering"""
    results = list(users_db.values())
    
    if role:
        results = [u for u in results if u["role"] == role]
    if department:
        results = [u for u in results if u["department"] == department]
    if is_active is not None:
        results = [u for u in results if u["is_active"] == is_active]
    
    return results


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    """Get a specific user by ID"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, update: UserUpdate):
    """Update a user's information"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    user = users_db[user_id]
    
    if update.email is not None:
        user["email"] = update.email
    if update.full_name is not None:
        user["full_name"] = update.full_name
    if update.role is not None:
        user["role"] = update.role
    if update.department is not None:
        user["department"] = update.department
    if update.is_active is not None:
        user["is_active"] = update.is_active
    
    user["updated_at"] = datetime.now()
    
    return user


@router.delete("/{user_id}")
async def delete_user(user_id: str):
    """Delete a user"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    del users_db[user_id]
    return {"message": f"User {user_id} deleted successfully"}


@router.get("/roles/permissions", response_model=List[RolePermissions])
async def get_all_roles():
    """Get all available roles and their permissions"""
    return list(roles_permissions.values())


@router.get("/roles/{role}/permissions", response_model=RolePermissions)
async def get_role_permissions(role: str):
    """Get permissions for a specific role"""
    if role not in roles_permissions:
        raise HTTPException(status_code=404, detail="Role not found")
    return roles_permissions[role]


@router.post("/{user_id}/activate")
async def activate_user(user_id: str):
    """Activate a user account"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    users_db[user_id]["is_active"] = True
    users_db[user_id]["updated_at"] = datetime.now()
    
    return {"message": "User activated", "user": users_db[user_id]}


@router.post("/{user_id}/deactivate")
async def deactivate_user(user_id: str):
    """Deactivate a user account"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    users_db[user_id]["is_active"] = False
    users_db[user_id]["updated_at"] = datetime.now()
    
    return {"message": "User deactivated", "user": users_db[user_id]}
