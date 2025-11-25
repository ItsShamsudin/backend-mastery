from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List 
from hashing import Hash
from sqlalchemy.exc import IntegrityError # <--- NEW IMPORT
from fastapi.security import OAuth2PasswordRequestForm
import token_logic
from hashing import Hash
import oauth2

# Import our local files
import models
import schemas
from database import engine, SessionLocal

# 1. Create the Database Tables
models.Base.metadata.create_all(bind=engine)

# 2. Initialize the App
### THIS WAS MISSING ###
app = FastAPI()
########################

# 3. Dependency Injection (The Database Helper)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- POST: Create a Course ---
# We add 'user_id' as a parameter to the function
# We removed the manual 'user_id' from the URL. 
# We now get the user AUTOMATICALLY from the Token!
@app.post("/courses/", response_model=schemas.CourseResponse)
def create_course(
    course: schemas.CourseCreate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user) # <--- THE LOCK
):
    new_course = models.Course(
        title=course.title,
        instructor=course.instructor,
        price=course.price,
        is_published=course.is_published,
        user_id=current_user.id  # <--- We use the ID from the token
    )
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course
@app.get("/courses/", response_model=List[schemas.CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return db.query(models.Course).all()

# --- GET: Read ONE Course ---
@app.get("/courses/{course_id}", response_model=schemas.CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

# --- DELETE: Delete a Course ---
@app.delete("/courses/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    course_query = db.query(models.Course).filter(models.Course.id == course_id)
    
    if not course_query.first():
        raise HTTPException(status_code=404, detail="Course not found")
    
    course_query.delete(synchronize_session=False)
    db.commit()
    return {"message": f"Course {course_id} deleted successfully"}

# --- PUT: Update a Course ---
@app.put("/courses/{course_id}")
def update_course(course_id: int, course_update: schemas.CourseCreate, db: Session = Depends(get_db)):
    course_query = db.query(models.Course).filter(models.Course.id == course_id)
    course = course_query.first()
    
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    course_query.update(course_update.model_dump(), synchronize_session=False)
    db.commit()
    return {"message": "Course updated successfully"}
# Add this import
import schemas


@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        new_user = models.User(
            name=user.name,
            email=user.email,
            password=Hash.bcrypt(user.password) 
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    except IntegrityError:
        # If the database says "UNIQUE constraint failed"...
        db.rollback() # Cancel the transaction
        raise HTTPException(status_code=400, detail="Email already registered")
    
@app.post("/login")
def login(request: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 1. Find the user by email
    # Note: OAuth2PasswordRequestForm stores the email in a field called 'username'
    user = db.query(models.User).filter(models.User.email == request.username).first()
    
    # 2. Check if user exists
    if not user:
        raise HTTPException(status_code=404, detail="Invalid Credentials")
    
    # 3. Check if password is correct (Verify Hash)
    if not Hash.verify(request.password, user.password):
        raise HTTPException(status_code=404, detail="Incorrect Password")
    
    # 4. Generate the Token
    # We put the user's email inside the token ("sub" stands for Subject)
    access_token = token_logic.create_access_token(data={"sub": user.email})
    
    # 5. Return it
    return {"access_token": access_token, "token_type": "bearer"}    