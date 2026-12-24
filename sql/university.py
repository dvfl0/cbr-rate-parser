import sqlite3
import os
# Удаляем файл базы данных при каждом запуске
if os.path.exists("university.db"):
    os.remove("university.db")
    print("[INFO] Старая база удалена")
# 1. Подключаемся к базе данных
conn = sqlite3.connect("university.db")
cur = conn.cursor()

# 2. Создаём таблицу students
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    group_number TEXT
)
""")
conn.commit()

# 3. Добавляем студентов
students = [
    ("Анна", 20, "A-101"),
    ("Петр", 22, "A-102"),
    ("Мария", 19, "A-101")
]

for name, age, group_number in students:
    cur.execute("INSERT INTO students (name, age, group_number) VALUES (?, ?, ?)", (name, age, group_number))
conn.commit()
print(" 3 студента добавлены")

# 4. Выводим всех студентов
cur.execute("SELECT * FROM students")
all_students = cur.fetchall()
print("\n Все студенты:")
for student in all_students:
    print(f"  {student[0]}. {student[1]}, {student[2]} лет, группа {student[3]}")

# 5. Обновляем возраст Петра (id=2)
cur.execute("UPDATE students SET age = 23 WHERE id = 2")
conn.commit()
print("\n Возраст Петра обновлён на 23")

# 6. Удаляем Марию (id=3)
cur.execute("DELETE FROM students WHERE name = 'Мария'")
conn.commit()
print(" Мария удалена")

# 7. Выводим обновлённый список
cur.execute("SELECT * FROM students")
all_students = cur.fetchall()
print("\n Обновлённый список:")
for student in all_students:
    print(f"  {student[0]}. {student[1]}, {student[2]} лет, группа {student[3]}")

conn.close()