
import sqlite3
import os

def replicate_data():
    source = "mumbai/data.db"
    destination = "singapore/data.db"

    if not os.path.exists(source):
        print("Mumbai database not found!")
        return

    source_db = sqlite3.connect(source)
    destination_db = sqlite3.connect(destination)

    source_db.backup(destination_db)

    source_db.close()
    destination_db.close()

    print("Data replication successful!")
    print("Mumbai to Singapore completed!")

if __name__ == "__main__":
    replicate_data()
