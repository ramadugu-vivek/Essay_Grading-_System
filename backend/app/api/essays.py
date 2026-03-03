from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...models.database import Essay, Grade, User, get_db
from ...services.nlp_engine import GradingEngine
from jose import jwt
from ...core.config import settings
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")
grading_engine = GradingEngine()

class EssaySubmit(BaseModel):
    title: str
    topic: str
    content: str

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user

@router.post("/submit")
async def submit_essay(essay_data: EssaySubmit, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="Only students can submit essays")
    
    if len(essay_data.content.split()) < 150:
        raise HTTPException(status_code=400, detail="Essay must be at least 150 words")

    # 1. Save Essay
    db_essay = Essay(
        title=essay_data.title,
        topic=essay_data.topic,
        content=essay_data.content,
        student_id=current_user.id
    )
    db.add(db_essay)
    db.commit()
    db.refresh(db_essay)

    # 2. Grade Essay
    scores = grading_engine.calculate_scores(essay_data.content, essay_data.topic)
    feedback = await grading_engine.generate_feedback(essay_data.content, scores)

    db_grade = Grade(
        essay_id=db_essay.id,
        total_score=scores["total_score"],
        grammar_score=scores["grammar"],
        coherence_score=scores["coherence"],
        vocabulary_score=scores["vocabulary"],
        structure_score=scores["structure"],
        relevance_score=scores["relevance"],
        feedback_strengths=feedback.get("strengths"),
        feedback_weaknesses=feedback.get("weaknesses"),
        feedback_suggestions=feedback.get("suggestions")
    )
    db.add(db_grade)
    db.commit()
    
    return {"essay_id": db_essay.id, "scores": scores, "feedback": feedback}

@router.get("/history")
def get_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    essays = db.query(Essay).filter(Essay.student_id == current_user.id).all()
    results = []
    for e in essays:
        results.append({
            "id": e.id,
            "title": e.title,
            "created_at": e.created_at,
            "total_score": e.grade.total_score if e.grade else None
        })
    return results
