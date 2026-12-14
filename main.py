from fastapi import FastAPI

app = FastAPI()

"""@app.get("/")
def home():
    return{"message":"hello with vern"}

@app.get("/about")
def about():
    return{"message":"this is about page"}"""

@app.get("/users/{user_id}")
def get_user(user_id:int):
    return{
        "user_id": user_id
    }