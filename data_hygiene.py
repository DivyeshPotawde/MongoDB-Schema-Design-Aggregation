
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("MONGODB_URI"))
db = client["BlogDB"]

# Check users for missing or invalid fields
print("Checking users collection...")

for user in db.users.find():
    issues = []

    if not user.get("name") or not isinstance(user.get("name"), str):
        issues.append("Missing/invalid name")

    if not user.get("email") or not isinstance(user.get("email"), str):
        issues.append("Missing/invalid email")

    if user.get("role") not in ["author", "reader"]:
        issues.append("Invalid role")

    if issues:
        print(user["_id"], issues)

print("Data hygiene check completed!")


# Insert a test document with invalid data
db.users.insert_one({
    "name": "",
    "email": "test_hygiene@gmail.com",
    "role": "admin"
})

print("Test bad document inserted!")

# Fix invalid fields
db.users.update_one(
    {"email": "test_hygiene@gmail.com"},
    {"$set": {"name": "Test User", "role": "reader"}}
)

print("Bad document fixed!")

# Verify the fix
print(db.users.find_one({"email": "test_hygiene@gmail.com"}))

client.close()
