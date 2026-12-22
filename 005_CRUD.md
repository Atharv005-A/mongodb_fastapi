# 10. Implementing CRUD Operations Using FastAPI and MySQL

## 10.1 What is CRUD?

CRUD stands for:

- **C – Create:** Insert new records into the database.
- **R – Read:** Retrieve existing records from the database.
- **U – Update:** Modify existing records.
- **D – Delete:** Remove records from the database.

Almost every application uses CRUD operations.

### Real-World Example: Student Management System

Imagine we are building a student management application.

| Operation | Example | HTTP Method |
|---|---|---|
| Create | Add a new student | POST |
| Read | Fetch student details | GET |
| Update | Change student information | PUT / PATCH |
| Delete | Remove a student | DELETE |

We will implement all these operations using FastAPI and MySQL.

## 10.2 Understanding Our Database

In the previous section, we created a database named `student_db` and a table named `students`.

Our table structure:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    course VARCHAR(50) NOT NULL
);
```

We will use this table for all our CRUD operations.

## 10.3 Preparing Our FastAPI Application

Open `main.py`.

Make sure the following imports and database connection function are available:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mysql.connector

app = FastAPI()


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="student_db"
    )
```

**Explanation:**

- `FastAPI` – Creates our API application.
- `HTTPException` – Helps return appropriate HTTP errors.
- `BaseModel` – Defines and validates request data.
- `mysql.connector` – Connects Python with MySQL.
- `get_db_connection()` – Establishes a reusable database connection.

Replace `your_password` with your actual MySQL password.

## 10.4 Understanding Pydantic Models

Before creating our first CRUD endpoint, we need to understand Pydantic models.

A Pydantic model defines the structure and data types expected from an API request.

For example, whenever we add a new student, we expect the following information:

```json
{
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "course": "MCA"
}
```

We can define this structure using a Python class:

```python
class Student(BaseModel):
    name: str
    email: str
    course: str
```

### Understanding the Code

- `class Student` – Creates a model named Student.
- `BaseModel` – Enables Pydantic validation.
- `name: str` – Name must be a string.
- `email: str` – Email must be a string.
- `course: str` – Course must be a string.

**Why do we need this?**

Without validation, incorrect data might enter our application.

For example, if someone sends an integer instead of a string for the name, Pydantic validates the incoming data and reports an error when it cannot match the expected type.

# 11. CREATE Operation – POST Method

## 11.1 What is CREATE?

CREATE is used to insert new records into the database.

We use the HTTP POST method for this operation.

**Example:** Adding a new student to our student management system.

### API Details

| Property | Value |
|---|---|
| Method | POST |
| Endpoint | `/students` |
| Purpose | Add a new student |
| Request Body | Student details |
| Success Status | 201 Created |

## 11.2 Creating the POST Endpoint

Add the following code to `main.py`:

```python
@app.post("/students", status_code=201)
def create_student(student: Student):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
    """

    values = (
        student.name,
        student.email,
        student.course
    )

    cursor.execute(query, values)

    connection.commit()

    student_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "message": "Student created successfully",
        "student_id": student_id
    }
```

### Understanding the Code

**1. Creating the POST Endpoint**

```python
@app.post("/students", status_code=201)
```

Creates a POST API at `/students`.

The status code 201 indicates successful creation.

**2. Accepting Student Data**

```python
def create_student(student: Student):
```

Receives student information from the request body.

FastAPI automatically validates the data using the Student model.

**3. Establishing Database Connection**

```python
connection = get_db_connection()
cursor = connection.cursor()
```

- Connection establishes communication with MySQL.
- Cursor is used to execute SQL queries.

**4. Writing SQL Query**

```sql
INSERT INTO students (name, email, course)
VALUES (%s, %s, %s)
```

This query inserts a new record into the students table.

`%s` represents placeholders for values.

**5. Passing Values**

```python
values = (
    student.name,
    student.email,
    student.course
)
```

We collect the student information received from the API.

**6. Executing Query**

```python
cursor.execute(query, values)
```

Executes the SQL query with the provided values.

Using placeholders also helps protect against SQL injection.

**7. Saving Changes**

```python
connection.commit()
```

Saves the changes permanently in the database.

**Important:** INSERT, UPDATE, and DELETE operations require `commit()` to save their changes.

**8. Getting Inserted ID**

```python
student_id = cursor.lastrowid
```

Returns the automatically generated ID of the newly inserted student.

## 11.3 Testing POST API Using Postman

Open Postman and create a new request.

- Method: POST
- URL: `http://127.0.0.1:8000/students`

Select the Body tab:

1. Select `raw`.
2. Select `JSON`.
3. Enter the following data:

```json
{
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "course": "MCA"
}
```

Click Send.

### Expected Response

```json
{
    "message": "Student created successfully",
    "student_id": 1
}
```

Status Code: `201 Created`

Our first database record has been inserted successfully!

# 12. READ Operation – GET Method

## 12.1 What is READ?

READ is used to retrieve information from the database.

We use the HTTP GET method for this operation.

We will create two endpoints:

1. Fetch all students.
2. Fetch a particular student using their ID.

### API Details

| Property | Value |
|---|---|
| Method | GET |
| Endpoint | `/students` |
| Purpose | Fetch all students |
| Success Status | 200 OK |

## 12.2 Fetching All Students

Add the following code:

```python
@app.get("/students")
def get_students():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM students"

    cursor.execute(query)

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "students": students
    }
```

### Understanding the Code

**1. Creating the GET Endpoint**

```python
@app.get("/students")
```

Creates an endpoint to retrieve all student records.

**2. Creating a Dictionary Cursor**

```python
cursor = connection.cursor(dictionary=True)
```

Normally, MySQL returns query results as tuples.

Using `dictionary=True` returns results as dictionaries with column names as keys.

Example:

Without dictionary cursor:

```python
(1, "Rahul", "rahul@gmail.com", "MCA")
```

With dictionary cursor:

```python
{
    "id": 1,
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "course": "MCA"
}
```

Dictionary results are easier to understand and return as JSON.

**3. Executing SELECT Query**

```python
cursor.execute("SELECT * FROM students")
```

Retrieves all records from the students table.

**4. Fetching All Records**

```python
students = cursor.fetchall()
```

`fetchall()` retrieves all records returned by the query.

Other useful methods:

| Method | Purpose |
|---|---|
| fetchone() | Retrieves one record |
| fetchall() | Retrieves all records |
| fetchmany(n) | Retrieves a specified number of records |

## 12.3 Testing GET API Using Postman

- Method: GET
- URL: `http://127.0.0.1:8000/students`

Click Send.

### Expected Response

```json
{
    "students": [
        {
            "id": 1,
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "course": "MCA"
        }
    ]
}
```

Status Code: `200 OK`

## 12.4 Fetching a Particular Student

Sometimes we don't need all records. We only need information about one particular student.

For example, retrieve student details using student ID 1.

### API Details

| Property | Value |
|---|---|
| Method | GET |
| Endpoint | `/students/{student_id}` |
| Purpose | Fetch one student |
| Success Status | 200 OK |

Add the following code:

```python
@app.get("/students/{student_id}")
def get_student(student_id: int):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student
```

### Understanding the Code

**1. Path Parameter**

```python
@app.get("/students/{student_id}")
```

`student_id` is a path parameter.

Example:

`GET /students/1`

Here, the value of `student_id` is 1.

**2. Accepting the Parameter**

```python
def get_student(student_id: int):
```

FastAPI automatically extracts the ID from the URL and converts it into an integer.

**3. Fetching a Particular Record**

```sql
SELECT * FROM students WHERE id = %s
```

Retrieves the student whose ID matches the given value.

**4. Fetching One Record**

```python
student = cursor.fetchone()
```

Returns the first matching record.

**5. Handling Missing Records**

```python
if student is None:
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
```

If no student exists with the given ID, the API returns a 404 error.

### Testing in Postman

- Method: GET
- URL: `http://127.0.0.1:8000/students/1`

Expected Response:

```json
{
    "id": 1,
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "course": "MCA"
}
```

If the ID does not exist:

```json
{
    "detail": "Student not found"
}
```

Status Code: `404 Not Found`

# 13. UPDATE Operation – PUT and PATCH Methods

## 13.1 What is UPDATE?

UPDATE is used to modify existing records in the database.

We have two commonly used HTTP methods:

- PUT – Replace the complete resource.
- PATCH – Update only selected fields.

## 13.2 PUT – Updating Complete Student Details

Suppose a student changes their name, email, and course.

We want to replace their existing information with the new information.

### API Details

| Property | Value |
|---|---|
| Method | PUT |
| Endpoint | `/students/{student_id}` |
| Purpose | Replace student details |
| Success Status | 200 OK |

We can reuse the existing `Student` Pydantic model because PUT requires all three fields.

Add the following code:

```python
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        UPDATE students
        SET name = %s, email = %s, course = %s
        WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)

    connection.commit()

    updated_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if updated_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully"
    }
```

### Understanding the Code

**1. Creating the PUT Endpoint**

```python
@app.put("/students/{student_id}")
```

Creates an endpoint to update a student using their ID.

**2. Accepting Student Details**

```python
def update_student(student_id: int, student: Student):
```

Receives:
- Student ID from the URL.
- New student details from the request body.

**3. Executing UPDATE Query**

```sql
UPDATE students
SET name = %s, email = %s, course = %s
WHERE id = %s
```

Updates the name, email, and course of the specified student.

**4. Saving Changes**

```python
connection.commit()
```

Saves the updated information in MySQL.

**5. Checking Updated Records**

```python
updated_rows = cursor.rowcount
```

Returns the number of rows affected by the query.

If no matching row exists, we return a 404 error.

### Testing PUT API Using Postman

- Method: PUT
- URL: `http://127.0.0.1:8000/students/1`

Body → raw → JSON:

```json
{
    "name": "Rahul Sharma",
    "email": "rahulsharma@gmail.com",
    "course": "MBA"
}
```

Expected Response:

```json
{
    "message": "Student updated successfully"
}
```

Status Code: `200 OK`

**Important:** PUT requires all the fields defined in the Student model, even if only one field needs to change.

### 13.3 PATCH – Update Specific Student Details

The `PATCH` method is used when we want to update only specific fields of an existing record instead of updating all fields.

For example, if we want to update only a student's course, we should not have to send their name and email again.

**Step 1: Create a separate Pydantic model**

We create a `StudentUpdate` model where all fields are optional.

```python
class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None
```

**Why are the fields optional?**

When using PATCH, the user may send only one or two fields for updating. Therefore, we make all fields optional.

**Step 2: Create the PATCH endpoint**

```python
@app.patch("/students/{student_id}")
def patch_student(student_id: int, student: StudentUpdate):

    connection = get_db_connection()
    cursor = connection.cursor()

    # Check whether the student exists
    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    existing_student = cursor.fetchone()

    if existing_student is None:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Update name if provided
    if student.name is not None:
        cursor.execute(
            "UPDATE students SET name = %s WHERE id = %s",
            (student.name, student_id)
        )

    # Update email if provided
    if student.email is not None:
        cursor.execute(
            "UPDATE students SET email = %s WHERE id = %s",
            (student.email, student_id)
        )

    # Update course if provided
    if student.course is not None:
        cursor.execute(
            "UPDATE students SET course = %s WHERE id = %s",
            (student.course, student_id)
        )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student details updated successfully"
    }
```

**Step 3: Understand the code**

1. `StudentUpdate` allows the user to send only the fields they want to update.
2. We first check whether the student exists using a SELECT query.
3. If the student does not exist, we return a `404 Not Found` error.
4. We check each field individually using `if` conditions.
5. If a field is provided, we execute an UPDATE query for that field.
6. `connection.commit()` saves the changes in the database.
7. Finally, we close the cursor and database connection.

**Step 4: Test using Postman**

- Method: `PATCH`
- URL: `http://127.0.0.1:8000/students/1`
- Body: Select **raw → JSON**.

Example: Update only the course.

```json
{
    "course": "MCA"
}
```

Expected response:

```json
{
    "message": "Student details updated successfully"
}
```

Other examples:

Update only the name:

```json
{
    "name": "Amit"
}
```

Update only the email:

```json
{
    "email": "amit@gmail.com"
}
```

Update multiple fields:

```json
{
    "name": "Amit Sharma",
    "course": "MCA"
}
```

**Remember:**

- `PUT` updates the complete record.
- `PATCH` updates only the fields provided in the request.
- If a field is not provided, its existing database value remains unchanged.
# 14. DELETE Operation – DELETE Method

## 14.1 What is DELETE?

DELETE is used to remove an existing record from the database.

For example, when a student leaves the institution, we may need to remove their record.

### API Details

| Property | Value |
|---|---|
| Method | DELETE |
| Endpoint | `/students/{student_id}` |
| Purpose | Delete student |
| Success Status | 200 OK |

## 14.2 Creating the DELETE Endpoint

Add the following code:

```python
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    connection.commit()

    deleted_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if deleted_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }
```

### Understanding the Code

**1. Creating DELETE Endpoint**

```python
@app.delete("/students/{student_id}")
```

Creates an endpoint to delete a student using their ID.

**2. Writing DELETE Query**

```sql
DELETE FROM students WHERE id = %s
```

Deletes the record whose ID matches the provided student ID.

**3. Executing Query**

```python
cursor.execute(query, (student_id,))
```

Executes the DELETE query.

**4. Saving Changes**

```python
connection.commit()
```

Permanently saves the deletion in the database.

**5. Checking Deleted Records**

```python
deleted_rows = cursor.rowcount
```

Checks whether a record was actually deleted.

If no matching record exists, we return a 404 error.

### Testing DELETE API Using Postman

- Method: DELETE
- URL: `http://127.0.0.1:8000/students/1`

Click Send.

Expected Response:

```json
{
    "message": "Student deleted successfully"
}
```

Status Code: `200 OK`

The student record will now be removed from the database.

# 15. Complete CRUD API Reference

After implementing all the endpoints, our application supports the following operations:

| Operation | Method | Endpoint |
|---|---|---|
| Create Student | POST | `/students` |
| Fetch All Students | GET | `/students` |
| Fetch One Student | GET | `/students/{id}` |
| Update Complete Student | PUT | `/students/{id}` |
| Update Selected Fields | PATCH | `/students/{id}` |
| Delete Student | DELETE | `/students/{id}` |

# 16. Important Database Concepts to Remember

| Function / Method | Purpose |
|---|---|
| `connect()` | Connects to MySQL |
| `cursor()` | Creates a database cursor |
| `execute()` | Executes SQL queries |
| `fetchone()` | Fetches one record |
| `fetchall()` | Fetches all records |
| `commit()` | Saves database changes |
| `rowcount` | Returns affected row count |
| `lastrowid` | Returns the last inserted ID |
| `close()` | Closes cursor or connection |

## 16.1 Why Do We Use SQL Placeholders?

Consider this query:

```python
query = "SELECT * FROM students WHERE id = %s"

cursor.execute(query, (student_id,))
```

We use `%s` placeholders instead of directly adding values into SQL strings.

**Why?**

1. Helps prevent SQL injection.
2. Separates SQL instructions from user-provided values.
3. Handles values safely.
4. Makes queries easier to maintain.

Always prefer parameterized SQL queries for user-provided values.

## 16.2 Why Do We Use HTTPException?

Sometimes an API request cannot be completed.

For example:
- Student does not exist.
- Required record is missing.
- Invalid operation is requested.

FastAPI provides `HTTPException` to return appropriate HTTP error responses.

Example:

```python
raise HTTPException(
    status_code=404,
    detail="Student not found"
)
```

This returns:

```json
{
    "detail": "Student not found"
}
```

With status code `404`.

# 17. Practical Assignment

## Build a Student Management API

Using the concepts covered in this lecture, create a Student Management API.

### Requirements

1. Create a student record.
2. Fetch all student records.
3. Fetch a student using their ID.
4. Update complete student details.
5. Update only the student's email.
6. Delete a student record.
7. Handle cases where the student ID does not exist.

### Testing Checklist

- [ ] POST API successfully inserts a record.
- [ ] GET API fetches all records.
- [ ] GET by ID fetches the correct record.
- [ ] PUT API updates all fields.
- [ ] PATCH API updates only the provided field.
- [ ] DELETE API removes the correct record.
- [ ] Invalid student IDs return 404.
- [ ] Invalid request data returns a validation error.

# 18. Final Lecture Revision

| Topic | What We Learned |
|---|---|
| API | Communication between applications |
| FastAPI | Python framework for building APIs |
| Virtual Environment | Isolated Python environment |
| Uvicorn | Runs our FastAPI application |
| Pydantic | Validates request data |
| Postman | Tests APIs |
| MySQL | Stores application data |
| MySQL Connector | Connects Python with MySQL |
| CRUD | Create, Read, Update, Delete |
| SQL | Communicates with relational databases |

**Final Takeaway:**

We have successfully learned how to build a backend application using Python FastAPI, connect it with a MySQL database, and perform CRUD operations through HTTP APIs.

This is the foundation of backend development. Real-world applications build upon these concepts by adding authentication, authorization, database relationships, validations, security, and deployment.
