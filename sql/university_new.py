import sqlite3
import os

def main():
    # Удаляем старую базу, чтобы создать новую с правильной структурой
    if os.path.exists("university.db"):
        os.remove("university.db")
        print("[INFO] Старая база удалена")

    conn = sqlite3.connect("university.db")
    cur = conn.cursor()
    
    # Создаём таблицу с 4 колонками
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        group_id INTEGER
    )
    """)
    conn.commit()
    
    # Добавляем студентов
    students = [
        ("Анна", 20, 1),
        ("Петр", 22, 2),
        ("Мария", 19, 1),
        ("Алексей", 23, 1),
        ("Елена", 21, 2),
        ("Иван", 18, 3),
        ("Ольга", 24, 3)
    ]
    
    for name, age, group_id in students:
        cur.execute("INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)", (name, age, group_id))
    conn.commit()
    print("Студенты добавлены")
    
    # Задание 1: Все студенты
    cur.execute("SELECT name, age, group_id FROM students")
    rows = cur.fetchall()
    print("\nЗадание 1: Все студенты")
    for row in rows:
        print(f"  {row[0]}, {row[1]} лет, группа {row[2]}")
    
    # Задание 2: Студенты старше 20 лет
    cur.execute("SELECT name, age, group_id FROM students WHERE age > 20 ORDER BY name")
    rows = cur.fetchall()
    print("\nЗадание 2: Студенты старше 20 лет")
    for row in rows:
        print(f"  {row[0]}, {row[1]} лет, группа {row[2]}")
    
    # Задание 3: Количество студентов в группах
    cur.execute("SELECT group_id, COUNT(*) FROM students GROUP BY group_id")
    rows = cur.fetchall()
    print("\nЗадание 3: Количество студентов по группам")
    for row in rows:
        print(f"  Группа {row[0]}: {row[1]} студентов")
    
    # Задание 4: Средний возраст
    cur.execute("SELECT AVG(age) FROM students")
    avg_age = cur.fetchone()[0]
    print(f"\nЗадание 4: Средний возраст студентов: {avg_age:.1f} лет")
    
    conn.close()

if __name__ == "__main__":
    main()