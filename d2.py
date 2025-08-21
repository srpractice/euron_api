from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "SR", "age": 30},
    2: {"name": "SR2", "age": 31},
    3: {"name": "SR3", "age": 32},
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user/{user_id}")
def user_update(user_id: int, user: User):
    if user_id not in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "New User data entered successfully", "user": user_db[user_id]}
    else:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User data updated successfully", "user": user_db[user_id]}
    
@app.delete("/user/data/delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}