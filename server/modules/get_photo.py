import requests
from PIL import Image
import io

def get_photo_from_pi(camera_url="http://raspberrypi.local:5001/photo"):
    """
    Получает фото с Raspberry Pi камеры
    
    Args:
        camera_url (str): URL endpoint камеры на Raspberry Pi
    
    Returns:
        PIL.Image.Image: Объект изображения
    """
    try:
        print("Запрашиваю фото с Raspberry Pi...")
        
        response = requests.get(camera_url, timeout=10)
        
        if response.status_code == 200:
            image = Image.open(io.BytesIO(response.content))
            print("Фото успешно получено с Raspberry Pi")
            return image
        else:
            raise Exception(f"Сервер вернул код {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        error_msg = "Не могу подключиться к Raspberry Pi\nПроверьте:\n"
        error_msg += "- Оба устройства в одной сети Wi-Fi?\n"
        error_msg += "- Правильный IP-адрес?\n"
        error_msg += "- Сервер запущен на Raspberry Pi?"
        raise ConnectionError(error_msg)
        
    except requests.exceptions.Timeout:
        raise TimeoutError("Таймаут подключения к Raspberry Pi")
        
    except Exception as e:
        raise Exception(f"Ошибка при получении фото: {e}")

def save_photo(image, filename="photo_from_pi.jpg"):
    """
    Сохраняет изображение в файл
    
    Args:
        image (PIL.Image.Image): Объект изображения
        filename (str): Имя файла для сохранения
    """
    try:
        image.save(filename)
        print(f"Фото успешно сохранено как '{filename}'")
        return filename
    except Exception as e:
        raise Exception(f"Ошибка при сохранении фото: {e}")

def show_photo(image):
    """
    Показывает изображение
    
    Args:
        image (PIL.Image.Image): Объект изображения
    """
    try:
        image.show()
        print("Изображение открыто для просмотра")
    except Exception as e:
        print(f"Не удалось открыть изображение: {e}")