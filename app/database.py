import os
from pymongo import AsyncMongoClient
from dotenv import load_dotenv

load_dotenv()

# Connect to the cloud cluster
client = AsyncMongoClient(os.getenv("MONGO_URL"))
db = client.smart_todo_db

# Pointers to your specific collections
tasks_collection = db.get_collection("tasks")
users_collection = db.get_collection("users")