import sqlite3

conn = sqlite3.connect("2.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    group_id INTEGER,
    FOREIGN KEY (group_id) REFERENCES groups (id)
)
""")
conn.commit()

groups  = [
    ("A-101", 1),
    ("A-102", 2)
]

for name, course in groups:
    cur.execute("INSERT INTO groups (name, course) VALUES (?, ?)", (name, course))
conn.commit()
print("[OK] Группы добавлены")

students = [
    ("Иван", 21, 1),
    ("Анна", 19, 1),
    ("Мария", 20, 1),
    ("Алексей", 21, 2),
    ("Ренат", 22, 2)
]

for name, age, group_id in students:
    cur.execute("INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)", (name, age, group_id))
conn.commit()
print("[OK] Студенты добавлены")

cur.execute("""SELECT name FROM students 
    WHERE group_id IN (SELECT id FROM groups WHERE course = 1)
""")
rows = cur.fetchall()
print("\n Все студенты первого курса:")
for row in rows:
    print(f"  {row[0]}")

try:
    cur.execute("BEGIN")

    cur.execute("INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)", ("Матвей", 20, 1))
    cur.execute("INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)", ("Петр", 22, 999))
    
    conn.commit()
    print("[OK] Все изменения сохранены")

except sqlite3.IntegrityError as e:
      conn.rollback()
      print("[ERROR] Транзакци откачена: {e}")

cur.execute("""DELETE FROM students
    WHERE group_id IN (SELECT id FROM groups WHERE course = 2)
""")
conn.commit()

cur.execute("SELECT name FROM students")
rows = cur.fetchall()
print("\n Все оставшиеся студенты:")
for row in rows:
    print(f"  {row[0]}")