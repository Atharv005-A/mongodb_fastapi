## 3. Connecting MongoDB with FastAPI

### 3.1 Create a FastAPI Project

Create a new folder for our project.

```text
mongodb_fastapi/
```

Open this folder in VS Code.

Open the terminal and create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

After activation, you should see `(venv)` in your terminal.

### 3.2 Install Required Packages

We need the following Python packages:

| Package | Purpose |
|---|---|
| fastapi | To create REST APIs |
| uvicorn | To run the FastAPI application |
| pymongo | To connect Python with MongoDB |
| pydantic | To validate request data |

Install all packages using:

```bash
pip install fastapi uvicorn pymongo pydantic
```

Check whether the packages are installed:

```bash
pip list
```

To save installed packages in a requirements file:

```bash
pip freeze > requirements.txt
```

### 3.3 Understand PyMongo

PyMongo is the official Python library used to connect and interact with MongoDB.

Using PyMongo, we can:

- Connect to MongoDB.
- Create databases and collections.
- Insert documents.
- Fetch documents.
- Update documents.
- Delete documents.

We will use PyMongo to perform all CRUD operations from our FastAPI application.

### 3.4 Create Project Structure

Create the following files:

```text
mongodb_fastapi/
│
├── venv/
│
├── main.py
│
└── requirements.txt
```

- `main.py` – Contains our FastAPI application and database operations.
- `requirements.txt` – Contains the list of installed Python packages.
- `venv/` – Contains our virtual environment.

### 3.5 Connect FastAPI with MongoDB

Open `main.py` and write the following code:

```python
from fastapi import FastAPI
from pymongo import MongoClient

app = FastAPI()

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")

# Select Database
db = client["student_db"]

# Select Collection
students_collection = db["students"]


@app.get("/")
def home():
    return {
        "message": "FastAPI with MongoDB is running"
    }
```

**Understanding the code:**

**1. Import MongoClient**

```python
from pymongo import MongoClient
```

`MongoClient` is used to establish a connection with the MongoDB server.

**2. Create MongoDB Connection**

```python
client = MongoClient("mongodb://localhost:27017/")
```

This connects our Python application to the MongoDB server running on our local computer.

**3. Select Database**

```python
db = client["student_db"]
```

This selects the `student_db` database.

**4. Select Collection**

```python
students_collection = db["students"]
```

This selects the `students` collection where we will store student records.

**Note:** MongoDB creates a database and collection automatically when data is first inserted if they do not already exist.

### 3.6 Test the MongoDB Connection

Let's create an API endpoint to check whether our application can connect to MongoDB.

Add the following code to `main.py`:

```python
@app.get("/db-check")
def database_check():

    try:
        client.admin.command("ping")

        return {
            "message": "MongoDB connected successfully"
        }

    except Exception as e:
        return {
            "message": "MongoDB connection failed",
            "error": str(e)
        }
```

**Understanding the code:**

- `client.admin.command("ping")` sends a ping command to MongoDB.
- If MongoDB responds successfully, the connection is working.
- If an error occurs, we return an error message.

### 3.7 Run the FastAPI Application

Open the terminal and execute:

```bash
uvicorn main:app --reload
```

You should see a message indicating that the server is running.

Open your browser and visit:

```text
http://127.0.0.1:8000
```

Expected response:

```json
{
    "message": "FastAPI with MongoDB is running"
}
```

### 3.8 Test MongoDB Connection Using Postman

Open Postman and create a new GET request.

**Request Details:**

| Field | Value |
|---|---|
| Method | GET |
| URL | `http://127.0.0.1:8000/db-check` |

Click **Send**.

Expected response:

```json
{
    "message": "MongoDB connected successfully"
}
```

<text color="success" weight="medium" size="sm">Connection successful!</text>

Our FastAPI application is now connected to MongoDB.

### 3.9 Verify API Using Swagger UI

FastAPI automatically generates API documentation.

Open your browser and visit:

```text
http://127.0.0.1:8000/docs
```

You will see:

- `GET /` – Home endpoint.
- `GET /db-check` – MongoDB connection check.

You can also execute these APIs directly from Swagger UI.

### 3.10 Important Points to Remember

1. `MongoClient` establishes a connection with MongoDB.
2. `client["student_db"]` selects a database.
3. `db["students"]` selects a collection.
4. PyMongo is used to perform database operations.
5. `client.admin.command("ping")` checks MongoDB connectivity.
6. FastAPI handles incoming API requests, while MongoDB stores the data.

**Our project is now ready for CRUD operations.**
