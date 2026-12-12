# Job Listings API

A RESTful backend built with **FastAPI** to manage job listings.
The application demonstrates all four core HTTP methods — GET, POST, PUT and DELETE —
and is containerized with Docker and published to Docker Hub.

**Docker Hub:** https://hub.docker.com/r/farheends/job-listings-api

---

## Tech Stack

- Python 3.11
- FastAPI
- Uvicorn (ASGI server)
- Pydantic (data validation)
- Docker

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/jobs` | Get all job listings |
| GET | `/jobs/{job_id}` | Get a single job by ID |
| POST | `/jobs` | Create a new job listing |
| PUT | `/jobs/{job_id}` | Update an existing job |
| DELETE | `/jobs/{job_id}` | Delete a job listing |

Interactive API documentation is available at `/docs` (Swagger UI).

---

## Data Model

```json
{
  "id": 1,
  "title": "Data Analyst",
  "company": "Systems Ltd",
  "location": "Karachi",
  "skills": "Python, SQL",
  "posted_date": "2026-11-10"
}
```

---

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: http://127.0.0.1:8000/docs

---

## Run with Docker

Pull the image from Docker Hub:

```bash
docker pull farheends/job-listings-api:latest
docker run -d -p 8000:8000 farheends/job-listings-api:latest
```

Or build it locally:

```bash
docker build -t job-listings-api .
docker run -d -p 8000:8000 --name job-api job-listings-api
```

Open: http://localhost:8000/docs

---

## Error Handling

- `404 Not Found` — returned when a job ID does not exist
- `400 Bad Request` — returned when creating a job with a duplicate ID
- `422 Unprocessable Entity` — returned automatically by Pydantic when the request body is invalid

---

## Author

**Farheen Fatima**
BS Computer Science — Ilma University, Karachi