from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True) # unique=True means no duplicate emails
    password = Column(String)

    # The Relationship:
    # This is a "Magic Attribute". It doesn't store data in the column.
    # It tells SQLAlchemy: "Go find all Courses where user_id equals my ID."
    courses = relationship("Course", back_populates="creator")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    instructor = Column(String) 
    price = Column(Integer)
    is_published = Column(Boolean, default=False)
    
    # The Link (Foreign Key):
    # This stores the ACTUAL ID of the parent (e.g., 5).
    # "users.id" refers to the table name 'users' and column 'id'.
    user_id = Column(Integer, ForeignKey("users.id"))

    # The Reverse Relationship:
    # Allows us to say: my_course.creator.name
    creator = relationship("User", back_populates="courses")