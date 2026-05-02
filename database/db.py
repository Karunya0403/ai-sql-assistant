import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY,
    name TEXT,
    branch TEXT,
    status TEXT,
    date TEXT
)
""")

data = [
    (1, "John", "Chennai", "active", "2026-04-20"),

    (2, "Priya", "Coimbatore", "inactive", "2026-04-21"),
    (3, "Arun", "Chennai", "active", "2026-04-21"),

    (4, "Meena", "Bangalore", "failed", "2026-04-22"),
    (5, "Kiran", "Chennai", "inactive", "2026-04-22"),
    (6, "Divya", "Chennai", "failed", "2026-04-22"),

    (7, "Ravi", "Coimbatore", "active", "2026-04-23"),
    (8, "Sneha", "Bangalore", "inactive", "2026-04-23"),
    (9, "Amit", "Chennai", "active", "2026-04-23"),
    (10, "Neha", "Chennai", "failed", "2026-04-23"),
]
cursor.executemany("INSERT INTO clients VALUES (?, ?, ?, ?, ?)", data)

conn.commit()
conn.close()

print("Database created successfully!")