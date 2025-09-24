from flask import Flask, request
import os
import RPi.GPIO as GPIO
from datetime import datetime
import requests
import threading
import time

app = Flask(__name__)

# Настройка GPIO
BUTTON_PIN = 37
GPIO.setmode(GPIO.BOARD)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Адрес компьютера (нужно заменить на реальный IP твоего ноутбука)
COMPUTER_IP = "192.168.43.1"  # ⚠️ ЗАМЕНИ НА РЕАЛЬНЫЙ IP!
COMPUTER_URL = f"http://{COMPUTER_IP}:5000/receive_photo"

def send_photo_to_computer(photo_path):
    """Отправляет фото на компьютер"""
    try:
        print(f"📤 Отправляем фото на компьютер: {COMPUTER_IP}")
        
        with open(photo_path, 'rb') as photo_file:
            files = {'photo': photo_file}
            data = {'timestamp': datetime.now().isoformat()}
            
            response = requests.post(
                COMPUTER_URL, 
                files=files, 
                data=data,
                timeout=30
            )
            
        if response.status_code == 200:
            print("✅ Фото успешно отправлено на компьютер!")
        else:
            print(f"❌ Ошибка отправки: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Ошибка подключения к компьютеру: {e}")

def make_and_send_photo():
    """Создает фото и отправляет на компьютер"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        photo_path = f"/home/dmitr/vision/last_photo.jpg"
        
        print(f"📸 Делаем фото: {photo_path}")
        os.system(f"libcamera-still -o {photo_path} --nopreview --timeout 1000")
        
        if os.path.exists(photo_path):
            # Отправляем фото в отдельном потоке, чтобы не блокировать кнопку
            thread = threading.Thread(target=send_photo_to_computer, args=(photo_path,))
            thread.start()
        else:
            print("❌ Ошибка создания фото")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def button_callback(channel):
    """Обработчик нажатия кнопки"""
    if GPIO.input(BUTTON_PIN) == GPIO.LOW:  # Кнопка нажата
        print("🔘 Кнопка нажата!")
        make_and_send_photo()

# Настраиваем прерывание по кнопке
GPIO.add_event_detect(BUTTON_PIN, GPIO.FALLING, callback=button_callback, bouncetime=500)

if __name__ == '__main__':
    try:
        print("🚀 Raspberry Pi готов к работе!")
        print("🔘 Кнопка на пине 29")
        print(f"💻 Отправка на компьютер: {COMPUTER_IP}")
        print("⏹️  Нажмите Ctrl+C для выхода")
        
        # Просто ждем нажатий кнопки
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n⏹️  Программа остановлена")
    finally:
        GPIO.cleanup()