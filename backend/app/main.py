from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import Base,engine,get_db
from .models import Exam,ProctorEvent
from .schemas import ExamCreate,ExamOut,EventCreate,EventOut
Base.metadata.create_all(bind=engine)
app=FastAPI(title="ExamGuard API",version="0.1.0")
@app.get("/health")
def health(): return {"status":"ok","service":"examguard-api"}
@app.post("/api/exams",response_model=ExamOut,status_code=201)
def create_exam(payload:ExamCreate,db:Session=Depends(get_db)):
    obj=Exam(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@app.get("/api/exams",response_model=list[ExamOut])
def list_exams(db:Session=Depends(get_db)):
    return list(db.scalars(select(Exam).order_by(Exam.id.desc())).all())
@app.post("/api/proctor-events",response_model=EventOut,status_code=201)
def create_event(payload:EventCreate,db:Session=Depends(get_db)):
    obj=ProctorEvent(**payload.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@app.get("/api/proctor-events",response_model=list[EventOut])
def list_events(attempt_id:int|None=None,db:Session=Depends(get_db)):
    q=select(ProctorEvent).order_by(ProctorEvent.created_at.desc())
    if attempt_id is not None: q=q.where(ProctorEvent.attempt_id==attempt_id)
    return list(db.scalars(q).all())
@app.patch("/api/proctor-events/{event_id}/review")
def review_event(event_id:int,db:Session=Depends(get_db)):
    obj=db.get(ProctorEvent,event_id)
    if not obj: raise HTTPException(404,"Không tìm thấy cảnh báo")
    obj.reviewed=True; db.commit(); return {"id":obj.id,"reviewed":True}
