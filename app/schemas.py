from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class TeamCreate(BaseModel):
    name: str
    captain_id: int


class PlayerCreate(BaseModel):
    name: str
    team_id: int


class TournamentCreate(BaseModel):
    name: str
    game: str


class MatchCreate(BaseModel):
    team1: int
    team2: int