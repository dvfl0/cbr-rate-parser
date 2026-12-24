import json
from datetime import datetime

FILE_NAME = "tasks.json"

class TaskManager:
    def __init__(self):
        """Инициализация менеджера задач. Загружает сохранённые задачи."""
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        """Загружает задачи из JSON-файла."""
        try:
            with open(FILE_NAME, "r") as f:
                self.tasks = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []
    
    def save_tasks(self):
        """Сохраняет задачи в JSON-файл."""
        with open(FILE_NAME, "w") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)
    
    def add_task(self):
        """Добавляет новую задачу."""
        title = input("Введите задачу: ").strip()
        if not title:
            print("Задача не может быть пустой!")
            return
        
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Задача '{title}' добавлена!")
    
    def show_all(self):
        """Показывает все задачи с их статусом."""
        if not self.tasks:
            print("📭 Нет задач!")
            return
        
        print("\n--- Все задачи ---")
        for task in self.tasks:
            status = "✓" if task["done"] else " "
            print(f"{task['id']}. [{status}] {task['title']} (создана: {task['created_at']})")
    
    def mark_done(self):
        """Отмечает задачу как выполненную по её ID."""
        self.show_all()
        try:
            task_id = int(input("Введите номер задачи: "))
            for task in self.tasks:
                if task["id"] == task_id:
                    task["done"] = True
                    self.save_tasks()
                    print(f"✅ Задача '{task['title']}' выполнена!")
                    return
            print("❌ Задача не найдена!")
        except ValueError:
            print("Ошибка! Введите число!")
    
    def delete_task(self):
        """Удаляет задачу по её ID."""
        self.show_all()
        try:
            task_id = int(input("Введите номер задачи: "))
            # enumerate нужен, чтобы получить индекс элемента для удаления
            for i, task in enumerate(self.tasks):
                if task["id"] == task_id:
                    title = task["title"]
                    del self.tasks[i]
                    self.save_tasks()
                    print(f"🗑️ Задача '{title}' удалена!")
                    return
            print("❌ Задача не найдена!")
        except ValueError:
            print("Ошибка! Введите число!")
    
    def get_menu_choice(self):
        """Возвращает корректный выбор пользователя из меню."""
        while True:
            try:
                choice = int(input("\nВыберите действие (1-5): "))
                if 1 <= choice <= 5:
                    return choice
                print("Введите число от 1 до 5!")
            except ValueError:
                print("Ошибка! Введите число!")
    
    def run(self):
        """Главный цикл программы."""
        while True:
            print("\n--- 📝 Менеджер задач ---")
            print("1. Показать все задачи")
            print("2. Добавить задачу")
            print("3. Отметить как выполненную")
            print("4. Удалить задачу")
            print("5. Выход")
            
            choice = self.get_menu_choice()
            
            if choice == 1:
                self.show_all()
            elif choice == 2:
                self.add_task()
            elif choice == 3:
                self.mark_done()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                print("До свидания! 👋")
                break

if __name__ == "__main__":
    app = TaskManager()
    app.run()