from flask import Flask, request
import os
from datetime import datetime

app = Flask(__name__)

@app.route('/receive_photo', methods=['POST'])
def receive_photo():
    """Принимает фото от Raspberry Pi"""
    try:
        if 'photo' not in request.files:
            return "No photo file", 400
        
        photo_file = request.files['photo']
        timestamp = request.form.get('timestamp', datetime.now().isoformat())
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Создаем папку для фото
        os.makedirs("photos_from_pi", exist_ok=True)
        
        # Сохраняем фото
        filename = f"photos_from_pi/photo_{timestamp}.jpg"
        photo_file.save(filename)
        
        print(f"✅ Получено новое фото: {filename}")
        print(f"📊 Размер: {os.path.getsize(filename)} байт")
        
        return "Photo received successfully", 200
        
    except Exception as e:
        print(f"❌ Ошибка при получении фото: {e}")
        return "Error", 500

if __name__ == '__main__':
    print("🖥️  Компьютер готов принимать фото!")
    print("📡 Ожидание фото от Raspberry Pi...")
    print("🔘 Нажмите кнопку на Raspberry Pi")
    print("⏹️  Нажмите Ctrl+C для выхода")
    
    # Узнаем свой IP
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print(f"💻 IP компьютера: {local_ip}")
    
    app.run(host='0.0.0.0', port=5000)