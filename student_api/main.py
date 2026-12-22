import os
from contextlib import contextmanager

import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="Student Management API (MySQL)")


class Student(BaseModel):
    name: str
    email: str
    course: str


class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None


def get_db_connection():
    """Create and return a MySQL database connection using environment configuration."""
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "student_db"),
    )


@contextmanager
def get_cursor(dictionary: bool = False):
    """Yield (connection, cursor) and ensure both are closed after use."""
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=dictionary)
    try:
        yield connection, cursor
    finally:
        cursor.close()
        connection.close()


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully",
    }


@app.get("/db-check")
def check_database():
    try:
        connection = get_db_connection()
        try:
            if connection.is_connected():
                return {
                    "status": "success",
                    "message": "MySQL connected successfully",
                }
        finally:
            connection.close()
    except mysql.connector.Error as error:
        return {
            "status": "error",
            "message": str(error),
        }
    return {
        "status": "error",
        "message": "Unable to verify MySQL connection",
    }


@app.post("/students", status_code=201)
def create_student(student: Student):
    with get_cursor() as (connection, cursor):
        query = """
            INSERT INTO students (name, email, course)
            VALUES (%s, %s, %s)
        """
        values = (student.name, student.email, student.course)
        cursor.execute(query, values)
        connection.commit()
        student_id = cursor.lastrowid

    return {
        "message": "Student created successfully",
        "student_id": student_id,
    }


@app.get("/students")
def get_students():
    with get_cursor(dictionary=True) as (_, cursor):
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

    return {"students": students}


@app.get("/students/{student_id}")
def get_student(student_id: int):
    with get_cursor(dictionary=True) as (_, cursor):
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        student = cursor.fetchone()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    with get_cursor() as (connection, cursor):
        query = """
            UPDATE students
            SET name = %s, email = %s, course = %s
            WHERE id = %s
        """
        values = (student.name, student.email, student.course, student_id)
        cursor.execute(query, values)
        connection.commit()
        updated_rows = cursor.rowcount

    if updated_rows == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student updated successfully"}


@app.patch("/students/{student_id}")
def patch_student(student_id: int, student: StudentUpdate):
    updates = student.model_dump(exclude_none=True)

    with get_cursor() as (connection, cursor):
        cursor.execute("SELECT id FROM students WHERE id = %s", (student_id,))
        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail="Student not found")

        if updates:
            set_clause = ", ".join(f"{field} = %s" for field in updates)
            values = tuple(updates.values()) + (student_id,)
            cursor.execute(f"UPDATE students SET {set_clause} WHERE id = %s", values)
            connection.commit()

    return {"message": "Student details updated successfully"}


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with get_cursor() as (connection, cursor):
        cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
        connection.commit()
        deleted_rows = cursor.rowcount

    if deleted_rows == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
