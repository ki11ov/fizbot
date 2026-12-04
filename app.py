import os
import threading
from flask import Flask
# Импортируем функцию запуска бота из твоего старого файла (переименуй bot.py в bot_logic.py)
from bot_logic import start_bot 

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

@app.route('/health')
def health():
    return "OK"

def run_bot():
    # Запускаем твоего бота
    start_bot()

if __name__ == "__main__":
    # Запускаем бота в отдельном потоке
    t = threading.Thread(target=run_bot)
    t.start()
    
    # Запускаем веб-сервер на порту, который даст Render
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)