import os
import shutil
from datetime import datetime

def create_project_structure():
    base_dir = "projects"
    if os.path.exists(base_dir):
        answer = input(f"Папка '{base_dir}' уже существует. Удалить и создать заново? (y/n): ")
        if answer.lower() == 'y':
            shutil.rmtree(base_dir)
            print(f"Папка '{base_dir}' удалена.")
        else:
            answer1 = input(f"Хотите создать другую папку с проектами? (y/n): ")     
            if answer1.lower() == 'y':
                answer2 = input(f"Как будет называться папка: ")
                base_dir = answer2
            else:
                print("Операция отменена.")
                return
    
    os.makedirs(base_dir, exist_ok=True)

    for i in range(1, 6):
        project_dir = os.path.join(base_dir, f"project_{i}")
        os.makedirs(project_dir, exist_ok=True)

        file_dir = os.path.join(project_dir, "info.txt")
        with open(file_dir, "w") as f:
            f.write(f"Project {i} created at {datetime.now().strftime('%Y-%m-%d')}")
    print(f"Создано папок в папке: {os.path.abspath(base_dir)}")
    print("Содержимое:")
    for item in os.listdir(base_dir):
        print(item)

if __name__ == "__main__":
    create_project_structure()