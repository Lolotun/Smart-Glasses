from flask import Flask, request
import os
import RPi.GPIO as GPIO
from datetime import datetime
import requests
import threading
import time

# Настройка GPIO
BUTTON_PIN = 37
GPIO.setmode(GPIO.BOARD)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Переменная для отслеживания состояния кнопки
button_pressed = False

def button_callback(channel):
    """Функция, которая вызывается при нажатии кнопки"""
    global button_pressed
    
    # Проверяем текущее состояние кнопки
    current_state = GPIO.input(BUTTON_PIN)
    
    if current_state == GPIO.LOW and not button_pressed:
        # Кнопка только что нажата
        button_pressed = True
        print("🎯 КНОПКА НАЖАТА! (контакт замкнут на GND)")
        print(f"📅 Время: {datetime.now().strftime('%H:%M:%S')}")
        print("👉 Кнопка подключена к пину 26")
        print("---")
        
    elif current_state == GPIO.HIGH and button_pressed:
        # Кнопка отпущена
        button_pressed = False
        print("🔄 Кнопка отпущена")
        print("---")

# Настраиваем прерывание для отслеживания изменений на кнопке
GPIO.add_event_detect(BUTTON_PIN, GPIO.BOTH, callback=button_callback, bouncetime=200)

def main():
    print("🚀 Программа запущена!")
    print("🔘 Кнопка подключена к пину 26")
    print("📝 При нажатии кнопки здесь появится сообщение")
    print("⏹️  Нажмите Ctrl+C для выхода")
    print("=" * 40)
    
    try:
        # Бесконечный цикл, чтобы программа не завершалась
        while True:
            time.sleep(0.1)  # Небольшая задержка чтобы не нагружать CPU
            
    except KeyboardInterrupt:
        print("\n⏹️  Программа остановлена")
    finally:
        GPIO.cleanup()
        print("✅ GPIO очищены")

# Запускаем программу
if __name__ == '__main__':
    main()