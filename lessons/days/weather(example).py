import requests

def get_weather(city):
    """Получает погоду для указанного города"""
    url = f"https://wttr.in/{city}?format=%C+%t+%w"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            temperature = response.text.strip()
            return temperature
        else:
            return None
    except requests.exceptions.RequestException:
        return None

def main():
    while True:
        city = input("\nВведите город (или 'выход' для завершения): ").strip()
        
        if city.lower() == "выход":
            print("До свидания!")
            break
        
        if not city:
            print("Город не может быть пустым!")
            continue
        
        temp = get_weather(city)
        
        if temp:
            print(f"📋 {temp}")
        else:
            print(f"⚠️ Не удалось получить погоду для {city}. Проверьте название города.")

if __name__ == "__main__":
    main()