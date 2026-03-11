from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.database import engine
from app import models

from app.routes import users, teams, tournaments, matches

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(teams.router)
app.include_router(tournaments.router)
app.include_router(matches.router)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>Tournament API</h1>
    <p>Backend server running successfully 🚀</p>
    <a href="/docs">Open API Docs</a>
    """