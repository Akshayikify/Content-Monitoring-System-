# Content Monitoring & Flagging System

A backend system built using **Django + Django REST Framework** that monitors content based on user-defined keywords, generates flags for matches, and supports a review workflow with suppression logic.

---

## Project Overview

This project ingests content from a dataset, matches it against user-defined keywords, assigns scores based on match quality, and allows human reviewers to classify results.

A key feature of this system is **suppression logic**, which ensures that content marked as *irrelevant* does not reappear unless the underlying content changes.

---

## Core Features

- Keyword management via API  
- Content ingestion using a mock JSON dataset  
- Keyword-content matching with scoring  
- Flag generation system  
- Review workflow (pending / relevant / irrelevant)  
- Suppression logic based on content updates  
- Filterable API endpoints  

---

## Tech Stack

- Backend: Django, Django REST Framework  
- Database: SQLite  
- Language: Python  
- Architecture: Service Layer Pattern  

---

## Project Structure
```
DJANGO_ASSIGNMENT/
│
├── content/
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   └── migrations/
│
├── data/
│   └── mock_data.json
│             
│
├── drf_main/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── flags/
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   └── migrations/
│
├── keywords/
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   └── migrations/
│
├── services/
│   ├── __init__.py
│   ├── matcher.py
│   ├── scanner.py
│   └── suppression.py
│
├── db.sqlite3
├── manage.py
├── README.md
└── requirements.txt
```


---

## Setup Instructions

### 1. Clone the repository

### 2. Create virtual environment
- python -m venv venv
- venv\Scripts\activate 

### 3. Install dependencies
- pip install -r requirements.txt

### 4. Run migrations
- python manage.py makemigrations
- python manage.py migrate

### 5. Run server
- python manage.py runserver


---

## API Endpoints

### Keywords
- `POST /keywords/` → Create keyword  
- `GET /keywords/` → List keywords  

Example:
{
"name": "django"
}


---

### Scan Content
- `POST /scan/` → Trigger scan  

---

### Flags
- `GET /flags/` → List all flags  
- `GET /flags/?status=pending` → Filter by status  
- `GET /flags/?keyword=django` → Filter by keyword  

---

### Update Flag (Review)
- `PATCH /flags/{id}/`  

Example:
{
"status": "irrelevant"
}

---

## Matching Logic

- Exact keyword match in title → 100  
- Partial match in title → 70  
- Match only in body → 40  

---

## Suppression Logic

If a flag is marked as **irrelevant**, it will not reappear in future scans unless the content is updated.

### Rule:
- If status is not irrelevant → allow flag  
- If status is irrelevant:
  - Only recreate if:
    content.last_updated > last_reviewed_at

---

## Testing Workflow

1. Create keywords  
2. Run scan  
3. View flags  
4. Mark flag as irrelevant  
5. Run scan again → flag should not appear  
6. Update content timestamp → flag should reappear  

---