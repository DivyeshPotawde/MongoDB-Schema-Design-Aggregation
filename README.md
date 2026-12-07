# MongoDB – Schema Design and Aggregation

## Overview

This repository contains my MongoDB internship learning module, focused on understanding NoSQL database concepts and implementing practical database operations using Python and PyMongo.

The module explores document-oriented data modeling, schema design, CRUD operations, query optimization, aggregation pipelines, data validation, and database backup and restore.

## Concepts Covered

- **Document Model:** JSON vs BSON, collections, documents, `_id`, and ObjectId.
- **Schema Design:** Embedding vs referencing and relationship modeling.
- **CRUD Operations:** Insert, find, update, and delete using PyMongo.
- **Query Operators:** Filtering, projection, sorting, pagination, and comparison operators.
- **Indexing:** Single-field, compound, unique, and TTL indexes.
- **Aggregation Framework:** `$match`, `$group`, `$project`, `$sort`, `$lookup`, and `$unwind`.
- **Schema Validation:** Document validation using `$jsonSchema`.
- **PyMongo:** MongoDB connections, connection strings, and ObjectId conversion.
- **MongoDB Atlas:** Cluster configuration, database users, and IP access management.
- **Backup and Restore:** Database backup and restoration workflows.

## Practical Exercises

### 1. MongoDB Schema Design
- Designed a blog database structure involving users, posts, and comments.
- Explored embedding and referencing relationships.
- Documented schema design decisions.

### 2. Aggregation Pipelines
- Built aggregation pipelines using MongoDB operators.
- Practised grouping, filtering, joining, and transforming documents.
- Compared aggregation results with Pandas verification.

### 3. Data Hygiene and Backup
- Implemented scripts to identify and fix inconsistent documents.
- Worked with database backup and restore operations.
- Practised maintaining consistent data structures.

## Project Structure

```text
02_MongoDB/
│
├── aggregation_pipelines.py
├── backup_restore.py
├── data_hygiene.py
├── pandas_verification.py
├── schema_design.md
├── setup_data.py
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- MongoDB
- PyMongo
- MongoDB Aggregation Framework
- Pandas
- MongoDB Atlas

## Learning Objective

The objective of this module is to understand NoSQL database design and develop practical skills in managing, querying, validating, and processing MongoDB documents using Python.

---

*Part of my AI/ML internship learning journey.*
