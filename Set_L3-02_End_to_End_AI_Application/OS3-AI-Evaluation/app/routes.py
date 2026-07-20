from fastapi import APIRouter
from app.models import ChatRequest
from app.agent import AIAgent

import uuid
from app.task_models import AgentTaskRequest, AgentTaskResponse

router = APIRouter()

agent = AIAgent()
tasks = {}


@router.get("/health")
def health():
    return {"status": "API is running successfully"}


@router.post("/chat")
def chat(chat_request: ChatRequest):
    ai_response = agent.get_response(chat_request.message)
    return {"response": ai_response}
from fastapi import HTTPException

@router.post("/agent/task", response_model=AgentTaskResponse)
def submit_task(request: AgentTaskRequest):

    task_id = str(uuid.uuid4())

    result = agent.get_response(request.task)

    tasks[task_id] = {
        "status": "completed",
        "result": result
    }

    return AgentTaskResponse(
        task_id=task_id,
        status="completed",
        result=result
    )
@router.get("/agent/status/{task_id}")
def get_task_status(task_id: str):

    if task_id not in tasks:
        return {
            "error": "Task not found"
        }

    return {
        "task_id": task_id,
        "status": tasks[task_id]["status"],
        "result": tasks[task_id]["result"]
    }