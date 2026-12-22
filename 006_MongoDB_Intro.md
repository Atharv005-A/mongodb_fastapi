# FastAPI with MongoDB – CRUD Operations

## 1. Introduction to MongoDB

### 1.1 What is MongoDB?

MongoDB is a **NoSQL database** used to store and manage data.

Unlike traditional relational databases such as MySQL, MongoDB does not store data in tables and rows. Instead, it stores data in the form of documents.

MongoDB stores documents in a format called **BSON (Binary JSON)**.

**Example:** A student record in MongoDB:

```json
{
    "name": "Amit Sharma",
    "email": "amit@gmail.com",
    "course": "MCA",
    "age": 24
}
```

Each student record is stored as a separate document.

### 1.2 What is NoSQL?

NoSQL stands for **Not Only SQL**.

It refers to databases that do not follow the traditional relational table-based structure.

NoSQL databases are useful when applications need flexible data structures and need to handle different types of data.

Some popular NoSQL databases are:

- MongoDB
- Redis
- Cassandra
- Amazon DynamoDB

### 1.3 SQL vs NoSQL

| SQL Database (MySQL) | NoSQL Database (MongoDB) |
|---|---|
| Stores data in tables | Stores data in collections |
| Data is stored in rows | Data is stored in documents |
| Uses predefined table structure | Supports flexible document structures |
| Uses SQL queries | Uses MongoDB operations |
| Example: MySQL | Example: MongoDB |

**Example:**

In MySQL, student data is stored in a table:

| id | name | email | course |
|---|---|---|---|
| 1 | Amit | amit@gmail.com | MCA |
| 2 | Rahul | rahul@gmail.com | BCA |

In MongoDB, the same data is stored as documents inside a collection:

```json
{
    "name": "Amit",
    "email": "amit@gmail.com",
    "course": "MCA"
}
```

```json
{
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "course": "BCA"
}
```

### 1.4 Important MongoDB Terminologies

Before working with MongoDB, understand these three important terms:

**1. Database**

A database is a container used to store related collections.

Example: `student_db`

**2. Collection**

A collection is a group of related documents.

It is similar to a table in MySQL.

Example: `students`

**3. Document**

A document is an individual record stored inside a collection.

It is similar to a row in MySQL.

Example:

```json
{
    "_id": "unique_id",
    "name": "Amit",
    "email": "amit@gmail.com",
    "course": "MCA"
}
```

### 1.5 MongoDB Structure

The MongoDB structure looks like this:

```text
MongoDB
   |
   └── Database: student_db
          |
          └── Collection: students
                 |
                 ├── Document 1
                 |      ├── name: Amit
                 |      ├── email: amit@gmail.com
                 |      └── course: MCA
                 |
                 └── Document 2
                        ├── name: Rahul
                        ├── email: rahul@gmail.com
                        └── course: BCA
```

### 1.6 What is `_id` in MongoDB?

Every document in MongoDB has a unique identifier called `_id`.

- MongoDB automatically generates `_id` when we insert a document without providing one.
- It is used to uniquely identify each document.
- By default, MongoDB generates `_id` as an ObjectId.

Example:

```json
{
    "_id": "674abc1234567890abcdef12",
    "name": "Amit",
    "email": "amit@gmail.com",
    "course": "MCA"
}
```

**Remember:**

- Database → Contains collections.
- Collection → Contains documents.
- Document → Contains individual records.
- `_id` → Uniquely identifies each document.

