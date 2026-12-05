import telebot
import TELEGRAM_TOKEN

bot = telebot.TeleBot(TELEGRAM_TOKEN.token)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id,"Це бот для обучення нейросеті цього бота\n"
                                          "              \\/        \\/         \\/    \n"
                                          "         @My_test_auto139576_bot")

bot.infinity_polling()