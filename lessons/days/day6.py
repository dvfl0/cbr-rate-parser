import json

FILE_NAME = "contacts.json"

class ContactManager:
    def __init__(self):
        self.contacts = {}
        self.used_numbers = []
        self.load_contacts()
    
    def load_contacts(self):
        try:
            with open(FILE_NAME, "r") as f:
                self.contacts = json.load(f)
                self.used_numbers = list(self.contacts.values())
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            print("Ошибка! Файл поврежден. Создаем новый.")
            return {}
    
    def save_contacts(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.contacts, f, ensure_ascii=False, indent=2)

    def add_contact(self):
        name = input("Введите имя: ").title()
        if name in self.contacts:
            print("Такой контакт уже есть!")
            return
        
        phone = input("Введите номер телефона: ")
        if phone in self.used_numbers:
            print("Такой номер уже есть")
            return
        elif phone == "":
            print("Номер не может быть пустым!")
            return
        
        self.contacts[name] = phone
        self.used_numbers.append(phone)        
        self.save_contacts()

        print(f"Контакт {name} добавлен!")
    
    def find_contact(self):
        name = input("Введите имя для поиска: ").strip().title()
        if name in self.contacts:
            print(f"Номер {name}: {self.contacts[name]}")
        else:
            print("Контакт не найден!")

    def show_all(self):
        if self.contacts:
            print("\nВсе контакты:")
            for name, phone in self.contacts.items():
                print(f"{name}: {phone}")
        else:
            print("Телефонная книга пуста!")
    
    def delete_contact(self):
        name = input("Введите имя для удаления: ").strip().title()
        if name in self.contacts:
            self.used_numbers.remove(self.contacts[name])
            del self.contacts[name]            
            self.save_contacts()
            print(f"Контакт {name} удален!")
        else:
            print("Контакт не найден!")
    
    def edit_contact(self):
        name = input("Введите имя контакта: ").strip().title()
        if name not in self.contacts:
            print("Контакт не найден!")
            return
        
        old_phone = self.contacts[name]
        temp_phone = input("Введите новый номер: ")
        
        if temp_phone in self.used_numbers and temp_phone != old_phone:
            print("Этот номер уже занят!")
            return
        
        self.used_numbers.remove(old_phone)
        self.used_numbers.append(temp_phone)
        self.contacts[name] = temp_phone        
        self.save_contacts()

        print(f"Номер контакта {name} изменен на: {temp_phone}")

    def get_menu_choice(self):
        while True:
            choice = input("Выберите действие (1-6): ")
            try:
                choice_num = int(choice)
                if 1 <= choice_num <= 6:
                    return choice_num
                else:
                    print("Введите число от 1 до 6!")
            except ValueError:
                print("Ошибка! Введите число!")
    
    def run(self):
        while True:
            print("\n--- Телефонная книга ---")
            print("1. Добавить контакт")
            print("2. Найти контакт")
            print("3. Показать все контакты")
            print("4. Удалить контакт")    
            print("5. Изменить номер контакта")
            print("6. Выход")
            
            choice = self.get_menu_choice()
            
            if choice == 1:
                self.add_contact()
            elif choice == 2:
                self.find_contact()
            elif choice == 3:
                self.show_all()
            elif choice == 4:
                self.delete_contact()
            elif choice == 5:
                self.edit_contact()
            elif choice == 6:
                print("До свидания!")
                break
            else:
                print("Неверный выбор!")

if __name__ == "__main__":
    app = ContactManager()
    app.run()