from fastapi import FastAPI, HTTPException, Depends, status
from .database import tasks_collection, users_collection
from .models import TaskSchema, UserRegister, Token
from .auth import hash_password, verify_password, create_access_token, get_current_user
from bson import ObjectId

app = FastAPI(title="Smart ToDo API")

@app.get("/")
async def root():
    return {"message": "API is online", "docs": "/docs"}

# --- AUTHENTICATION ---

@app.post("/register", status_code=201, tags=["Auth"])
async def register(user: UserRegister):
    user_exists = await users_collection.find_one({"email": user.email})
    if user_exists:
        raise HTTPException(status_code=400, detail="User already exists")
    
    hashed_pwd = hash_password(user.password)
    await users_collection.insert_one({"email": user.email, "password": hashed_pwd})
    return {"message": "User registered successfully"}

@app.post("/login", response_model=Token, tags=["Auth"])
async def login(user: UserRegister):
    db_user = await users_collection.find_one({"email": user.email})
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token(data={"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}

# --- PROTECTED TASK CRUD ---

@app.post("/tasks", status_code=201, tags=["Tasks"])
async def create_task(task: TaskSchema, user_email: str = Depends(get_current_user)):
    task_dict = task.model_dump()
    task_dict["owner"] = user_email  # Automatically link the task to the logged-in user
    result = await tasks_collection.insert_one(task_dict)
    return {"id": str(result.inserted_id)}

@app.get("/tasks", tags=["Tasks"])
async def get_tasks(user_email: str = Depends(get_current_user)):
    tasks = []
    # Only return tasks that belong to the owner
    async for doc in tasks_collection.find({"owner": user_email}):
        doc["id"] = str(doc.pop("_id"))
        tasks.append(doc)
    return tasks

@app.put("/tasks/{id}", tags=["Tasks"])
async def update_task(id: str, task: TaskSchema, user_email: str = Depends(get_current_user)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Invalid Task ID format")
    
    # Update only if the ID matches AND the owner matches
    result = await tasks_collection.update_one(
        {"_id": ObjectId(id), "owner": user_email}, 
        {"$set": task.model_dump()}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Task not found or unauthorized")
    
    return {"message": "Task updated successfully"}

@app.delete("/tasks/{id}", tags=["Tasks"])
async def delete_task(id: str, user_email: str = Depends(get_current_user)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Invalid Task ID format")

    # Delete only if the ID matches AND the owner matches
    result = await tasks_collection.delete_one({"_id": ObjectId(id), "owner": user_email})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task not found or unauthorized")
    
    return {"message": "Task deleted successfully"}