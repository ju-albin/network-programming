import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.executescript("""
CREATE TABLE IF NOT EXISTS persons (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS scores (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    taskNumber INTEGER NOT NULL,
    points INTEGER NOT NULL,
    personID INTEGER NOT NULL REFERENCES persons(id) ON DELETE CASCADE
);
""")

with open("score2.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:  # hoppa över tomma rader
            continue

        parts = line.split(" ")
        task = int(parts[1])
        firstName = parts[2]
        lastName = parts[3]
        score = int(parts[4])

conn.commit()
conn.close()