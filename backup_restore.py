
import os
from datetime import datetime
from bson import json_util
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.getenv("MONGODB_URI"))
db = client["BlogDB"]


def backup_collection(collection_name="users"):
    """Back up a collection to a timestamped JSON file. Returns the filename."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{collection_name}_backup_{timestamp}.json"

    backup_data = list(db[collection_name].find())

    with open(filename, "w", encoding="utf-8") as file:
        file.write(json_util.dumps(backup_data, indent=2))

    print(f"Backup created successfully: {filename} ({len(backup_data)} documents)")
    return filename


def restore_collection(filename, collection_name="users", drop_existing=False):
    """Restore a collection from a JSON backup file.

    If drop_existing is True, the target collection is cleared before inserting.
    """
    with open(filename, "r", encoding="utf-8") as file:
        restored_data = json_util.loads(file.read())

    if not restored_data:
        print(f"No documents found in {filename}. Nothing to restore.")
        return 0

    collection = db[collection_name]

    if drop_existing:
        collection.delete_many({})
        print(f"Cleared existing documents in '{collection_name}'.")

    collection.insert_many(restored_data)
    print(f"Restored {len(restored_data)} documents into '{collection_name}'.")
    return len(restored_data)


if __name__ == "__main__":
    # Create a timestamped backup of the users collection
    backup_file = backup_collection("users")

    # Verify the backup by reading it back
    with open(backup_file, "r", encoding="utf-8") as file:
        verified = json_util.loads(file.read())
    print("Backup documents:", len(verified))

    # To restore from a backup, uncomment the line below:
    # restore_collection(backup_file, "users", drop_existing=True)

    client.close()
