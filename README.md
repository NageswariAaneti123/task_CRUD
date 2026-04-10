# Task Manager REST API

## Overview
This project is a simple Task Manager REST API built using Django and Django REST Framework. It demonstrates backend development skills including API design, CRUD operations, validation, and clean code structure.

The API allows users to:
- Create tasks
- View all tasks
- Update task status
- Delete tasks

---

## Tech Stack

### Backend
- Python
- Django
- Django REST Framework

### Database
- SQLite (default Django database)

---

## Features

- RESTful API design
- Create, Read, Update, Delete (CRUD) operations
- UUID-based task identification
- JSON request and response handling
- Basic validation and error handling

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | /api/tasks/              | Get all tasks |
| POST   | /api/tasks/create/      | Create a task |
| PATCH  | /api/tasks/{id}/        | Update task |
| DELETE | /api/tasks/{id}/delete/ | Delete task |

---

## Task Data Model

| Field      | Type     |
|------------|----------|
| id         | UUID     |
| title      | String   |
| completed  | Boolean  |
| created_at | DateTime |

---

## Setup Instructions

### 1. Clone Repository
git clone <your-repo-link>  
cd taskproject

### 2. Create Virtual Environment
python -m venv venv  
venv\Scripts\activate  

### 3. Install Dependencies
pip install django djangorestframework  

### 4. Run Migrations
python manage.py makemigrations  
python manage.py migrate  

### 5. Start Server
python manage.py runserver  

---

## Access API

Base URL: http://127.0.0.1:8000/api/tasks/  

---

## Testing

You can test the API using:
- Postman
- cURL
- Django REST Framework browser interface

---

## Sample Requests

### Create Task
POST /api/tasks/create/
```json
{
  "title": "Learn Django REST Framework"
}
