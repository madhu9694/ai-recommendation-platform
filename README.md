# CineMatch – AI Recommendation Platform

An AI-powered movie recommendation platform built using Python, FastAPI, PostgreSQL, and Machine Learning.

## Features

- User registration and authentication
- Password hashing using bcrypt
- JWT-based authentication
- Browse movies
- Search movies by title
- Submit movie ratings
- View personal rating history
- RESTful API architecture
- Automated API testing using Pytest

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT, bcrypt
- **Validation:** Pydantic
- **Testing:** Pytest, HTTPX
- **Dataset:** MovieLens 100K

## Project Structure

```text
arp/
├── app/
│   ├── database/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   └── models.py
├── data/
├── notebooks/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/register | Register a user |
| POST | /auth/login | Login and receive JWT |
| GET | /auth/me | Get current user |
| GET | /movies | List movies |
| GET | /movies/{id} | Get movie details |
| GET | /movies/search | Search movies |
| POST | /ratings | Submit a rating |
| GET | /users/me/ratings | View personal ratings |

## Running Locally

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your `.env` file with your PostgreSQL database URL.
5. Start the server:

```bash
python -m uvicorn main:app --reload
```

6. Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

```bash
python -m pytest -v
```

## Project Status

Backend APIs, authentication, database integration, and initial automated tests completed.

Machine learning recommendation functionality is under development.
