from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from .models.database import engine, Base
from .api import auth, essays, teachers

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AutoGrade AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to AutoGrade AI API"}

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(essays.router, prefix="/api/essays", tags=["essays"])
app.include_router(teachers.router, prefix="/api/teachers", tags=["teachers"])
