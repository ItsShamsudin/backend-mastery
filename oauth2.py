from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session
import token_logic  # Import your token creator
import database, models

# 1. Define the Scheme
# This tells FastAPI: "Look for the token in the Authorization header: Bearer <token>"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# 2. The Guard Function
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode the Token
        payload = jwt.decode(token, token_logic.SECRET_KEY, algorithms=[token_logic.ALGORITHM])
        email: str = payload.get("sub")
        
        if email is None:
            raise credentials_exception
            
    except JWTError:
        raise credentials_exception
    
    # Find the User in the DB
    user = db.query(models.User).filter(models.User.email == email).first()
    
    if user is None:
        raise credentials_exception
        
    return user