from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models

router = APIRouter(prefix="/tournaments", tags=["Tournaments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_tournaments(db: Session = Depends(get_db)):
    return db.query(models.Tournament).all()


from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas

router = APIRouter(prefix="/tournaments", tags=["Tournaments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_tournaments(db: Session = Depends(get_db)):
    return db.query(models.Tournament).all()


@router.post("/")
def create_tournament(tournament: schemas.TournamentCreate, db: Session = Depends(get_db)):
    new_tournament = models.Tournament(name=tournament.name)

    db.add(new_tournament)
    db.commit()
    db.refresh(new_tournament)

    return new_tournament   