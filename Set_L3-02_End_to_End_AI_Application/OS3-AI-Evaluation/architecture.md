# AI Chatbot Architecture

## Overview

This project is an End-to-End AI Application built using FastAPI, Groq LLM, and a web-based user interface.

The application follows a client-server architecture where the user interacts with the frontend, the backend processes requests, the AI Agent communicates with the Groq LLM, and the generated response is returned to the user.

---

## Architecture Diagram

```
                           +----------------------+
                           |        User          |
                           +----------+-----------+
                                      |
                                      | Types a Question
                                      |
                                      v
                  +-----------------------------------------+
                  |      Web UI (HTML, CSS, JavaScript)     |
                  +------------------+----------------------+
                                     |
                                     | HTTP Request
                                     |
                                     v
                  +-----------------------------------------+
                  |         FastAPI Backend                 |
                  |       main.py / routes.py               |
                  +------------------+----------------------+
                                     |
                                     | Calls AI Agent
                                     |
                                     v
                  +-----------------------------------------+
                  |            AI Agent                     |
                  |             agent.py                    |
                  +------------------+----------------------+
                                     |
                                     | Sends Prompt
                                     |
                                     v
                  +-----------------------------------------+
                  |      Groq API (Llama 3.3 70B LLM)       |
                  +------------------+----------------------+
                                     |
                                     | AI Generated Response
                                     |
                                     v
                  +-----------------------------------------+
                  |            AI Agent                     |
                  +------------------+----------------------+
                                     |
                                     | Returns Response
                                     |
                                     v
                  +-----------------------------------------+
                  |          FastAPI Backend                |
                  +------------------+----------------------+
                                     |
                                     | JSON Response
                                     |
                                     v
                  +-----------------------------------------+
                  |      Browser Displays AI Response       |
                  +-----------------------------------------+
```

---

## Application Workflow

1. User opens the chatbot in the browser.
2. User enters a message.
3. The frontend sends the message to the FastAPI backend using the `/chat` API.
4. The backend forwards the request to the AI Agent.
5. The AI Agent sends the prompt to the Groq API using the Llama 3.3 model.
6. The LLM generates a response.
7. The AI Agent receives the response.
8. The backend returns the response to the frontend.
9. The browser displays the AI-generated response.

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