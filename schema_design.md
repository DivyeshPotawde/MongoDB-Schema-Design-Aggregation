# Blog Database Schema Design — MongoDB

## 1. Overview

The blog application uses MongoDB with three collections: `users`, `posts`, and `comments`. The schema uses references for relationships between collections and embeds small, closely related data where appropriate.

## 2. Collection Design

### Users Collection
Stores user profile information.

```json
{
  "_id": "ObjectId",
  "name": "Aarav Sharma",
  "email": "user1@example.com",
  "role": "author",
  "created_at": "Date"
}
```

### Posts Collection
Stores blog posts and references their authors through `author_id`.

```json
{
  "_id": "ObjectId",
  "author_id": "ObjectId",
  "title": "Introduction to MongoDB",
  "content": "Sample blog post content",
  "tags": ["mongodb", "database"],
  "status": "published",
  "created_at": "Date"
}
```

### Comments Collection
Stores comments separately and references the related post and commenting user.

```json
{
  "_id": "ObjectId",
  "post_id": "ObjectId",
  "user_id": "ObjectId",
  "text": "Great post!",
  "created_at": "Date"
}
```

## 3. Embed vs Reference Decision

**References are used for users, posts, and comments.**

- `posts.author_id` references `users._id`.
- `comments.post_id` references `posts._id`.
- `comments.user_id` references `users._id`.

This design avoids duplicating user and post information. It supports independent updates and allows posts and comments to grow without making user or post documents excessively large.

**Embedding is used for tags** inside each post because tags are a small list of values closely related to the post. They are generally retrieved along with the post and do not require separate documents.

## 4. Benefits

- Clear separation of users, posts, and comments.
- Reduced duplication through references.
- Flexible querying using MongoDB aggregation and `$lookup`.
- Easier maintenance as the number of posts and comments grows.

## 5. Conclusion

The schema uses a hybrid approach: references for relationships between collections and embedded arrays for small related data such as tags. This provides a practical and scalable structure for the blog application.
