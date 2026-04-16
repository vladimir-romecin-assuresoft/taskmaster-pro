# 🚀 TaskMaster Pro

## 📌 Overview

**TaskMaster Pro** is a backend MVP for a task management SaaS application.
It was built using an **AI-first development approach with Cursor AI**, focusing on generating a clean, scalable, and production-ready architecture with minimal manual coding.

The application provides a RESTful API to manage tasks, including creation, retrieval, updates, deletion, and filtering by status.

---

## 🎯 Project Goals

* Build a professional backend using **Clean Architecture**
* Demonstrate **AI-assisted development (Cursor AI)**
* Implement **robust CRUD operations**
* Ensure **data validation and error handling**
* Provide **test coverage**
* Deliver a scalable MVP structure

---

## 🧠 AI-Driven Development Approach

This project was primarily developed using **Cursor AI**, leveraging:

* **Composer (Cmd + I)** → Generate code and architecture
* **Chat (Cmd + L)** → Define rules and improve design
* Iterative prompting → Refine code quality and structure

Less than **10% of the code was written manually**, with most logic generated and refined through AI prompts.

---

## 🏗️ Architecture

The project follows **Clean Architecture principles**, separating responsibilities into distinct layers:

```id="9x91d8"
app/
├── routers/        # API endpoints (presentation layer)
├── services/       # Business logic
├── repositories/   # Data access layer
├── models.py       # Database models (SQLAlchemy)
├── schemas.py      # Data validation (Pydantic)
├── database.py     # DB connection
```

### 🔄 Flow

```id="0b2h39"
Client → Router → Service → Repository → Database
```

---

## 🛠️ Tech Stack

* **Framework:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **Validation:** Pydantic
* **Testing:** Pytest
* **Server:** Uvicorn
* **IDE:** Cursor AI

---

## 📦 Features

### ✅ Task Management

* Create tasks
* Retrieve all tasks
* Retrieve task by ID
* Update tasks
* Delete tasks

### 🔍 Filtering

* Filter tasks by status:

  * `pending`
  * `completed`

### 🛡️ Validation & Error Handling

* Input validation via Pydantic
* Proper HTTP status codes
* Centralized error handling

### 🧪 Testing

* Unit tests using Pytest
* Covers endpoints and edge cases

---

## 🗄️ Data Model

The application uses a simple task model:

```id="vsk9xn"
Task:
- id: integer (primary key)
- title: string (required)
- description: string (optional)
- status: enum (pending, completed)
- created_at: datetime
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash id="2cfyy7"
git clone https://github.com/your-username/taskmaster-pro.git
cd taskmaster-pro
```

---

### 2. Create virtual environment

```bash id="5a7l0z"
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```bash id="z8fx95"
pip install -r requirements.txt
```

---

### 4. Run the application

```bash id="1mxudn"
uvicorn main:app --reload
```

---

### 5. Access API documentation

```text id="kqdnfe"
http://127.0.0.1:8000/docs
```

FastAPI provides an interactive Swagger UI to test endpoints.

---

## 📡 API Endpoints

| Method | Endpoint         | Description            |
| ------ | ---------------- | ---------------------- |
| POST   | `/tasks/`        | Create a task          |
| GET    | `/tasks/`        | Get all tasks          |
| GET    | `/tasks/{id}`    | Get task by ID         |
| PUT    | `/tasks/{id}`    | Update a task          |
| DELETE | `/tasks/{id}`    | Delete a task          |
| GET    | `/tasks/filter/` | Filter tasks by status |

---

## 🧪 Running Tests

```bash id="yyhcdv"
pytest
```

---

## 🤖 AI Prompts Used

### 1. Project Rules

```text id="krqz53"
Generate rules for this project:
- Use Clean Architecture
- Use type hints
- Include docstrings
- Apply FastAPI best practices
```

---

### 2. Data Modeling

```text id="g4yxda"
Create a data model using FastAPI, SQLAlchemy, and SQLite for a task app.
```

---

### 3. CRUD & Business Logic

```text id="2qhy2t"
Generate API endpoints with validation, error handling, and filtering by status.
```

---

### 4. Testing

```text id="d5z7gu"
Generate pytest unit tests for all endpoints including edge cases.
```

---

## 🐛 Debugging with AI (Video Requirement)

A short video demonstrates how Cursor AI was used to:

* Identify a bug in the API
* Explain the issue
* Automatically generate a fix

---

## 🔐 Future Improvements

* JWT Authentication
* Role-based access control
* PostgreSQL integration
* Docker containerization
* CI/CD pipeline
* Multi-tenant SaaS support

---

## 📦 Deliverables

* ✅ Source code (GitHub repository)
* ✅ `.cursorrules` file
* ✅ README.md (this file)
* ✅ Video demonstrating AI-assisted debugging

---

## 🧠 Learnings

This project highlights:

* The power of **AI-assisted backend development**
* How to design scalable systems using **Clean Architecture**
* Effective **prompt engineering for code generation**
* Rapid MVP development with modern tools

---

## 📄 License

MIT License

---

## ⭐ Final Thoughts

TaskMaster Pro demonstrates a shift from traditional coding to **AI-orchestrated development**, where the developer focuses on **design, prompts, and architecture**, while the AI handles implementation.
