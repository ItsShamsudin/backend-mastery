
from pydantic import BaseModel
from typing import List, Optional

# --- USER SCHEMAS ---
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str  # We only ask for password when creating

class UserResponse(UserBase):
    id: int
    # We DO NOT return the password here! Security!
    
    class Config:
        from_attributes = True

# --- COURSE SCHEMAS ---
# (Keep your existing Course schemas below here)

# 1. The Base Schema (Shared properties)
class CourseBase(BaseModel):
    title: str
    instructor: str
    price: int
    is_published: bool = False

# 2. The Create Schema (What the user sends us)
# It inherits from CourseBase, so it has the same fields.
class CourseCreate(CourseBase):
    pass 

# 3. The Response Schema (What we send back to the user)
class CourseResponse(CourseBase):
    id: int  # The DB has an ID, but the User input didn't. We add it here.

    # This simple line allows Pydantic to read data 
    # from a standard Python Class (like our SQLAlchemy model).
    class Config:
        from_attributes = True