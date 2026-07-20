# AI Chatbot – End-to-End AI Application

## Project Overview

This project is an End-to-End AI Application developed using Python FastAPI and Groq LLM. Users can interact with the chatbot through a web interface. The backend processes user requests, communicates with the AI model, and returns intelligent responses.

The project also includes an AI Agent API Service for task submission and status tracking.

---

# Features

- AI Powered Chatbot
- FastAPI REST APIs
- AI Agent API Service
- Task Submission API
- Task Status API
- Session-based Chat History
- Loading Indicator
- Responsive Web Interface
- Swagger API Documentation
- Environment Variable Support

---

# Technologies Used

## Backend

- Python 3
- FastAPI
- Uvicorn

## Frontend

- HTML
- CSS
- JavaScript

## AI

- Groq API
- Llama 3.3 70B Versatile

## Libraries

- python-dotenv
- Jinja2
- Pydantic

---

# Project Structure

```
AI-Chatbot
│
├── app
│   ├── main.py
│   ├── routes.py
│   ├── agent.py
│   ├── models.py
│   └── task_models.py
│
├── templates
│   └── index.html
│
├── static
│   ├── style.css
│   └── script.js
│
├── .env
├── requirements.txt
├── README.md
└── architecture.md
```

---

# Architecture

```
User
   │
   ▼
HTML/CSS/JavaScript
   │
   ▼
FastAPI Backend
(routes.py)
   │
   ▼
AI Agent
(agent.py)
   │
   ▼
Groq API
(Llama 3.3 70B)
   │
   ▼
AI Response
   │
   ▼
FastAPI
   │
   ▼
Browser
```

---

# API Endpoints

## Health Check

GET

```
/health
```

---

## Chat API

POST

```
/chat
```

Example

```json
{
    "message":"What is Python?"
}
```

---

## Submit AI Task

POST

```
/agent/task
```

Example

```json
{
    "task":"Explain Cloud Computing"
}
```

---

## Check Task Status

GET

```
/agent/status/{task_id}
```

---

# Workflow

1. User opens the chatbot.
2. User enters a question.
3. Frontend sends request to FastAPI.
4. FastAPI forwards the request to the AI Agent.
5. AI Agent calls the Groq LLM.
6. LLM generates the response.
7. FastAPI sends the response back.
8. Browser displays the AI response.

---

# AI Agent Workflow

1. User submits a task.
2. System generates a unique Task ID.
3. AI Agent processes the task.
4. Result is stored in memory.
5. User checks task status.
6. Completed result is returned.

---

# Future Enhancements

- Database Storage
- User Authentication
- Multi-user Support
- File Upload
- Voice Chat
- RAG Integration

---

# Author

Developed as part of the OS3 AI Evaluation Assignment.

Technologies:
Python | FastAPI | HTML | CSS | JavaScript | Groq API | Llama 3.3 LLM