# src/socenv/app.py
from pydantic import BaseModel
from openenv_core.env_server import create_fastapi_app
from .environment import SOCEnvironment
from .models import SOCAction, SOCObservation

env = SOCEnvironment()
app = create_fastapi_app(env, SOCAction, SOCObservation)

class TaskRequest(BaseModel):
    task_id: str

@app.post("/set_task")
def set_task(req: TaskRequest):
    env.set_task(req.task_id)
    return {"status": "ok", "task_id": req.task_id} 