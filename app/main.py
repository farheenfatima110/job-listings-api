"""
Job Listings API
A FastAPI backend to manage job listings using GET, POST, PUT and DELETE.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Job Listings API", version="1.0")


# Data model - FastAPI validates incoming data against this
class Job(BaseModel):
    id: int
    title: str
    company: str
    location: str
    skills: str
    posted_date: str


# In-memory storage with two sample jobs
jobs = [
    {"id": 1, "title": "Data Analyst", "company": "Systems Ltd",
     "location": "Karachi", "skills": "Python, SQL", "posted_date": "2026-11-10"},
    {"id": 2, "title": "AI Engineer", "company": "Techlogix",
     "location": "Lahore", "skills": "Python, LLM, RAG", "posted_date": "2026-11-11"},
]


# Welcome route
@app.get("/")
def home():
    return {"message": "Welcome to Job Listings API", "docs": "/docs"}


# GET - all jobs
@app.get("/jobs")
def get_all_jobs():
    return jobs


# GET - one job by id
@app.get("/jobs/{job_id}")
def get_job(job_id: int):
    for job in jobs:
        if job["id"] == job_id:
            return job
    raise HTTPException(status_code=404, detail="Job not found")


# POST - add a new job
@app.post("/jobs")
def create_job(job: Job):
    for existing in jobs:
        if existing["id"] == job.id:
            raise HTTPException(status_code=400, detail="Job ID already exists")
    jobs.append(job.model_dump())
    return {"message": "Job added successfully", "job": job}


# PUT - update an existing job
@app.put("/jobs/{job_id}")
def update_job(job_id: int, updated_job: Job):
    if updated_job.id != job_id:
        raise HTTPException(status_code=400, detail="ID in body must match ID in URL")
    for index, job in enumerate(jobs):
        if job["id"] == job_id:
            jobs[index] = updated_job.model_dump()
            return {"message": "Job updated successfully", "job": updated_job}
    raise HTTPException(status_code=404, detail="Job not found")


# DELETE - remove a job
@app.delete("/jobs/{job_id}")
def delete_job(job_id: int):
    for index, job in enumerate(jobs):
        if job["id"] == job_id:
            jobs.pop(index)
            return {"message": "Job deleted successfully"}
    raise HTTPException(status_code=404, detail="Job not found")