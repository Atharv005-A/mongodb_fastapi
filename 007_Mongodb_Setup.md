## 2. MongoDB Setup and Installation

In this section, we will install MongoDB on Windows, verify the installation, connect to the MongoDB server and create our first database.

### 2.1 Software Required

We need the following software:

1. **MongoDB Community Server** – Runs the MongoDB database locally.
2. **MongoDB Compass** – GUI application to manage databases and collections.
3. **MongoDB Shell (mongosh)** – Allows us to interact with MongoDB using commands.

### 2.2 Check Whether MongoDB Is Already Installed

Before installing MongoDB, let's check whether it is already installed on the system.

**Step 1: Check MongoDB Server**

1. Open Command Prompt or PowerShell.
2. Execute the following command:

```bash
mongod --version
```

If MongoDB is installed and configured in PATH, it will display the installed version.

Example:

```text
db version v9.0.x
```

If you get the following error:

```text
'mongod' is not recognized as an internal or external command
```

It may mean MongoDB is not installed or its installation directory is not added to PATH.

You can also check the default installation directory:

```text
C:\Program Files\MongoDB\Server\
```

If a version folder exists, open it and check the `bin` folder for `mongod.exe`.

**Step 2: Check MongoDB Service**

1. Press `Windows + R`.
2. Type `services.msc`.
3. Press Enter.
4. Search for **MongoDB Server** or **MongoDB** in the services list.
5. Check its status.

If the service is running, MongoDB Server is already running.

**Step 3: Check MongoDB Compass**

1. Open Windows Search.
2. Search for `MongoDB Compass`.
3. If the application appears, it is already installed.
4. Open it and check whether it launches successfully.

**Step 4: Check MongoDB Shell**

Open Command Prompt and execute:

```bash
mongosh --version
```

If installed, it will display the MongoDB Shell version.

If the command is not recognized, MongoDB Shell may not be installed or may not be configured in PATH.

**Important:** MongoDB Server, MongoDB Compass and MongoDB Shell are separate components. Having one installed does not necessarily mean the others are installed.

### 2.3 Install MongoDB Community Server

MongoDB Community Server is the database server that stores and manages our data.

**Step 1: Download MongoDB**

1. Open the official MongoDB Download Center:

   https://www.mongodb.com/try/download/community

2. Select the following options:

| Option | Selection |
|---|---|
| Version | Latest stable version |
| Platform | Windows |
| Package | MSI |

3. Click **Download**.

**Step 2: Run the Installer**

1. Open the downloaded `.msi` file.
2. Accept the license agreement.
3. Select **Complete** installation.
4. Click Next.

**Step 3: Configure MongoDB Service**

During installation, you will see the Service Configuration screen.

Keep the following settings:

- Select **Install MongoD as a Service**.
- Select **Run service as Network Service user**.
- Keep the default service name as `MongoDB`.
- Keep the default data and log directory locations.

This allows MongoDB to run as a Windows service.

**Step 4: Install MongoDB Compass**

During the installation process, you will see an option:

`Install MongoDB Compass`

Keep this option selected.

Click **Next → Install** and wait for the installation to complete.

### 2.4 Install MongoDB Shell (mongosh)

MongoDB Shell is a command-line tool used to interact with MongoDB.

**Note:** MongoDB Shell is not included with the MongoDB Community Server installer by default. We need to install it separately.

**Step 1: Download mongosh**

1. Open the official MongoDB Shell download page:

   https://www.mongodb.com/try/download/shell

2. Select:

| Option | Selection |
|---|---|
| Platform | Windows 64-bit (10+) |
| Package | MSI |

3. Click Download.

**Step 2: Install mongosh**

1. Open the downloaded MSI file.
2. Follow the installation wizard.
3. Complete the installation.

**Step 3: Verify Installation**

Open a new Command Prompt or PowerShell window and execute:

```bash
mongosh --version
```

If installed successfully, it will display the installed version.

### 2.5 Verify MongoDB Installation

After completing the installation, let's verify all components.

**1. Check MongoDB Server**

```bash
mongod --version
```

**2. Check MongoDB Shell**

```bash
mongosh --version
```

**3. Check MongoDB Compass**

Open Windows Search and launch MongoDB Compass.

If it opens successfully, the installation is complete.

**4. Check MongoDB Service**

1. Open `services.msc`.
2. Find the MongoDB service.
3. Check whether its status is Running.

If it is stopped:

- Right-click on MongoDB.
- Click Start.

Alternatively, open Command Prompt as Administrator and execute:

```bash
net start MongoDB
```

If the service is already running, Windows may display a message indicating that it has already been started.

### 2.6 Connect MongoDB Compass to MongoDB Server

Now that MongoDB Server is running, let's connect to it using MongoDB Compass.

**Step 1: Open MongoDB Compass**

Open MongoDB Compass from Windows Search.

**Step 2: Enter Connection String**

On the connection screen, enter:

```text
mongodb://localhost:27017/
```

Click **Connect**.

If the connection is successful, you will see the available databases.

**Understanding the Connection String**

- `mongodb://` – MongoDB connection protocol.
- `localhost` – MongoDB is running on our local computer.
- `27017` – Default MongoDB server port.

### 2.7 Create a Database

Let's create a database for our Student Management application.

Follow these steps:

1. Open MongoDB Compass.
2. Click **Create Database**.
3. Enter the following details:

| Field | Value |
|---|---|
| Database Name | `student_db` |
| Collection Name | `students` |

4. Click **Create Database**.

Our database and collection are now ready.

### 2.8 Insert a Document Using MongoDB Compass

Let's insert our first student record.

1. Open `student_db`.
2. Open the `students` collection.
3. Click **Add Data**.
4. Select **Insert Document**.
5. Enter the following JSON:

```json
{
    "name": "Amit Sharma",
    "email": "amit@gmail.com",
    "course": "MCA",
    "age": 24
}
```

6. Click **Insert**.

MongoDB will automatically generate an `_id` for this document.

### 2.9 View Documents

After inserting the document:

1. Open the `students` collection.
2. Go to the **Documents** tab.
3. You will see the inserted student record.

You can insert another document:

```json
{
    "name": "Rahul Patil",
    "email": "rahul@gmail.com",
    "course": "BCA",
    "age": 22
}
```

Now the collection contains two student documents.

### 2.10 MongoDB Shell Commands

MongoDB Shell (`mongosh`) allows us to interact with MongoDB using commands.

Open Command Prompt or PowerShell and execute:

```bash
mongosh
```

If the connection is successful, you will enter the MongoDB shell.

**Useful MongoDB commands:**

**1. Show all databases**

```javascript
show dbs
```

**2. Select a database**

```javascript
use student_db
```

**3. Show collections**

```javascript
show collections
```

**4. Display all student documents**

```javascript
db.students.find()
```

**5. Display documents in a readable format**

```javascript
db.students.find().pretty()
```

**6. Insert a student document**

```javascript
db.students.insertOne({
    name: "Priya",
    email: "priya@gmail.com",
    course: "MCA",
    age: 23
})
```

### 2.11 Verify Your Setup

Before moving to FastAPI integration, make sure:

- [ ] MongoDB Community Server is installed.
- [ ] MongoDB Server service is running.
- [ ] MongoDB Compass is installed and opens successfully.
- [ ] MongoDB Shell is installed.
- [ ] MongoDB Compass connects using `mongodb://localhost:27017/`.
- [ ] Database `student_db` is created.
- [ ] Collection `students` is created.
- [ ] At least one student document is inserted.
- [ ] You can view documents in MongoDB Compass.

**Important:** MongoDB does not require us to create a fixed table structure before inserting documents. Documents in the same collection can contain different fields.
