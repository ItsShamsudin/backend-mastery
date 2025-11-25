from datetime import datetime, timedelta, timezone
from jose import jwt # The library we just installed

# 1. The Secret Key
# Only your server knows this. If a hacker gets this, they can forge tokens.
# In a real job, you hide this in an Environment Variable.
SECRET_KEY = "supersecretkey123" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    # Copy the data (e.g., {"sub": "ali@example.com"})
    to_encode = data.copy()
    
    # Set the expiration time (Current Time + 30 mins)
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # Add expiration to the data
    to_encode.update({"exp": expire})
    
    # Create the confusing string (The JWT)
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt