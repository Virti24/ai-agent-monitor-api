# 🚀 AI Agent Monitor API

A backend system built using FastAPI to manage and monitor AI agents. This project allows users to register agents, update their status, and retrieve all agents using RESTful APIs.

---

## 🔧 Tech Stack
- Python
- FastAPI
- SQLite
- Pydantic

---

## ⚙️ Features
- ➕ Add new AI agents
- 📋 Retrieve all agents
- 🔄 Update agent status (running / stopped / error)
- 🔐 Token-based authentication
- 💾 Persistent storage using SQLite

---

## 📡 API Endpoints

### ➤ Add Agent
`POST /agents?token=12345`

### ➤ Get All Agents
`GET /agents?token=12345`

### ➤ Update Agent Status
`PUT /agents/{agent_id}?status=error&token=12345`

---

## 🧪 Testing

You can test all endpoints using:
👉 Swagger UI: `http://127.0.0.1:8000/docs`

---

## ▶️ How to Run

1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-agent-monitor-api.git
cd ai-agent-monitor-api
