# 8. Connecting FastAPI with MySQL

## 8.1 What is MySQL?

MySQL is a Relational Database Management System (RDBMS) used to store and manage structured data.

It stores data in the form of tables consisting of rows and columns.

For example, a student management application may contain a `students` table.

| id | name | email | course |
|---|---|---|---|
| 1 | Rahul | rahul@gmail.com | MCA |
| 2 | Amit | amit@gmail.com | MBA |
| 3 | Priya | priya@gmail.com | MCA |

Here:
- Table: `students`
- Columns: `id`, `name`, `email`, `course`
- Rows: Individual student records.

### Why Do We Need a Database?

Until now, our APIs were returning fixed responses written directly in Python code.

But real applications need to:
- Store user information.
- Retrieve previously stored information.
- Update existing records.
- Delete unwanted records.

We use a database to perform these operations.

## 8.2 How Does FastAPI Communicate with MySQL?

Our FastAPI application communicates with MySQL using a database connector.

The basic communication flow:

```text
Client (Postman)
       |
       | HTTP Request
       v
FastAPI Application
       |
       | SQL Query
       v
MySQL Database
       |
       | Query Result
       v
FastAPI Application
       |
       | JSON Response
       v
Client (Postman)
```

**Important:** FastAPI does not directly communicate with MySQL. We use a Python database driver to establish the connection.

## 8.3 Installing MySQL

If MySQL is not already installed, follow these steps:

1. Visit https://dev.mysql.com/downloads/installer/
2. Download MySQL Installer for Windows.
3. Run the installer.
4. Select MySQL Server.
5. Configure the root password.
6. Complete the installation.
7. Start the MySQL server.

We can use MySQL Workbench as a graphical interface to interact with our database.

Website: https://dev.mysql.com/downloads/workbench/

**Note:** MySQL Server is responsible for storing and managing data. MySQL Workbench is a graphical tool used to manage the server and databases.

## 8.4 Installing the MySQL Connector in Python

Python needs a database connector to communicate with MySQL.

We will use `mysql-connector-python`.

### What is mysql-connector-python?

It is a Python package that allows Python applications to connect to MySQL databases and execute SQL queries.

### Installing the Package

Make sure your virtual environment is activated.

Run:

```bash
pip install mysql-connector-python
```

### Verifying Installation

Run:

```bash
pip show mysql-connector-python
```

If the package is installed successfully, its package information will be displayed.

We can also check using:

```bash
pip list
```

## 8.5 Creating a MySQL Database

Open MySQL Workbench and connect to your local MySQL server.

Open a new SQL query tab and execute:

```sql
CREATE DATABASE student_db;
```

This creates a database named `student_db`.

### Selecting the Database

```sql
USE student_db;
```

The `USE` command selects the database in which we want to execute further SQL queries.

### Creating a Students Table

Execute the following SQL query:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    course VARCHAR(50) NOT NULL
);
```

### Understanding the Table Structure

| Column | Data Type | Purpose |
|---|---|---|
| id | INT | Unique student ID |
| name | VARCHAR(100) | Student name |
| email | VARCHAR(100) | Student email |
| course | VARCHAR(50) | Student course |

Important SQL concepts:

- `INT` – Stores integer values.
- `VARCHAR(100)` – Stores text up to 100 characters.
- `NOT NULL` – Value cannot be empty.
- `AUTO_INCREMENT` – Automatically generates the next ID.
- `PRIMARY KEY` – Uniquely identifies each record.

### Checking the Table

Run:

```sql
SHOW TABLES;
```

To see the table structure:

```sql
DESCRIBE students;
```

Our database is now ready!

## 8.6 Connecting FastAPI with MySQL

Now we will establish a connection between our FastAPI application and MySQL.

Open `main.py` and update the code.

### Step 1: Import MySQL Connector

```python
import mysql.connector
```

This imports the MySQL connector package.

### Step 2: Create a Database Connection Function

```python
def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="student_db"
    )

    return connection
```

Replace `your_password` with the password configured during MySQL installation.

### Understanding the Connection Parameters

| Parameter | Meaning |
|---|---|
| host | Address of MySQL server |
| user | MySQL username |
| password | MySQL password |
| database | Database we want to connect to |

**Why are we creating a function?**

Instead of writing the database connection code repeatedly in every API, we create one reusable function.

Whenever we need database access, we can call `get_db_connection()`.

## 8.7 Checking MySQL Connectivity

Before implementing CRUD operations, we should verify that our FastAPI application can successfully connect to MySQL.

Add the following endpoint to `main.py`:

```python
from fastapi import FastAPI
import mysql.connector

app = FastAPI()


def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="student_db"
    )

    return connection


@app.get("/db-check")
def check_database():
    try:
        connection = get_db_connection()

        if connection.is_connected():
            connection.close()

            return {
                "status": "success",
                "message": "MySQL connected successfully"
            }

    except mysql.connector.Error as error:
        return {
            "status": "error",
            "message": str(error)
        }
```

### Understanding the Code

**1. Establishing Connection**

```python
connection = get_db_connection()
```

Calls our database connection function.

**2. Checking Connection**

```python
if connection.is_connected():
```

Checks whether the connection with MySQL is active.

**3. Closing Connection**

```python
connection.close()
```

Closes the database connection after checking it.

**Why do we close the connection?**

Database connections consume resources. We should close connections when they are no longer required.

**4. Handling Errors**

```python
except mysql.connector.Error as error:
```

If something goes wrong while connecting to MySQL, the exception is caught and an error response is returned.

## 8.8 Testing MySQL Connectivity Using Postman

Start the FastAPI application:

```bash
uvicorn main:app --reload
```

Open Postman.

Select:

- Method: GET
- URL: `http://127.0.0.1:8000/db-check`

Click Send.

### Expected Successful Response

```json
{
    "status": "success",
    "message": "MySQL connected successfully"
}
```

### If Connection Fails

You may receive an error response.

Common reasons:

| Error | Possible Solution |
|---|---|
| Access denied | Check MySQL username and password |
| Unknown database | Verify that `student_db` exists |
| Can't connect to MySQL server | Check whether MySQL service is running |
| Connection refused | Verify the host and port configuration |
| Module not found | Install mysql-connector-python in the active virtual environment |

## 8.9 Important Security Note

In real-world applications, we should not directly write database passwords inside our Python source code.

Instead, we should use environment variables or a `.env` file to store sensitive configuration.

For this beginner practical, we are keeping the connection code simple so that students can understand the basic concept.

# 9. Practical Exercise

Complete the following tasks:

1. Install MySQL Server.
2. Open MySQL Workbench.
3. Create a database named `student_db`.
4. Create a table named `students`.
5. Install `mysql-connector-python`.
6. Import the MySQL connector into `main.py`.
7. Create a reusable database connection function.
8. Create a GET endpoint `/db-check`.
9. Start the FastAPI server.
10. Test database connectivity using Postman.

### Final Project Structure

```text
student_api/
│
├── venv/
│
├── main.py
│
└── requirements.txt
```

### Quick Revision

| Concept | Purpose |
|---|---|
| MySQL | Stores application data |
| Database | Organizes related data |
| Table | Stores data in rows and columns |
| MySQL Connector | Connects Python with MySQL |
| `connect()` | Establishes database connection |
| `is_connected()` | Checks connection status |
| `close()` | Closes database connection |
| SQL | Language used to communicate with relational databases |

**Next Section: Implementing CRUD Operations Using FastAPI and MySQL – Creating a POST endpoint to insert student records, GET endpoint to fetch students, PUT/PATCH endpoint to update records, and DELETE endpoint to remove records.**
