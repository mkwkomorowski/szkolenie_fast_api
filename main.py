from fastapi import FastAPI


app = FastAPI()

asks_data = [
{"description": "Learn FastAPI", "priority": 3, "is_completed": True},
{"description": "Do exercises", "priority": 2, "is_completed": False}
]

users = [
    {'username': 'Marcin', 'password': 'blablabla', 'is_admin': True},
    {'username': 'Michal', 'password': 'blablabal2', 'is_admin': False},
]
@app.get("/")
def root():
    return {"message": "Hello World!!!"}


@app.get("/tasks")
def get_tasks():
    return {"result": asks_data}

@app.get("/users")
def get_users():
    return {"result": users}