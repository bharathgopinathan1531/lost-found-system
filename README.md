Lost & Found Management System

Project Overview

The Lost & Found Management System is a FastAPI-based backend application that helps users manage lost items, found items, claims, matching, and reporting.

The system provides secure APIs for item tracking and claim approval workflows.

---

Features

Authentication

- User Registration
- User Login
- JWT Authentication

Lost Items

- Create Lost Item
- View Lost Items
- Update Lost Item
- Delete Lost Item

Found Items

- Create Found Item
- View Found Items
- Update Found Item
- Delete Found Item

Claims Management

- Create Claim
- View Claims
- Approve Claim
- Reject Claim

Matching System

- Match Lost Items with Found Items

Reports

- Generate Reports
- View Statistics

---

Bonus Features

- Pagination
- API Versioning (/api/v1)
- Docker Support
- Pytest Unit Testing
- Background Tasks
- Email Notification Structure

---

Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Docker
- Pytest

---

Installation

git clone <repository-url>
cd lost_found_system

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

Run Server

uvicorn app.main:app --reload

Swagger Documentation

http://127.0.0.1:8000/docs

---

Running Tests

pytest -v

Expected Output

4 passed

---

Database

SQLite database:

lost_found.db

Schema script:

schema.sql

---

Project Structure

app/
├── models/
├── schemas/
├── routes/
├── services/
├── tests/
├── database.py
├── dependencies.py
├── security.py
└── main.py

---

Author

Bharath G