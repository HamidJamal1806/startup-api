from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Startup Idea Tracker")

# In-memory database
ideas_db = []
idea_counter = 1

class Idea(BaseModel):
    name: str
    industry: str
    budget: float

class IdeaResponse(Idea):
    id: int

@app.get("/ideas", response_model=List[IdeaResponse])
def get_all_ideas():
    return ideas_db

@app.post("/ideas", response_model=IdeaResponse, status_code=201)
def create_idea(idea: Idea):
    global idea_counter
    new_idea = {
        "id": idea_counter,
        "name": idea.name,
        "industry": idea.industry,
        "budget": idea.budget
    }
    ideas_db.append(new_idea)
    idea_counter += 1
    return new_idea

@app.put("/ideas/{id}", response_model=IdeaResponse)
def update_idea(id: int, updated_idea: Idea):
    for idea in ideas_db:
        if idea["id"] == id:
            idea.update(updated_idea.dict())
            return idea
    raise HTTPException(status_code=404, detail="Idea not found")

@app.delete("/ideas/{id}")
def delete_idea(id: int):
    for i, idea in enumerate(ideas_db):
        if idea["id"] == id:
            ideas_db.pop(i)
            return {"message": f"Idea {id} deleted"}
    raise HTTPException(status_code=404, detail="Idea not found")

@app.get("/")
def root():
    return {"message": "Startup Idea Tracker API", "docs": "/docs"}
