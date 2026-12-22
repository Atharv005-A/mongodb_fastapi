# Python FastAPI – CRUD Operations

# 1. Understanding APIs

## 1.1 What is an API?

API stands for **Application Programming Interface**.

An API allows two different applications to communicate and exchange data with each other.

For example:

- When we open a weather application, it requests weather information from a server.
- When we log in to Instagram, the application sends our login details to a server for verification.
- When we make an online payment, the payment application communicates with a payment gateway through an API.

**In simple words:** An API acts as a bridge between two applications.

### Real-World Example

Imagine a restaurant:

1. Customer (Client) places an order.
2. Waiter (API) takes the order to the kitchen.
3. Kitchen (Server) prepares the food.
4. Waiter brings the food (Response) back to the customer.

Similarly, an API accepts requests from clients, communicates with the server, and returns responses.

## 1.2 How Does an API Work?

The basic communication process:

1. Client sends a request to the API.
2. API receives and processes the request.
3. Server performs the required operation.
4. Server sends a response.
5. Client displays or uses the received data.

**Example:**

A client requests student information:

`GET /students/1`

The API processes the request and returns:

```json
{
    "id": 1,
    "name": "Rahul",
    "course": "MCA"
}
```

## 1.3 Main Components of an API

An API request generally contains the following components:

### 1. HTTP Method

Defines what operation we want to perform.

Examples:
- GET – Retrieve data
- POST – Create data
- PUT – Replace existing data
- PATCH – Partially update data
- DELETE – Delete data

### 2. URL (Endpoint)

An endpoint is the URL through which we access a particular API resource.

Example:

`http://localhost:8000/students`

Here:
- `http://localhost:8000` – Server address
- `/students` – API endpoint

### 3. Headers

Headers contain additional information about the request or response.

For example:

```http
Content-Type: application/json
Authorization: Bearer your_token
```

Common headers:

| Header | Purpose |
|---|---|
| Content-Type | Specifies the format of request data |
| Authorization | Sends authentication information |
| Accept | Specifies the response format expected by the client |

### 4. Request Parameters

Parameters are additional values passed to an API to specify which data we need or how the data should be processed.

There are three commonly used types:

**A. Path Parameters**

Values passed directly inside the URL.

Example:

`GET /students/10`

Here, `10` is the student ID.

**B. Query Parameters**

Values passed after `?` in the URL.

Example:

`GET /students?course=MCA&year=2026`

Here:
- `course=MCA`
- `year=2026`

Query parameters are commonly used for searching, filtering, sorting, and pagination.

**C. Request Body**

Data sent inside the request, generally while creating or updating records.

Example:

```json
{
    "name": "Rahul",
    "course": "MCA",
    "age": 24
}
```

The request body is commonly used with POST, PUT, and PATCH methods.

### 5. Response

A response is the data returned by the server after processing a request.

Example:

```json
{
    "message": "Student created successfully",
    "student_id": 1
}
```

A response generally contains:
- Status Code
- Response Headers
- Response Body

## 1.4 HTTP Methods and Their Use Cases

HTTP methods define what action we want the server to perform.

| Method | Purpose | Example |
|---|---|---|
| GET | Retrieve data | Get all students |
| POST | Create new data | Add a new student |
| PUT | Replace existing data | Replace student details |
| PATCH | Update specific fields | Update only student email |
| DELETE | Remove data | Delete a student |

### Understanding Each Method

**1. GET – Fetch Data**

Used to retrieve information from the server.

Example:

`GET /students`

Returns the list of all students.

**2. POST – Create Data**

Used to insert new information into the server.

Example:

`POST /students`

Request Body:

```json
{
    "name": "Rahul",
    "course": "MCA"
}
```

**3. PUT – Update Entire Record**

Used to replace an existing resource with new information.

Example:

`PUT /students/1`

Request Body:

```json
{
    "name": "Amit",
    "course": "MBA"
}
```

**4. PATCH – Update Partial Data**

Used when we want to update only specific fields without replacing the entire record.

Example:

`PATCH /students/1`

Request Body:

```json
{
    "course": "MCA"
}
```

Only the course will be updated.

**5. DELETE – Delete Data**

Used to remove an existing record.

Example:

`DELETE /students/1`

Deletes the student whose ID is 1.

## 1.5 HTTP Status Codes

Status codes tell us whether an API request was successful or encountered an error.

They are divided into five categories:

| Code Range | Category | Meaning |
|---|---|---|
| 1xx | Informational | Request received |
| 2xx | Success | Request completed successfully |
| 3xx | Redirection | Further action required |
| 4xx | Client Error | Problem with the request |
| 5xx | Server Error | Problem on the server |

### Important Status Codes

| Status Code | Meaning | When to Use |
|---|---|---|
| 200 | OK | Request successful |
| 201 | Created | New record created |
| 204 | No Content | Successful request without response body |
| 400 | Bad Request | Invalid request |
| 401 | Unauthorized | Authentication required or invalid |
| 403 | Forbidden | User does not have permission |
| 404 | Not Found | Requested resource does not exist |
| 405 | Method Not Allowed | HTTP method not supported by endpoint |
| 422 | Unprocessable Entity | Request validation failed |
| 500 | Internal Server Error | Unexpected server-side error |

### Example

Suppose we request:

`GET /students/100`

If student ID 100 does not exist, the API should return:

```json
{
    "detail": "Student not found"
}
```

Status Code: `404 Not Found`

## 1.6 Quick Revision

Before moving forward, remember:

- API allows applications to communicate.
- HTTP methods define the operation.
- URL identifies the API endpoint.
- Headers provide additional request or response information.
- Path parameters identify specific resources.
- Query parameters help filter or customize requests.
- Request body carries data to the server.
- Response contains the result returned by the server.
- Status codes indicate the result of an API request.

**Example to Remember:**

| Operation | Method | Endpoint |
|---|---|---|
| Get all students | GET | `/students` |
| Get one student | GET | `/students/1` |
| Add student | POST | `/students` |
| Update student | PUT | `/students/1` |
| Partially update student | PATCH | `/students/1` |
| Delete student | DELETE | `/students/1` |

**Next Section:** Introduction to FastAPI – What is FastAPI, why do we use it, and how does it help us build APIs using Python?
