# AI Agent API Service

## Overview


---

## Architecture Diagram

```
                          +----------------------+
                   |     API Client       |
                   | Postman / Swagger UI |
                   +----------+-----------+
                              |
                              | REST API Request
                              v
                   +----------------------+
                   |    FastAPI Server    |
                   +----------+-----------+
                              |
          +-------------------+-------------------+
          |                   |                   |
          v                   v                   v
     /health API         /chat API        /agent/task API
          |                   |                   |
          +-------------------+-------------------+
                              |
                              v
                   +----------------------+
                   |      Groq API        |
                   |      LLM Model       |
                   +----------+-----------+
                              |
                              v
                   JSON Response to Client
```

---



---

## AI Agent Workflow

1. User submits a task using the `/agent/task` API.
2. The backend generates a unique Task ID.
3. The AI Agent processes the task using the LLM.
4. The result is stored in memory.
5. The user checks the task status using `/agent/status/{task_id}`.
6. The backend returns the task status and AI-generated result.

---

## Technologies Used

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Groq API
- Llama 3.3 70B Versatile
- Pydantic
- Jinja2
- Uvicorn
- python-dotenv

---

## Conclusion

This architecture demonstrates an End-to-End AI Application where the frontend, backend, AI Agent, and Large Language Model work together to process user requests and generate intelligent responses through REST APIs.