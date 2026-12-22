import os

from bson import ObjectId
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pymongo import MongoClient

app = FastAPI(title="Student Management API (MongoDB)")

# MongoDB Connection
client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
db = client[os.getenv("MONGODB_DB", "student_db")]
students_collection = db["students"]


class Student(BaseModel):
    name: str
    email: str
    course: str
    age: int = Field(..., ge=0)


class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None
    age: int | None = Field(default=None, ge=0)


def format_student(student: dict) -> dict:
    """Convert a MongoDB student document into a JSON-serializable dict."""
    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "email": student["email"],
        "course": student["course"],
        "age": student.get("age"),
    }


def parse_object_id(student_id: str) -> ObjectId:
    """Validate and convert a string ID into a MongoDB ObjectId."""
    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=400, detail="Invalid student ID")
    return ObjectId(student_id)


@app.get("/")
def home():
    return {"message": "FastAPI with MongoDB is running"}


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully",
    }


@app.get("/db-check")
def database_check():
    try:
        client.admin.command("ping")
        return {"message": "MongoDB connected successfully"}
    except Exception as error:
        return {
            "message": "MongoDB connection failed",
            "error": str(error),
        }


@app.post("/students", status_code=201)
def create_student(student: Student):
    student_data = student.model_dump()
    result = students_collection.insert_one(student_data)
    return {
        "message": "Student created successfully",
        "student_id": str(result.inserted_id),
    }


@app.get("/students")
def get_students():
    return [format_student(student) for student in students_collection.find()]


@app.get("/students/{student_id}")
def get_student(student_id: str):
    object_id = parse_object_id(student_id)
    student = students_collection.find_one({"_id": object_id})
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return format_student(student)


@app.put("/students/{student_id}")
def update_student(student_id: str, student: Student):
    object_id = parse_object_id(student_id)
    result = students_collection.update_one(
        {"_id": object_id},
        {"$set": student.model_dump()},
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student details updated successfully"}


@app.patch("/students/{student_id}")
def patch_student(student_id: str, student: StudentUpdate):
    object_id = parse_object_id(student_id)
    existing_student = students_collection.find_one({"_id": object_id})
    if existing_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    updates = student.model_dump(exclude_none=True)
    if updates:
        students_collection.update_one(
            {"_id": object_id},
            {"$set": updates},
        )

    return {"message": "Student details updated successfully"}


@app.delete("/students/{student_id}")
def delete_student(student_id: str):
    object_id = parse_object_id(student_id)
    result = students_collection.delete_one({"_id": object_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}
