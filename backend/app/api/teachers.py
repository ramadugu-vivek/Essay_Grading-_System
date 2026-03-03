from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...models.database import Essay, Grade, User, get_db
from .essays import get_current_user
from pydantic import BaseModel

router = APIRouter()

class GradeOverride(BaseModel):
    score: float
    feedback: str

@router.get("/submissions")
def get_all_submissions(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role != "teacher":
        raise HTTPException(status_code=403, detail="Access denied")
    
    submissions = db.query(Essay).all()
    return [{
        "id": s.id,
        "title": s.title,
        "student": s.student.full_name,
        "submitted_at": s.created_at,
        "score": s.grade.total_score if s.grade else None,
        "override": s.grade.teacher_override_score if s.grade else None
    } for s in submissions]

@router.post("/override/{essay_id}")
def override_grade(essay_id: int, override: GradeOverride, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role != "teacher":
        raise HTTPException(status_code=403, detail="Access denied")
    
    grade = db.query(Grade).filter(Grade.essay_id == essay_id).first()
    if not grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    
    grade.teacher_override_score = override.score
    grade.teacher_feedback = override.feedback
    db.commit()
    return {"message": "Grade updated successfully"}
