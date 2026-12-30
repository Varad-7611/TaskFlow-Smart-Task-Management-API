# 🚀 TaskFlow – Smart Task Management API

A lightweight and efficient RESTful Task Management API built using **Python, FastAPI, SQLite, SQLAlchemy, and Redis Cloud**.

TaskFlow allows users to create, retrieve, update, and delete tasks while using Redis Cloud caching to reduce repeated database queries and improve API performance.

## ✨ Features

- **CRUD Operations:** Create, read, update, and delete tasks.
- **SQLite Database:** Persistent storage for task information.
- **Redis Cloud Caching:** Cache frequently requested task data.
- **Cache Expiration:** Automatically expire cached data using TTL.
- **Cache Invalidation:** Remove outdated cache entries when tasks change.
- **RESTful API:** Well-structured API endpoints.
- **Swagger Documentation:** Interactive API testing using FastAPI Swagger UI.
- **SQLAlchemy ORM:** Simplified database interactions.
- **Redis Connection Status:** Check Redis Cloud connectivity through an API endpoint.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLite | Database storage |
| SQLAlchemy | Object Relational Mapping |
| Redis Cloud | Data caching |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| python-dotenv | Environment variable management |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["Client / API Request"] --> B["FastAPI Backend"]

    B --> C{"Redis Cloud Cache"}

    C -->|"Cache Hit"| D["Return Cached Data"]

    C -->|"Cache Miss"| E["SQLAlchemy ORM"]

    E --> F[("SQLite Database")]

    F --> G["Fetch Task Data"]

    G --> H["Store Data in Redis"]

    H --> D

    B --> I["CRUD Operations"]

    I --> E

    I --> J["Cache Invalidation"]

    J --> C

    D --> K["API Response"]
```

## 📁 Project Structure

```text
TaskFlow/
│
├── main.py              # FastAPI application and API endpoints
├── database.py          # SQLite database connection
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic validation schemas
├── crud.py              # Database CRUD operations
├── redis_client.py      # Redis Cloud connection and caching
│
├── requirements.txt     # Project dependencies
├── .env                 # Environment variables
├── .gitignore           # Git ignored files
│
└── tasks.db             # SQLite database (auto-generated)
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/TaskFlow.git
```

### 2. Navigate to the Project Directory

```bash
cd TaskFlow
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.\venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Redis Cloud

Create a `.env` file in the project root directory.

```env
REDIS_URL=rediss://default:YOUR_PASSWORD@YOUR_HOST:YOUR_PORT
```

Replace the placeholder values with your actual Redis Cloud connection details. Use the connection URL and protocol provided by your Redis Cloud database.

**Note:** Keep your Redis credentials private. Never upload your `.env` file to GitHub.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

The SQLite database and tables will be created automatically when the application starts.

## 🔗 API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/redis-status` | Check Redis connection |
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a specific task |
| PUT | `/tasks/{task_id}` | Update an existing task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## 🧪 API Documentation

After starting the server, access the interactive Swagger documentation.

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

**ReDoc:**

```text
http://127.0.0.1:8000/redoc
```

## 📌 Example API Requests

### Create a Task

**POST** `/tasks`

```json
{
    "title": "Learn Redis Cloud",
    "description": "Build a FastAPI project with Redis caching"
}
```

### Get All Tasks

**GET** `/tasks`

### Get a Specific Task

**GET** `/tasks/1`

### Update a Task

**PUT** `/tasks/1`

```json
{
    "completed": true
}
```

### Delete a Task

**DELETE** `/tasks/1`

## ⚡ Redis Caching Workflow

TaskFlow uses Redis Cloud to improve data retrieval efficiency.

1. A client sends a request to retrieve tasks.
2. FastAPI checks Redis Cloud for cached data.
3. If a cache hit occurs, the cached response is returned directly.
4. If a cache miss occurs, data is retrieved from SQLite.
5. The retrieved data is stored in Redis with a 60-second expiration time.
6. When a task is created, updated, or deleted, the relevant cached entries are invalidated.
7. The next request fetches fresh data from SQLite.

### Redis Cache Keys

| Redis Key | Purpose |
|---|---|
| `all_tasks` | Stores all task records |
| `task:1` | Stores task information for ID 1 |
| `task:2` | Stores task information for ID 2 |

**Cache Expiration:** 60 seconds (TTL).

## 🗄️ Database Structure

SQLite is used for permanent task storage.

### Tasks Table

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Unique task identifier |
| title | String | Task title |
| description | String | Task description |
| completed | Boolean | Task completion status |

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `REDIS_URL` | Redis Cloud connection URL |

## 🎯 Learning Objectives

- Understand REST API development using FastAPI.
- Implement CRUD operations with SQLite.
- Work with SQLAlchemy ORM.
- Understand Redis caching mechanisms.
- Implement cache expiration using TTL.
- Implement cache invalidation.
- Connect Python applications to cloud-hosted Redis databases.
- Understand the role of caching in backend performance optimization.

## 🚀 Future Improvements

- Add user authentication and authorization.
- Implement task categories and priorities.
- Add pagination and search functionality.
- Implement background task processing.
- Add automated unit and integration tests.
- Add Docker support for deployment.


---

⭐ If you find this project useful, consider giving it a star!

**Built with Python ❤️ and Redis.**
