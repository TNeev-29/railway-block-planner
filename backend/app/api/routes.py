from fastapi import APIRouter
from pydantic import BaseModel, Field
from app.services.data_integration import sample_maintenance_data
from app.services.prioritization import prioritize_tasks
from app.services.block_optimization import optimize_schedule
from app.services.submissions import list_submissions, save_submission
from app.services.global_conditions import fetch_global_conditions
router = APIRouter()


class MaintenanceSubmission(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=200)
    corridor: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=5, max_length=1000)
    urgency: int = Field(ge=1, le=5)


class FeedbackSubmission(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=200)
    message: str = Field(min_length=5, max_length=2000)

@router.get("/maintenance-data")
async def get_maintenance_data():
    return sample_maintenance_data()


@router.get("/network-conditions")
async def get_network_conditions():
    return fetch_global_conditions(sample_maintenance_data()["corridors"])

@router.post("/prioritize-tasks")
async def prioritize_maintenance_tasks():
    data = sample_maintenance_data()
    tasks = data['defects'] + data['overdue_tasks']
    return {"prioritized_tasks": prioritize_tasks(tasks)}

@router.post("/optimize-blocks")
async def optimize_block_schedule():
    data = sample_maintenance_data()
    tasks = prioritize_tasks(data['defects'] + data['overdue_tasks'])
    return {"optimized_schedule": optimize_schedule(tasks, data['corridors'])}


@router.post("/submissions", status_code=201)
async def create_submission(submission: MaintenanceSubmission):
    return save_submission("maintenance", submission.dict())


@router.post("/feedback", status_code=201)
async def create_feedback(submission: FeedbackSubmission):
    return save_submission("feedback", submission.dict())

