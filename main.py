from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Field, create_engine, Session, select

app = FastAPI()


class Todo(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    completed: bool = False


engine = create_engine("sqlite:///database.db")

SQLModel.metadata.create_all(engine)


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI DB class"}


@app.get("/todos")
def index():
    with Session(engine) as session:
        # todos = session.exec(select(Todo).where(Todo.completed == False)).all()
        todos = session.exec(select(Todo)).all()
        return todos


@app.post("/todos")
def create(todo: Todo):
    with Session(engine) as session:
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo


@app.get("/todo/{todo_id}")
def single_todo(todo_id: int):
    with Session(engine) as session:
        todo = session.exec(select(Todo).where(Todo.id == todo_id)).first()
        if not todo:
            raise HTTPException(status_code=404,detail="Record Not Found")
        return todo


@app.delete("/todo/{todo_id}")
def delete_todo(todo_id: int):
    with Session(engine) as session:
        todo = session.exec(select(Todo).where(Todo.id == todo_id)).first()
        if todo:   
            session.delete(todo)
            session.commit()
            return {"message":"Record Deleted"}
        raise HTTPException(status_code=404,detail="Record Not Found")
    
@app.put("/todo/{todo_id}")
def update_todo(todo_id:int, todo:Todo):
    with Session(engine) as session:
        existing_todo = session.exec(select(Todo).where(Todo.id == todo_id)).first()
        if existing_todo:
            existing_todo.title = todo.title
            existing_todo.completed = todo.completed
            session.commit()
            session.refresh(existing_todo)
            return existing_todo
        raise HTTPException(status_code=404,detail="Record Not Found")
    

@app.patch("/todo/{todo_id}")
def update_todo(todo_id:int, todo:Todo):
    with Session(engine) as session:
        existing_todo = session.exec(select(Todo).where(Todo.id == todo_id)).first()
        if existing_todo:
            if todo.title is not None:
                existing_todo.title = todo.title
            if todo.completed is not None:
                existing_todo.completed = todo.completed
            session.commit()
            session.refresh(existing_todo)
            return existing_todo
        raise HTTPException(status_code=404,detail="Record Not Found")