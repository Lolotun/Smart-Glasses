# Smart-Glasses
Software of glasses for blind people, that can detect obstacles, read text and describe surroundings.
# Умные очки для незрячих людей

Проект компьютерного зрения для помощи в навигации.

## Структура проекта

- `raspberry_pi/` - код для Raspberry Pi Zero 2W (камера, быстрый детектор)
- `server/` - код для ноутбука/сервера (анализ, GPT, озвучка)
- `hardware/` - схемы подключения оборудования
- `docs/` - документация

## Быстрый старт

1. **На Raspberry Pi**:
   ```bash
   cd raspberry_pi/
   pip install -r requirements.txt
   python app.py

cd server/
pip install -r requirements.txt
# Настрой config.py с API ключами
python main.py