import random
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="OptiFlow AI Backend")

class UserEvent(BaseModel):
    session_id: str
    click_count: int
    scroll_depth: int  # percentage 0-100
    time_spent: int    # in seconds

@app.get("/")
def home():
    return {"status": "OptiFlow AI Data Pipeline is Active"}

@app.post("/api/v1/track")
def track_user_intent(event: UserEvent):
    # Simulating a lightweight classification rule engine (ML logic baseline)
    if event.scroll_depth > 70 and event.time_spent > 120:
        intent = "High Purchase Intent - Trigger Dynamic Offer"
    elif event.click_count > 15 and event.time_spent < 30:
        intent = "Frustrated / Stuck User - Trigger Tooltip Help"
    elif event.time_spent > 60 and event.scroll_depth < 20:
        intent = "High Churn Risk - Trigger Exit Discount"
    else:
        intent = "Normal Browsing Behavior"
        
    return {
        "session_id": event.session_id,
        "predicted_intent": intent,
        "processed": True
    }
