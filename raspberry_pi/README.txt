How u can connect to raspberry pi zero 2w 
wifi : MyRaspberryNet password: dimkos212
ssh dmitr@raspberrypi.local password: 1234

source bin//venv
python slack_camera.py

also i did service :
sudo nano /etc/systemd/system/camera_service.service
# Перезагружаем systemd
sudo systemctl daemon-reload
# Включаем автозагрузку
sudo systemctl enable camera_service.service
# Запускаем сервис
sudo systemctl start camera_service.service
# Проверяем статус
sudo systemctl status camera_service.service
# Смотрим логи (если есть ошибки)
journalctl -u camera_service.service -f