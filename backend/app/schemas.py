from pydantic import BaseModel, Field
from datetime import datetime
class ExamCreate(BaseModel):
    title: str=Field(min_length=3,max_length=200)
    duration_minutes: int=Field(default=60,ge=1,le=300)
class ExamOut(BaseModel):
    id:int; title:str; duration_minutes:int; is_published:bool
    model_config={"from_attributes":True}
class EventCreate(BaseModel):
    attempt_id:int
    event_type:str
    severity:str="low"
    risk_score:int=Field(default=0,ge=0,le=100)
    details:str|None=None
class EventOut(BaseModel):
    id:int; attempt_id:int; event_type:str; severity:str; risk_score:int
    details:str|None; created_at:datetime; reviewed:bool
    model_config={"from_attributes":True}
