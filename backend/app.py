from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Boolean, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os

os.makedirs("/data", exist_ok=True)
DATABASE_URL = "sqlite:////data/todos.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    completed = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

app = FastAPI()

class TodoCreate(BaseModel):
    title: str

class TodoUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None

@app.get("/api/todos")
def list_todos():
    db = SessionLocal()
    todos = db.query(Todo).all()
    db.close()
    return [{"id": t.id, "title": t.title, "completed": t.completed} for t in todos]

@app.post("/api/todos")
def create(todo: TodoCreate):
    db = SessionLocal()
    t = Todo(title=todo.title)
    db.add(t)
    db.commit()
    db.refresh(t)
    db.close()
    return t

@app.put("/api/todos/{id}")
def update(id: int, todo: TodoUpdate):
    db = SessionLocal()
    t = db.query(Todo).filter(Todo.id == id).first()
    if not t:
        raise HTTPException(404)
    if todo.title is not None:
        t.title = todo.title
    if todo.completed is not None:
        t.completed = todo.completed
    db.commit()
    db.refresh(t)
    db.close()
    return t

@app.delete("/api/todos/{id}")
def delete(id: int):
    db = SessionLocal()
    t = db.query(Todo).filter(Todo.id == id).first()
    if not t:
        raise HTTPException(404)
    db.delete(t)
    db.commit()
    db.close()
    return {"ok": True}
