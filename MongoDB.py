from pymongo import MongoClient
import certifi

MongoURI = "mongodb+srv://11harshitsingla11_db_user:JrAUI42vlJyA8XTO@cluster0.q1kl6al.mongodb.net/"
client=MongoClient(MongoURI ,tls=True, tlsCAFile=certifi.where())
db=client["Database"]
user_collection=db["Users"]
project_collection=db["Project"]
task_collection=db["Task"]


def serialize_project(doc):
    doc["_id"] = str(doc["_id"])
    return doc