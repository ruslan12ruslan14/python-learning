import telebot
import random
import token
from telebot import types

bot = telebot.TeleBot(token.Token)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id,"1")
bot.infinity_polling()