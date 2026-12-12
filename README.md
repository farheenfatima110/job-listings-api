# Job Listings API

A RESTful backend built with **FastAPI** to manage job listings.
The application demonstrates all four core HTTP methods — GET, POST, PUT and DELETE —
and is containerized with Docker and published to Docker Hub.

**Docker Hub:** https://hub.docker.com/r/farheends/job-listings-api

![Swagger UI showing all Job Listings API endpoints](docs/swagger-ui.png)

---

## Tech Stack

- Python 3.11
- FastAPI
- Uvicorn (ASGI server)
- Pydantic (data validation)
- Docker

---

## Project Structure

```
job-listings-api/
├── app/
│   └── main.py          # FastAPI app: data model and all endpoints
├── docs/
│   └── swagger-ui.png   # Screenshot of the interactive API docs
├── Dockerfile           # Builds the container image
├── .dockerignore
├── requirements.txt     # Python dependencies
└── README.md
```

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

> **Note:** Jobs are stored in memory, so any jobs you add, update or delete are reset
> to the two sample jobs whenever the server or container restarts.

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

All six fields are required when creating or updating a job.

---

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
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

## Example Requests

The easiest way to try the API is the Swagger UI at `/docs`: open an endpoint,
click **Try it out**, then **Execute**. The same requests with `curl`
(macOS / Linux terminal or Git Bash on Windows):

**Get all jobs**

```bash
curl http://localhost:8000/jobs
```

**Create a job**

```bash
curl -X POST http://localhost:8000/jobs \
  -H "Content-Type: application/json" \
  -d '{"id": 3, "title": "Backend Developer", "company": "Arbisoft", "location": "Lahore", "skills": "Python, FastAPI", "posted_date": "2026-12-01"}'
```

**Update a job** (the `id` in the body must match the `id` in the URL)

```bash
curl -X PUT http://localhost:8000/jobs/3 \
  -H "Content-Type: application/json" \
  -d '{"id": 3, "title": "Senior Backend Developer", "company": "Arbisoft", "location": "Lahore", "skills": "Python, FastAPI, Docker", "posted_date": "2026-12-01"}'
```

**Delete a job**

```bash
curl -X DELETE http://localhost:8000/jobs/3
```

---

## Error Handling

- `404 Not Found` — returned when a job ID does not exist
- `400 Bad Request` — returned when creating a job with a duplicate ID, or when the `id` in a PUT body does not match the `id` in the URL
- `422 Unprocessable Entity` — returned automatically by FastAPI when the request body is invalid (for example, a missing field) or when the job ID in the URL is not a number (for example, `/jobs/abc`)

---

## Author

**Farheen Fatima**<br>
BS Computer Science — Ilma University, Karachi
