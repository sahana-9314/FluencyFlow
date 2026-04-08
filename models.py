from pydantic import BaseModel
from typing import Literal, List

class Action(BaseModel):
    type: str
    value: str

class Observation(BaseModel):
    speech_status: str
    wpm: float
    anxiety_level: float
    audience_mood: str
    physical_tension: str
    session_progress: str
    fluency_rate: float
    facial_map: List[float]
    cognitive_load: float
    historical_success_rate: float

class Reward(BaseModel):
    value: float