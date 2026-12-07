
import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Connect to MongoDB
load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))
client.admin.command("ping")
print("MongoDB connected successfully!")

db = client["BlogDB"]

users_collection = db["users"]
posts_collection = db["posts"]
comments_collection = db["comments"]


# Pipeline 1: Top 5 authors by total comments
pipeline_1 = [

    # Stage 1: Comments ko posts se connect karo
    {
        "$lookup": {
            "from": "posts",
            "localField": "post_id",
            "foreignField": "_id",
            "as": "post"
        }
    },

    # Stage 2: Post array ko object banao
    {
        "$unwind": "$post"
    },

    # Stage 3: Posts ko users se connect karo
    {
        "$lookup": {
            "from": "users",
            "localField": "post.author_id",
            "foreignField": "_id",
            "as": "author"
        }
    },

    # Stage 4: Author array ko object banao
    {
        "$unwind": "$author"
    },

    # Stage 5: Har author ke total comments count karo
    {
        "$group": {
            "_id": "$author._id",
            "author_name": {"$first": "$author.name"},
            "total_comments": {"$sum": 1}
        }
    },

    # Stage 6: Highest comments first
    {
        "$sort": {
            "total_comments": -1
        }
    },

    # Stage 7: Sirf top 5 authors
    {
        "$limit": 5
    }
]


# Execute pipeline
results = list(comments_collection.aggregate(pipeline_1))

print("\nTop 5 Authors by Total Comments:\n")

for item in results:
    print(item)

client.close()



import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Connect to MongoDB
load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))
client.admin.command("ping")
print("MongoDB connected successfully!")

db = client["BlogDB"]
comments_collection = db["comments"]

# Pipeline 2: Top 5 Most-Commented Blog Posts
pipeline_2 = [
    # Stage 1: Count comments for each post
    {
        "$group": {
            "_id": "$post_id",
            "total_comments": {"$sum": 1}
        }
    },

    # Stage 2: Sort by comment count in descending order
    {
        "$sort": {
            "total_comments": -1
        }
    },

    # Stage 3: Select the top 5 posts
    {
        "$limit": 5
    },

    # Stage 4: Select the required fields
    {
        "$project": {
            "_id": 0,
            "post_id": "$_id",
            "total_comments": 1
        }
    }
]

# Execute Pipeline 2
results_2 = list(comments_collection.aggregate(pipeline_2))

print("\nTop 5 Most-Commented Posts:\n")

for item in results_2:
    print(item)

client.close()


import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Connect to MongoDB
load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))
client.admin.command("ping")
print("MongoDB connected successfully!")

db = client["BlogDB"]
posts_collection = db["posts"]
users_collection = db["users"]

# Pipeline 3: Published vs Draft Posts by Author
pipeline_3 = [

    # Stage 1: Connect posts with their authors
    {
        "$lookup": {
            "from": "users",
            "localField": "author_id",
            "foreignField": "_id",
            "as": "author"
        }
    },

    # Stage 2: Convert the author array into an object
    {
        "$unwind": "$author"
    },

    # Stage 3: Group posts by author and status
    {
        "$group": {
            "_id": {
                "author_id": "$author._id",
                "author_name": "$author.name",
                "status": "$status"
            },
            "total_posts": {"$sum": 1}
        }
    },

    # Stage 4: Sort by author name
    {
        "$sort": {
            "_id.author_name": 1
        }
    },

    # Stage 5: Format the output
    {
        "$project": {
            "_id": 0,
            "author_id": "$_id.author_id",
            "author_name": "$_id.author_name",
            "status": "$_id.status",
            "total_posts": 1
        }
    }
]

# Execute Pipeline 3
results_3 = list(posts_collection.aggregate(pipeline_3))

print("\nPublished vs Draft Posts by Author:\n")

for item in results_3:
    print(item)

client.close()
