# 5. Creating Our First FastAPI Application

## 5.1 Creating main.py

Inside the `student_api` project folder, create a Python file named:

`main.py`

Our project structure should look like this:

```text
student_api/
│
├── venv/
│
├── main.py
│
└── requirements.txt
```

## 5.2 Writing Our First FastAPI Code

Open `main.py` and write the following code:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}
```

### Understanding the Code

**1. Importing FastAPI**

```python
from fastapi import FastAPI
```

We import the FastAPI class from the FastAPI package.

**Why?**

We need this class to create our API application.

**2. Creating the Application**

```python
app = FastAPI()
```

Here, we create an instance of the FastAPI class.

This `app` object will be used to define all our API endpoints.

**3. Creating an API Endpoint**

```python
@app.get("/")
```

This is called a decorator.

It tells FastAPI that the function below should handle GET requests sent to the `/` endpoint.

**4. Creating a Function**

```python
def home():
    return {"message": "Welcome to FastAPI"}
```

This function executes when someone sends a GET request to `/`.

It returns a Python dictionary, which FastAPI automatically converts into a JSON response.

## 5.3 Running the FastAPI Application

Now we need to start our application using Uvicorn.

Make sure your virtual environment is activated.

Run:

```bash
uvicorn main:app --reload
```

### Understanding the Command

| Part | Meaning |
|---|---|
| uvicorn | Starts the ASGI server |
| main | Name of our Python file (`main.py`) |
| app | Name of our FastAPI application object |
| --reload | Automatically restarts the server when code changes |

After executing the command, we should see something similar to:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

Our API server is now running!

**Important:** Keep this terminal open while testing the API.

To stop the server, press `CTRL + C`.

## 5.4 Understanding Localhost

Our application is running at:

`http://127.0.0.1:8000`

Here:

- `127.0.0.1` – Localhost (our own computer).
- `8000` – Port number on which the server is running.

We can also access it using:

`http://localhost:8000`

Both addresses point to our local machine.

## 5.5 Testing Our First API in the Browser

Open your browser and enter:

`http://127.0.0.1:8000`

You should receive:

```json
{
    "message": "Welcome to FastAPI"
}
```

Congratulations! We have successfully created our first API.

## 5.6 Understanding Automatic API Documentation

One of the best features of FastAPI is that it automatically generates API documentation.

Open:

`http://127.0.0.1:8000/docs`

This opens the Swagger UI documentation.

Here we can:
- View all available endpoints.
- Understand supported HTTP methods.
- Check request parameters.
- Send API requests.
- View API responses.
- Test APIs without writing frontend code.

FastAPI also provides alternative documentation at:

`http://127.0.0.1:8000/redoc`

## 5.7 Creating a Health Check API

A Health Check API is used to verify whether our application is running properly.

It is commonly used by monitoring systems, deployment platforms, and other services.

Let's create a health check endpoint.

Update `main.py`:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }
```

### Understanding the New Endpoint

```python
@app.get("/health")
```

Creates a GET endpoint at `/health`.

```python
def health_check():
```

Defines the function that will execute when the endpoint is called.

```python
return {
    "status": "healthy",
    "message": "API is running successfully"
}
```

Returns the health status of our application.

### Testing the Health Check API

Open your browser:

`http://127.0.0.1:8000/health`

Expected Response:

```json
{
    "status": "healthy",
    "message": "API is running successfully"
}
```

Expected Status Code:

`200 OK`

# 6. Understanding Postman

## 6.1 What is Postman?

Postman is an API development and testing tool.

It allows developers to send HTTP requests to APIs and inspect the responses.

Using Postman, we can:
- Send GET requests.
- Send POST requests.
- Send PUT and PATCH requests.
- Send DELETE requests.
- Add request headers.
- Send JSON request bodies.
- View response data.
- Check status codes and response time.

**In simple words:** Postman allows us to test APIs without building a frontend application.

## 6.2 Installing Postman

1. Open https://www.postman.com/downloads/
2. Download Postman for your operating system.
3. Install the application.
4. Open Postman.
5. Sign in or continue with the available lightweight setup option.

## 6.3 Testing Our Health Check API in Postman

Follow these steps:

**Step 1:** Open Postman.

**Step 2:** Create a new HTTP request.

**Step 3:** Select the GET method.

**Step 4:** Enter the following URL:

`http://127.0.0.1:8000/health`

**Step 5:** Click the Send button.

**Step 6:** Observe the response.

Expected Response:

```json
{
    "status": "healthy",
    "message": "API is running successfully"
}
```

Expected status:

`200 OK`

### What Should We Observe in Postman?

| Component | What We See |
|---|---|
| Method | GET |
| URL | http://127.0.0.1:8000/health |
| Status | 200 OK |
| Response Body | JSON response |
| Response Time | Time taken by the server to respond |

## 6.4 Swagger vs Postman

Both tools can be used to test APIs, but they serve slightly different purposes.

| Feature | Swagger UI | Postman |
|---|---|---|
| API Documentation | Yes | Can organize documentation |
| Send API Requests | Yes | Yes |
| Test GET Requests | Yes | Yes |
| Test POST Requests | Yes | Yes |
| Manage Request Collections | Limited | Yes |
| API Automation | Limited | Yes |

For this practical session, we will use Postman to test our CRUD operations.

# 7. Practical Exercise

Complete the following tasks:

1. Create a FastAPI application.
2. Create a GET endpoint `/`.
3. Return a welcome message.
4. Create another GET endpoint `/health`.
5. Return the application health status.
6. Run the application using Uvicorn.
7. Open Swagger documentation.
8. Test both endpoints using Postman.
9. Verify that both APIs return status code `200 OK`.

### Expected Project Structure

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

- FastAPI is used to build APIs using Python.
- `FastAPI()` creates an application instance.
- Decorators define API endpoints.
- `@app.get()` creates a GET endpoint.
- Uvicorn runs the application.
- `--reload` automatically restarts the server when code changes.
- Swagger UI provides automatic API documentation.
- Postman helps us test API requests and responses.
- A Health Check API verifies whether the application is running.

**Next Section:** Connecting FastAPI with MySQL – Installing the MySQL connector, creating a database, connecting Python to MySQL, and checking database connectivity.
