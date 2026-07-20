from pymongo import MongoClient
from config import MONGODB_URI, DATABASE_NAME

client = None
db = None


def connect_to_mongo():
    global client, db

    try:
        client = MongoClient(MONGODB_URI)
        db = client[DATABASE_NAME]
        print("✅ MongoDB Connected")
    except Exception as e:
        print("❌ MongoDB Connection Failed")
        print(e)


def close_mongo():
    global client

    if client:
        client.close()
        print("MongoDB Connection Closed")


def get_database():
    return db