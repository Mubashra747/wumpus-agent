import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["wumpus_agent"]
collection = db["kb"]


def reset_kb():
    """Clear the knowledge base"""
    collection.delete_many({})


def add_clause(clause, session_id="default"):
    """Add a clause to the KB"""
    clause_set = set(clause)
    clause_list = list(clause_set)
    
    collection.insert_one({
        "session_id": session_id,
        "clause": clause_list
    })


def get_kb(session_id="default"):
    """Get all clauses for a session"""
    docs = collection.find({"session_id": session_id})
    kb = [set(doc["clause"]) for doc in docs]
    return kb
