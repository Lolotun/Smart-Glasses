import requests
from PIL import Image
import io

url = "http://raspberrypi.local:5001/photo"


try:
    print("Запрашиваю фото с Raspberry Pi...")
    
    response = requests.get(url)
    
    if response.status_code == 200:
        image = Image.open(io.BytesIO(response.content))
        image.save("photo_from_pi.jpg")
        print("Фото успешно сохранено как 'photo_from_pi.jpg'")
        image.show()
    else:
        print(f"Ошибка: Сервер вернул код {response.status_code}")

except requests.exceptions.ConnectionError:
    print("Не могу подключиться к Raspberry Pi")

    print("Проверьте:")

    
    print("- Оба устройства в одной сети Wi-Fi?")
    print("- Правильный IP-адрес?")
    print("- Сервер запущен на Raspberry Pi?")

except Exception as e:
    print(f"Неожиданная ошибка: {e}")