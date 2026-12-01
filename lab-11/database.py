import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.executescript("""
DROP TABLE IF EXISTS scores;
DROP TABLE IF EXISTS persons;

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

        cur.execute(
            "SELECT id FROM persons WHERE firstName=? AND lastName=?",
            (firstName,lastName)
        )
        row = cur.fetchone()

        if row is None:
            cur.execute(
                "INSERT INTO persons(firstName, lastName) VALUES(?,?)",
                (firstName,lastName)
            )
            person_id = cur.lastrowid
        else:
            person_id = row[0]

        cur.execute(
            "INSERT INTO scores(taskNumber, points, personID) VALUES(?,?,?)",
            (task,score,person_id)
        )

svar = input("\nVisa tabellerna? (j/n): ")

if svar.lower() == "j":
    cur.execute("SELECT COUNT(*) FROM persons")
    print("Personer: ", cur.fetchone()[0])
    cur.execute("SELECT COUNT(*) FROM scores")
    print("Poängrader: ", cur.fetchone()[0])


def print_query(title, sql):
    print(f"\n{title}:")
    cur.execute(sql)
    for row in cur.fetchall():
        print(row)

print_query("De 10 personerna med högst poäng", """
    SELECT p.firstName, p.lastName, SUM(s.points) AS total
    FROM persons p
    JOIN scores s ON s.personID = p.id
    GROUP BY p.id
    ORDER BY total DESC
    LIMIT 10
""")

print_query("De 10 svåraste uppgifterna", """
    SELECT taskNumber, SUM(points) AS total
    FROM scores
    GROUP BY taskNumber
    ORDER BY total ASC
    LIMIT 10
""")

conn.commit()
conn.close()