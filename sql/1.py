import sqlite3

conn = sqlite3.connect("1.db")
cur = conn.cursor()
cur.execute("PRAGMA foreign_keys = ON")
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

print("[OK] Таблицы созданы")

groups = [("A-101", 1), ("A-102", 2)]
for name, course in groups:
    cur.execute("INSERT INTO groups (name, course) VALUES(?, ?)", (name, course))
conn.commit()
print("[OK] Группы добавлены")

students = [
    ("Anna", 20, 1),
    ("Maxim", 19, 1),
    ("Artem", 21, 2)
]
for name, age, group_id in students:
    cur.execute("INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)", (name, age, group_id))
conn.commit()
print("[OK] Студенты добавлены")

try:
    cur.execute("INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)", ("Ivan", 21, 999))
    conn.commit()
    print("[ERROR] Студент добавлен в несуществующую группу (так быть не должно!)")

except sqlite3.IntegrityError as e:
    print(f"[OK] Ошибка: {e}")

try:
    cur.execute("DELETE FROM groups WHERE id = 1")
    conn.commit()
    print("[ERROR] Группа удалена, хотя в ней есть студенты (так быть не должно!)")
except sqlite3.IntegrityError as e:
    print(f"[OK] Ошибка: {e}")

conn.close()