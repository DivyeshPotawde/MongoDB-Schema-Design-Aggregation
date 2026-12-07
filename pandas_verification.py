
import os
import pandas as pd
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))
db = client["BlogDB"]

# Load MongoDB collections into Pandas DataFrames
users_df = pd.DataFrame(list(db.users.find()))
posts_df = pd.DataFrame(list(db.posts.find()))
comments_df = pd.DataFrame(list(db.comments.find()))

print("Pandas verification started!")

# Pipeline 1: Top 5 authors by total comments
posts_for_comments = posts_df[["_id", "author_id"]].rename(
    columns={"_id": "post_id"}
)

comments_with_authors = comments_df.merge(
    posts_for_comments, on="post_id"
)

comments_with_authors = comments_with_authors.merge(
    users_df[["_id", "name"]],
    left_on="author_id",
    right_on="_id"
)

top_authors = (
    comments_with_authors.groupby(["author_id", "name"])
    .size()
    .reset_index(name="total_comments")
    .sort_values("total_comments", ascending=False)
    .head(5)
)

print("\nPipeline 1 - Top 5 Authors:")
print(top_authors[["name", "total_comments"]].to_string(index=False))


# Pipeline 2: Top 5 most-commented posts
top_posts = (
    comments_df.groupby("post_id")
    .size()
    .reset_index(name="total_comments")
    .sort_values("total_comments", ascending=False)
    .head(5)
)

print("\nPipeline 2 - Top 5 Most-Commented Posts:")
print(top_posts.to_string(index=False))


# Pipeline 3: Published vs Draft posts by author
posts_with_authors = posts_df.merge(
    users_df[["_id", "name"]],
    left_on="author_id",
    right_on="_id",
    suffixes=("_post", "_user")
)

author_status = pd.crosstab(
    posts_with_authors["name"],
    posts_with_authors["status"]
)

# Ensure both status columns exist
for status in ["published", "draft"]:
    if status not in author_status.columns:
        author_status[status] = 0

author_status = author_status[
    ["published", "draft"]
].rename(columns={
    "published": "published_posts",
    "draft": "draft_posts"
})

print("\nPipeline 3 - Published vs Draft Posts:")
print(author_status.to_string())

client.close()
print("\nPandas verification completed!")
