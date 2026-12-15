
import sqlite3
import os

def create_database(region):
    folder = region.lower()
    os.makedirs(folder, exist_ok=True)

    db_path = os.path.join(folder, "data.db")

    connection = sqlite3.connect(db_path)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print(f"{region} database created successfully!")

if __name__ == "__main__":
    create_database("Mumbai")
    create_database("Singapore")
