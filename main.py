from fastapi import FastAPI, HTTPException
from typing import List
from pydantic import BaseModel
import sqlite3

conn = sqlite3.connect("agents.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS agents (
    id INTEGER PRIMARY KEY,
    name TEXT,
    type TEXT,
    status TEXT
)
""")
conn.commit()

app = FastAPI()

API_TOKEN = "12345"
agents = []

# Model
class Agent(BaseModel):
    id: int
    name: str
    type: str
    status: str

# Auth check
def check_token(token: str):
    if token != API_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid Token")

# ➕ Add Agent
@app.post("/agents")
def add_agent(agent: Agent, token: str):
    check_token(token)

    cursor.execute(
        "INSERT INTO agents VALUES (?, ?, ?, ?)",
        (agent.id, agent.name, agent.type, agent.status)
    )
    conn.commit()

    return {
        "message": "Agent added successfully",
        "agent": agent
    }

# 📋 Get All Agents
@app.get("/agents")
def get_agents(token: str):
    check_token(token)

    cursor.execute("SELECT * FROM agents")
    rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "name": row[1],
            "type": row[2],
            "status": row[3]
        })

    return result

# 🔄 Update Agent
@app.put("/agents/{agent_id}")
def update_agent(agent_id: int, status: str, token: str):
    check_token(token)

    # Update status
    cursor.execute(
        "UPDATE agents SET status=? WHERE id=?",
        (status, agent_id)
    )
    conn.commit()

    # Fetch updated agent
    cursor.execute(
        "SELECT * FROM agents WHERE id=?",
        (agent_id,)
    )
    row = cursor.fetchone()

    if row:
        return {
            "message": "Status updated",
            "agent": {
                "id": row[0],
                "name": row[1],
                "type": row[2],
                "status": row[3]
            }
        }

    raise HTTPException(status_code=404, detail="Agent not found")