from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import models, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/matches")
def create_match(match: schemas.MatchCreate, db: Session = Depends(get_db)):
    new_match = models.Match(
        team1=match.team1,
        team2=match.team2,
        score1=match.score1,
        score2=match.score2
    )

    db.add(new_match)
    db.commit()
    db.refresh(new_match)

    return new_match