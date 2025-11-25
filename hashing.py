from passlib.context import CryptContext

# 1. Setup the Context
# This tells passlib: "Use the bcrypt algorithm to hash passwords."
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

class Hash:
    # Function to Encrypt (Hash) the password
    def bcrypt(password: str):
        return pwd_context.hash(password)

    # Function to Verify (Check) the password
    # We will use this later for Login
    def verify(plain_password, hashed_password):
        return pwd_context.verify(plain_password, hashed_password)