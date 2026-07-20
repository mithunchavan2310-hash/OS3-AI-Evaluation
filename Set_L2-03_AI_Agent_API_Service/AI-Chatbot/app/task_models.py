from pydantic import BaseModel


class AgentTaskRequest(BaseModel):
    task: str


class AgentTaskResponse(BaseModel):
    task_id: str
    status: str
    result: str