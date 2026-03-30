from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, timedelta
import uuid

app = FastAPI(title="Nexus API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class EventInput(BaseModel):
    title: str
    description: Optional[str] = None
    start_time: datetime
    attendees: List[str]
    event_type: Optional[str] = None

class EnergyRequest(BaseModel):
    member_id: str
    event_time: datetime
    event_duration_minutes: int
    event_type: str

class NegotiateRequest(BaseModel):
    target_service: str
    objective: str
    budget: Optional[float] = None

@app.get("/")
def root():
    return {"message": "Nexus is running! Your family resource manager is online."}

@app.get("/family/profile")
def get_family_profile():
    return {
        "family_id": "family-001",
        "name": "Your Family",
        "members": [
            {
                "id": "parent-1",
                "name": "Parent",
                "role": "parent",
                "chronotype": "morning_lark",
                "social_battery_capacity": 7,
                "transition_time_minutes": 10
            },
            {
                "id": "child-1",
                "name": "Child",
                "role": "child",
                "chronotype": "night_owl",
                "social_battery_capacity": 4,
                "transition_time_minutes": 20
            }
        ]
    }

@app.post("/schedule/event")
def create_event(event: EventInput):
    hour = event.start_time.hour
    friction_score = 10
    warnings = []
    
    if hour < 8:
        friction_score = 75
        warnings.append("Early morning event may need extra reminders")
    elif hour > 20:
        friction_score = 50
        warnings.append("Late evening event may cause tiredness")
    
    return {
        "status": "created" if friction_score < 50 else "warning",
        "event_id": str(uuid.uuid4()),
        "friction_score": friction_score,
        "warnings": warnings,
        "message": "Event processed by Nexus"
    }

@app.post("/energy/analyze")
def analyze_energy(request: EnergyRequest):
    hour = request.event_time.hour
    if hour < 8:
        return {
            "friction_score": 90,
            "message": "⚠️ This time conflicts with natural sleep patterns. Will need 2 reminder alerts.",
            "alternative_times": ["10:00", "14:00"]
        }
    return {
        "friction_score": 10,
        "message": "✅ Good timing based on energy patterns",
        "alternative_times": []
    }

@app.post("/agents/negotiate")
def negotiate(request: NegotiateRequest):
    return {
        "success": True,
        "booking_confirmed": True,
        "details": {
            "service": request.target_service,
            "confirmation": f"{request.target_service} booking confirmed",
            "price": request.budget or 25.00
        },
        "transaction_id": str(uuid.uuid4())
    }

@app.get("/fairness/insights")
def fairness_insights():
    return {
        "period": "Last 30 days",
        "workload_distribution": [
            {"member_name": "Alex", "appointments": 8, "sick_days": 2},
            {"member_name": "Jordan", "appointments": 3, "sick_days": 1}
        ],
        "suggestion": "Alex has handled more sick days. Consider routing the next one to Jordan."
    }

@app.post("/memory/recall")
def recall_memory():
    return [
        {
            "insight": "Last time you had a 4 PM appointment, traffic was bad. Leave at 3:30 next time.",
            "confidence": 0.92
        }
    ]

@app.get("/.well-known/agent.json")
def agent_card():
    return {
        "agentId": "nexus",
        "name": "Nexus",
        "description": "Family resource manager",
        "capabilities": {
            "tools": [
                {"name": "create_event", "description": "Schedule events"},
                {"name": "analyze_energy", "description": "Check energy impact"},
                {"name": "negotiate", "description": "Book services"}
            ]
        }
    }