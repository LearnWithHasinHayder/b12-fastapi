from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TodoItem(BaseModel):
    title: str
    completed: bool = False

todos = [
    {"id": 1, "title": "Buy groceries", "completed": False},
    {"id": 2, "title": "Read a book", "completed": True},
    {"id": 3, "title": "Go for a run", "completed": False},
]


@app.get("/")
def index():
    return {"message": "Welcome to FastAPI!!!"}


@app.post("/todos")
def create(todo:TodoItem):
    # todo['id'] = len(todos)+1
    new_todo = {"id": len(todos) + 1, "title": todo.title, "completed": todo.completed}
    todos.append(new_todo)
    return {"message": "Todo created", "todo": new_todo}


@app.get("/todos")
def index():
    return todos


@app.get("/todo/{id}")
def show(id:int):
    for todo in todos:
        if todo["id"] == id:
            return todo
    return {"message": "Not Found"}

# @app.post("/todos")
# def create(todo:dict):
#     todo['id'] = len(todos)+1
#     todos.append(todo)
#     return {"message": "Todo created", "todo": todo}

@app.delete("/todo/{id}")
def delete(id:int):
    for index, todo in enumerate(todos):
        if todo["id"] == id:
            todos.pop(index)
            return {"message": "Todo Deleted"}
    return {"message": "Not Found"}


# @app.get("/")
# def home():
#     return {"message":"Hello! Welcome to FastAPI"}

# @app.get("/email")
# def email():
#     """This endpoint is used to send emails!"""
#     return {"message":"Sending Email!!!!!"}

# @app.get('/articles')
# def list_articles(page=1,per_page=10):
#     return {"message":f"Showing all Articles  Page = {page}, Per Page = {per_page}"}

# @app.get('/articles/{article_id}')
# def get_article(article_id: int):
#     return {"message":article_id}


# @app.post('/articles')
# def articles(article:dict):
#     return {"message":f"Creating Article, Title = {article['title']}"}
