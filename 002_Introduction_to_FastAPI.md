# 2. Introduction to FastAPI

## 2.1 What is FastAPI?

FastAPI is a modern Python framework used to build APIs and backend applications.

It helps developers create APIs quickly with less code.

FastAPI provides:
- High performance.
- Automatic API documentation.
- Data validation.
- Easy integration with databases.
- Support for asynchronous programming.
- Easy integration with Python applications.

**In simple words:** FastAPI allows us to create backend APIs using Python.

## 2.2 Why Do We Use FastAPI?

Suppose we are developing a student management application.

We need APIs to:
- Add new students.
- Fetch student details.
- Update student information.
- Delete student records.

Instead of writing everything from scratch, FastAPI provides ready-to-use features to create these APIs easily.

### Advantages of FastAPI

| Feature | Explanation |
|---|---|
| Easy to Learn | Uses simple Python syntax |
| Fast | Designed for high performance |
| Validation | Automatically validates incoming data |
| Documentation | Generates API documentation automatically |
| Database Support | Can connect with MySQL, PostgreSQL, SQLite, etc. |
| Async Support | Supports asynchronous operations |

## 2.3 FastAPI vs Flask vs Django

Python has multiple frameworks for backend development.

| Feature | FastAPI | Flask | Django |
|---|---|---|---|
| Type | API Framework | Lightweight Web Framework | Full-stack Web Framework |
| Performance | High | Depends on implementation | Depends on implementation |
| API Development | Excellent | Requires additional libraries | Supported through Django REST Framework |
| Automatic Documentation | Yes | No, additional setup required | No, additional setup required |
| Learning Curve | Easy | Easy | Moderate |

**For this practical session, we will use FastAPI to build REST APIs.**

## 2.4 Understanding the Project Structure

Before writing code, we need to create a proper project structure.

Example:

```text
student_api/
│
├── venv/
│
├── main.py
│
└── requirements.txt
```

Explanation:

| File/Folder | Purpose |
|---|---|
| student_api | Main project folder |
| venv | Contains the virtual environment |
| main.py | Contains our FastAPI application |
| requirements.txt | Stores installed package dependencies |

# 3. Setting Up the Python Environment

## 3.1 What is a Virtual Environment?

A virtual environment is an isolated Python environment created for a particular project.

It allows us to install and manage packages separately for different projects.

### Why Do We Need a Virtual Environment?

Imagine we are working on two projects:

- Project A requires FastAPI version 0.100.
- Project B requires a newer FastAPI version.

If we install packages globally, different projects may conflict with each other.

A virtual environment solves this problem by keeping dependencies separate.

**Advantages:**
1. Avoids package conflicts.
2. Maintains separate dependencies for every project.
3. Makes project management easier.
4. Helps reproduce the same development environment.

## 3.2 Checking Python Installation

Before creating a virtual environment, check whether Python is installed.

Open the terminal or command prompt.

Run:

```bash
python --version
```

Expected output (example):

```text
Python 3.12.5
```

If the above command does not work, try:

```bash
py --version
```

If Python is installed correctly, its version will be displayed.

## 3.3 Creating a Project Folder

Create a folder for our project.

```bash
mkdir student_api
```

Move inside the folder:

```bash
cd student_api
```

## 3.4 Creating a Virtual Environment

Python provides a built-in module called `venv` to create virtual environments.

Run:

```bash
python -m venv venv
```

Explanation:

- `python` – Runs the Python interpreter.
- `-m` – Executes a Python module.
- `venv` – Python's virtual environment module.
- `venv` – Name of the environment folder.

After execution, a folder named `venv` will be created inside the project.

## 3.5 Activating the Virtual Environment

Creating a virtual environment is not enough. We must activate it before installing packages.

### For Windows (Command Prompt)

```bash
venv\Scripts\activate
```

### For Windows (PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### For Linux / macOS

```bash
source venv/bin/activate
```

After successful activation, the terminal will display something similar to:

```text
(venv) C:\student_api>
```

The `(venv)` prefix indicates that our virtual environment is active.

**Important:** Always activate the virtual environment before installing or working with project dependencies.

## 3.6 Installing Packages Inside the Virtual Environment

Now we will install the packages required for our FastAPI application.

### What is a Package?

A package is a collection of reusable Python code that provides specific functionality.

Instead of implementing everything ourselves, we can use existing packages.

For example:
- FastAPI – To create APIs.
- Uvicorn – To run our FastAPI application.
- Pydantic – To validate incoming data.

### Installing FastAPI

```bash
pip install fastapi
```

FastAPI provides the framework required to create APIs.

### Installing Uvicorn

```bash
pip install "uvicorn[standard]"
```

Uvicorn is an ASGI server used to run our FastAPI application.

**In simple words:** FastAPI helps us build the API, while Uvicorn runs the application.

### What is Pydantic?

Pydantic is a Python library used for data validation and data parsing.

For example, suppose our API expects:

```json
{
    "name": "Rahul",
    "age": 24
}
```

Pydantic helps validate whether the incoming data matches the expected structure and types.

FastAPI uses Pydantic for request validation.

### Installing Pydantic

```bash
pip install pydantic
```

Note: FastAPI already installs Pydantic as a dependency, but we are installing it explicitly to understand its role.

## 3.7 Checking Installed Packages

After installing the packages, we can verify whether they are installed successfully.

Run:

```bash
pip list
```

This displays all packages installed in the active virtual environment.

We should find:

```text
fastapi
pydantic
uvicorn
```

### Checking Individual Packages

```bash
pip show fastapi
```

```bash
pip show uvicorn
```

```bash
pip show pydantic
```

These commands display package information, including the installed version.

## 3.8 Saving Dependencies in requirements.txt

We can save all installed package dependencies into a file.

Run:

```bash
pip freeze > requirements.txt
```

This creates a `requirements.txt` file containing the installed packages and their versions.

Example:

```text
fastapi==0.x.x
pydantic==2.x.x
uvicorn==0.x.x
```

The actual versions will depend on the installed packages.

If another developer wants to install the same dependencies, they can run:

```bash
pip install -r requirements.txt
```

This is useful when sharing projects with other developers.

# 4. Quick Revision

| Term | Meaning |
|---|---|
| FastAPI | Python framework for building APIs |
| Virtual Environment | Isolated Python environment |
| venv | Built-in Python module to create virtual environments |
| pip | Python package installer |
| FastAPI Package | Used to develop APIs |
| Uvicorn | Runs the FastAPI application |
| Pydantic | Validates and parses data |
| requirements.txt | Stores project dependencies |

## Practical Task

Create a project named `student_api`.

Complete the following steps:

1. Create a project folder.
2. Create a virtual environment.
3. Activate the virtual environment.
4. Install FastAPI.
5. Install Uvicorn.
6. Install Pydantic.
7. Verify the installed packages using `pip list`.
8. Generate the `requirements.txt` file.

**Next Section:** Creating our first FastAPI application – Health Check API, running the server, and testing our API.
