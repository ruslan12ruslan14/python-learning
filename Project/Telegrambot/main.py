import telebot
import secret_info
import weather

bot = telebot.TeleBot(secret_info.Token)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id,"Це бот для відправки погоди\n"
                                          "в Твоєму місті /info")

@bot.message_handler()
def city_command(message):
    if weather.get_temperature(weather.get_cords(message.text)) is not None:
        bot.send_message(message.chat.id,f"Країна: {weather.get_country(message.text)}\n"
                                              f"Місто: {weather.get_city(message.text)}\n"
                                              f"Температура:{weather.get_temperature(weather.get_cords(message.text))}\n"
                                              f"Швидкість вітру:{weather.get_wind_speed(weather.get_cords(message.text))}")
    else:
        bot.send_message(message.chat.id, f"Інформація про місто {message.text} не знайдено")

bot.infinity_polling()