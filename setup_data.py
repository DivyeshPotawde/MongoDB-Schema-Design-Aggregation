
import os
from dotenv import load_dotenv
from pymongo import MongoClient

from datetime import datetime
from zoneinfo import ZoneInfo

import random
from datetime import timezone

# Load connection string from .env
load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

# Connect to MongoDB
client = MongoClient(MONGODB_URI)

# Test connection
client.admin.command("ping")
print("MongoDB connected successfully!")

# Select database
db = client["BlogDB"]

# Select collections
users_collection = db["users"]
posts_collection = db["posts"]
comments_collection = db["comments"]

print("Database selected: BlogDB")
print("Collections selected: users, posts, comments")


from datetime import datetime, timezone

# Sample first names
first_names = [
    "Aarav", "Priya", "Rahul", "Sneha", "Aditya",
    "Ananya", "Rohan", "Isha", "Karan", "Neha",
    "Arjun", "Pooja", "Vikram", "Meera", "Siddharth",
    "Kavya", "Amit", "Riya", "Varun", "Simran"
]

# Sample last names
last_names = [
    "Sharma", "Patel", "Verma", "Shah", "Mehta",
    "Joshi", "Desai", "Gupta", "Reddy", "Nair"
]

# Generate 100 users
users = []

for i in range(100):
    first = first_names[i % len(first_names)]
    last = last_names[(i // len(first_names)) % len(last_names)]

    user = {
        "name": f"{first} {last}",
        "email": f"user{i + 1}@example.com",
        "role": "author" if i < 30 else "reader",
        "created_at": datetime.now(ZoneInfo("Asia/Kolkata"))
    }

    users.append(user)

print("Users generated:", len(users))
print("Sample user:", users[0])



# Insert users into MongoDB
if users_collection.count_documents({}) == 0:
    result = users_collection.insert_many(users)
    print("Users inserted:", len(result.inserted_ids))
else:
    print("Users already exist. Skipping insertion.")

# Verify total users
print("Total users in MongoDB:", users_collection.count_documents({}))



# Get users from MongoDB
authors = list(users_collection.find({}, {"_id": 1, "name": 1}))

# Sample post topics and tags
topics = [
    "Python", "MongoDB", "Artificial Intelligence",
    "Machine Learning", "Data Analytics", "SQL",
    "Web Development", "Data Science", "Cloud Computing",
    "Generative AI"
]

tags_list = [
    ["python", "beginner"],
    ["mongodb", "database"],
    ["ai", "technology"],
    ["machine-learning", "data-science"],
    ["sql", "database"],
    ["analytics", "visualization"]
]

posts = []

# Generate 300 posts
for i in range(300):
    author = random.choice(authors)
    topic = random.choice(topics)

    post = {
        "author_id": author["_id"],
        "title": f"{topic} - Guide {i + 1}",
        "content": f"This is sample blog post {i + 1} about {topic}.",
        "tags": random.choice(tags_list),
        "status": random.choice(["published", "draft"]),
        "created_at": datetime.now(timezone.utc)
    }

    posts.append(post)

print("Posts generated:", len(posts))

# Insert posts only if collection is empty
if posts_collection.count_documents({}) == 0:
    result = posts_collection.insert_many(posts)
    print("Posts inserted:", len(result.inserted_ids))
else:
    print("Posts already exist. Skipping insertion.")

print("Total posts in MongoDB:", posts_collection.count_documents({}))


# Get existing posts and users
all_posts = list(posts_collection.find({}, {"_id": 1}))
all_users = list(users_collection.find({}, {"_id": 1}))

comments = []

sample_comments = [
    "Great post!",
    "Very helpful explanation.",
    "Thanks for sharing.",
    "I learned something new.",
    "Excellent content!",
    "Can you explain this further?",
    "Really useful information.",
    "Nice example!"
]

# Generate 2000 comments
for i in range(2000):
    post = random.choice(all_posts)
    user = random.choice(all_users)

    comment = {
        "post_id": post["_id"],
        "user_id": user["_id"],
        "text": random.choice(sample_comments),
        "created_at": datetime.now(timezone.utc)
    }

    comments.append(comment)

print("Comments generated:", len(comments))

# Insert comments only if collection is empty
if comments_collection.count_documents({}) == 0:
    result = comments_collection.insert_many(comments)
    print("Comments inserted:", len(result.inserted_ids))
else:
    print("Comments already exist. Skipping insertion.")

print(
    "Total comments in MongoDB:",
    comments_collection.count_documents({})
)
