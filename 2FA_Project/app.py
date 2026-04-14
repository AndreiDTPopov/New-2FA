from flask import Flask, render_template, request
import telebot
import random

# Инициализация
TOKEN = '8689912998:AAGFL1SifWd0kH5BSdzBbiBgSezlx6N__LA'
bot = telebot.TeleBot(TOKEN, threaded=False)
telebot.apihelper.CONNECT_TIMEOUT = 30 # Увеличиваем время ожидания до 30 секунд
app = Flask(__name__)

# Данные для входа (можно менять)
valid_users = {"admin": "123"}
active_codes = {} # Храним коды в формате {chat_id: "код"}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    login_input = request.form.get('login')
    pass_input = request.form.get('password')
    chat_id = request.form.get('chat_id')

    # Проверка пароля
    if login_input in valid_users and valid_users[login_input] == pass_input:
        # Генерация 4-значного кода
        code = str(random.randint(1000, 9999))
        active_codes[chat_id] = code
        
        # Отправка в ТГ
        try:
            bot.send_message(chat_id, f"🔐 Твой код подтверждения: {code}")
            return render_template('verify.html', chat_id=chat_id)
        except Exception as e:
            return f"Ошибка: Бот не смог отправить сообщение. Вы нажали /start в боте? ({e})"
    
    return "<h1>Ошибка: Неверный логин или пароль!</h1><a href='/'>Назад</a>"

@app.route('/check', methods=['POST'])
def check():
    chat_id = request.form.get('chat_id')
    user_code = request.form.get('code')

    # Проверка кода
    if active_codes.get(chat_id) == user_code:
        return "<h1>✅ УСПЕХ! Вы вошли в секретную зону.</h1>"
    else:
        return "<h1>❌ КОД НЕВЕРЕН!</h1><a href='/'>Попробовать снова</a>"

if __name__ == '__main__':
    app.run(debug=True)
