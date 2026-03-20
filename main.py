from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# In-memory database (like temporary storage)
users_db = []

# Model (like Java DTO)
class User(BaseModel):
    id: int
    name: str
    age: int


# ✅ CREATE
@app.post("/users")
def create_user(user: User):
    users_db.append(user)
    return {"message": "User created", "data": user}


# ✅ READ ALL
@app.get("/users")
def get_users():
    return users_db


# ✅ READ ONE
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


# ✅ UPDATE
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(users_db):
        if user.id == user_id:
            users_db[index] = updated_user
            return {"message": "User updated", "data": updated_user}
    raise HTTPException(status_code=404, detail="User not found")


# ✅ DELETE
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for index, user in enumerate(users_db):
        if user.id == user_id:
            users_db.pop(index)
            return {"message": "User deleted"}
    raise HTTPException(status_code=404, detail="User not found")