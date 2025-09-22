from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class TaskBody(BaseModel):
    description: str
    priority: int | None = None
    is_completed: bool = False


class UserBody(BaseModel):
    username: str
    password: str
    is_admin: bool = False


tasks_data = [
    {"id": 1, "description": "Learn FastAPI", "priority": 3, "is_completed": True},
    {"id": 2,"description": "Do exercises", "priority": 2, "is_completed": False}
]

users = [
    {"id": 1, 'username': 'Marcin', 'password': 'blablabla', 'is_admin': True},
    {"id": 2,'username': 'Michal', 'password': 'blablabal2', 'is_admin': False},
]
@app.get("/")
def root():
    return {"message": "Hello World!!!"}


@app.get("/tasks")
def get_tasks():
    return {"result": tasks_data}

@app.get("/users")
def get_users():
    return {"result": users}


@app.post("/tasks")
def create_task(body: TaskBody):
    new_task: dict = body.model_dump()
    new_task_id: int = max(task['id'] for task in tasks_data) + 1
    new_task['id'] = new_task_id
    tasks_data.append(new_task)
    return {'message': 'Task created!', 'details': new_task}


@app.post("/users")
def create_user(body: UserBody):
    new_user: dict = body.model_dump()
    new_user_id: int = max(user['id'] for user in users) + 1
    new_user['id'] = new_user_id
    users.append(new_user)
    return {'message': 'User created!', 'details': new_user}
