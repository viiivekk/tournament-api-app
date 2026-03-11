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


@router.post("/teams")
def create_team(team: schemas.TeamCreate, db: Session = Depends(get_db)):
    new_team = models.Team(
        name=team.name,
        captain_id=team.captain_id
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team