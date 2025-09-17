from modules.camera_client import get_photo_from_pi, save_photo, show_photo

def main():
    """
    Главная функция для получения и обработки фото с Raspberry Pi
    """
    print("=== Программа получения фото с Raspberry Pi ===\n")
    
    try:
        # Получаем фото с Raspberry Pi
        image = get_photo_from_pi()
        
        # Сохраняем фото в файл
        save_photo(image, "photo_from_pi.jpg")
        
        # Показываем фото (опционально)
        show_photo(image)
        
        print("\n=== Операция завершена успешно! ===")
        
    except ConnectionError as e:
        print(f"\nОшибка подключения: {e}")
        
    except TimeoutError as e:
        print(f"\nОшибка таймаута: {e}")
        
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")

if __name__ == "__main__":
    main()