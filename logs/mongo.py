from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["lms_logs"]

activity_logs = db["activity_logs"]
learning_analytics = db["learning_analytics"]