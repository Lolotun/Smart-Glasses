from flask import Flask, send_file
import os

app = Flask(__name__)

@app.route('/photo')
def get_photo():
    # Сначала сделайте фото
    os.system("libcamera-still -o /home/dmitr/photo.jpg --nopreview --timeout 1000")
    
    # Отправьте фото
    return send_file("/home/dmitr/photo.jpg")

if __name__ == '__main__':
    print("Сервер запущен! Откройте на ноутбуке:")
    print("http://raspberrypi.local:5001/photo")
    app.run(host='0.0.0.0', port=5001)