from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, Base, SessionLocal

app = FastAPI()

# CORS Middleware (Allows React Frontend to Connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create Tables
Base.metadata.create_all(bind=engine)


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home Route
@app.get("/")
def home():
    return {"message": "Student API is running"}


# Database Test Route
@app.get("/db-test")
def db_test():
    try:
        connection = engine.connect()
        connection.close()
        return {"message": "Database Connected Successfully"}
    except Exception as e:
        return {"error": str(e)}


# Create Student
@app.post("/students")
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


# Get All Students
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# Get Student By ID
@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    return crud.get_student(db, student_id)


# Update Student
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
):
    return crud.update_student(db, student_id, student)


# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    return crud.delete_student(db, student_id)


# Notes:
# app = FastAPI() creates the FastAPI application instance.
# Each endpoint is created using decorators like @app.get(), @app.post(), etc.
# Query parameters are passed after ? in the URL (e.g., /students?name=Tanvi).
# Path parameters are part of the URL (e.g., /students/1).