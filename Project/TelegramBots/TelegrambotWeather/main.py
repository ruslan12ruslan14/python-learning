import telebot
import secret_info
import weather
from telebot import types
import json

bot = telebot.TeleBot(secret_info.Token)

try:
    with open("admin_list.json", "r")as file:
        admin_list = json.load(file)
except FileNotFoundError:
    with open("admin_list.json", "w") as file:
        json.dump([6657253887], file)
    with open("admin_list.json", "r") as file:
        admin_list = json.load(file)

button_weather = types.InlineKeyboardButton("Дізнатися погоду", callback_data="weather")
button_info = types.InlineKeyboardButton("Інформація про бота", callback_data="info")
button_add_favorite_city = types.InlineKeyboardButton("Додати своє улюблене місто",callback_data="add_favorite_city")
button_favorite_city = types.InlineKeyboardButton("Переглянути погоду в улюбленому місті",callback_data="favorite_city")
button_menu = types.InlineKeyboardButton("Повернутися меню", callback_data="menu")

@bot.message_handler(commands=["start"])
def start(message):
    main_menu(message.chat.id)
    with open(f"user_ids/{message.from_user.id}.json", "w") as f:
        user = [
            message.from_user.id,
            message.from_user.first_name,
            message.from_user.last_name,
            message.from_user.username
        ]
        json.dump(user, f)

@bot.message_handler(commands=["admin"])
def admin_console(message):
    if message.from_user.id in admin_list:
        bot.send_message(message.chat.id,"Введи ID кому хочеш написати")
        bot.register_next_step_handler(message, admin_message_id)
    else:
        bot.send_message(message.chat.id,f"Гарна спроба {message.from_user.first_name.lower().strip()}")

def admin_message_id(message):
    sms = [message.text]
    bot.send_message(message.chat.id, "Напиши що хочеш надіслати")
    bot.register_next_step_handler(message, admin_message_sms_count,sms)

def admin_message_sms_count(message, sms):
    sms.append(message.text)
    bot.send_message(message.chat.id, "Напишіть скільки раз продублювати повідомлення")
    bot.register_next_step_handler(message, admin_send_message, sms)

def admin_send_message(message, sms):
    try:
        sms.append(int(message.text))
        for i in range(0,int(sms[2])):
            bot.send_message(sms[0],sms[1])
    except ValueError:
        bot.send_message(message.chat.id, "Ти щось не так вказав дибіл")

def city_command(message):
    func_weather(message.chat.id, message.text)

def main_menu(chat_id):

    markup = types.InlineKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.row(button_weather, button_info)
    markup.row(button_add_favorite_city, button_favorite_city)
    bot.send_message(chat_id, "Це бот для відправки погоди в твоєму місті", reply_markup=markup)

def func_weather(message,data):
    markup = types.InlineKeyboardMarkup(one_time_keyboard=True,resize_keyboard=True)
    markup.add(button_menu)
    city_data = weather.get_city_data(data)
    weather_codes = {0: "☀️ Ясно", 1: "🌤️ Переважно ясно", 2: "⛅ Мінлива хмарність", 3: "☁️ Хмарно", 45: "🌫️ Туман",
                     48: "🌫️ Туман з памороззю", 51: "🌦️ Слабка мряка", 53: "🌦️ Помірна мряка", 55: "🌦️ Сильна мряка",
                     56: "🧊 Слабка крижана мряка", 57: "🧊 Сильна крижана мряка", 61: "🌧️ Слабкий дощ",
                     63: "🌧️ Помірний дощ", 65: "🌧️ Сильний дощ", 66: "🧊 Слабкий крижаний дощ",
                     67: "🧊 Сильний крижаний дощ", 71: "❄️ Слабкий сніг", 73: "❄️ Помірний сніг", 75: "❄️ Сильний сніг",
                     77: "❄️ Снігові зерна", 80: "🌧️ Слабка злива", 81: "🌧️ Помірна злива", 82: "🌧️ Сильна злива",
                     85: "🌨️ Слабка снігова злива", 86: "🌨️ Сильна снігова злива", 95: "⛈️ Гроза",
                     96: "⛈️ Гроза зі слабким градом", 97: "⛈️ Сильна гроза", 99: "⛈️ Гроза із сильним градом"}
    if city_data is not None:
        weather_data = weather.get_weather(city_data["cords"])
        bot.send_message(message,f"Країна: {city_data["country"]}\nМісто: {city_data["name"]}\nТемпература:{weather_data["temperature"]}\nШвидкість вітру:{weather_data["wind_speed"]}\nПогода:{weather_codes[weather_data["code"]]}",reply_markup=markup)
    else:
        bot.send_message(message, f"Інформація про місто {data} не знайдено",reply_markup=markup)

def add_favorite_city(message):
    markup = types.InlineKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add(button_menu)
    city = weather.get_city_data(message.text)
    if city is not None:
        with open(f"user_info/{message.from_user.id}.txt", "w") as f:
            f.write(city["name"])
            bot.send_message(message.chat.id,"Місто успішно збережено",reply_markup=markup)
    else:
        bot.send_message(message.chat.id,"Виникла помилка перевірте ім'я та спробуйте пізніше",reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_weather(call):
    bot.answer_callback_query(call.id)
    if call.data == "weather":
        bot.send_message(call.message.chat.id,"Введи назву міста на англійській мові")
        bot.register_next_step_handler(call.message,city_command)
    elif call.data == "info":
        markup = types.InlineKeyboardMarkup(one_time_keyboard=True,resize_keyboard=True)
        markup.add(button_weather)
        bot.send_message(call.message.chat.id, "Привіт це мій тест бот який показує погоду у місті назву якого ти введеш на англійскій мові я тільки починаю тренуватися писати ТГ боти на пайтон", reply_markup=markup)
    elif call.data == "menu":
        main_menu(call.message.chat.id)
    elif call.data == "add_favorite_city":
        bot.send_message(call.message.chat.id, "Введи назву міста на англійській мові щоб додати своє улюблене місто")
        bot.register_next_step_handler(call.message, add_favorite_city)
    elif call.data == "favorite_city":
        markup = types.InlineKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        markup.add(button_menu)
        try:
            with open(f"user_info/{call.message.chat.id}.txt", "r") as f:
                data = f.read()
                if data == "":
                    bot.send_message(call.message.chat.id,"Немає інформації про улюблене місто",reply_markup=markup)
                else:
                    func_weather(call.message.chat.id,data)
        except FileNotFoundError:
            bot.send_message(call.message.chat.id, "Ви ще не додали інформацію про улюблене місто")
bot.infinity_polling()