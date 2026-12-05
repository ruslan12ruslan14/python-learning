import os
import random_promt
import telebot
import json
import Tg_token
import generation_image
import time
from telebot import types
import threading

bot = telebot.TeleBot(Tg_token.Token)

th1 = threading.Thread(target=None, args=(None, None))

try:
    with open('admin_list.json', 'r') as f:
        admin_list = json.load(f)
except FileNotFoundError:
    with open('admin_list.json', 'w') as f:
        json.dump([6657253887], f)

@bot.message_handler(commands=["start"])
def ai_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_random = types.KeyboardButton("/random")
    markup.add(btn_random)
    bot.send_message(message.chat.id,"1",reply_markup=markup)

@bot.message_handler(commands=["random"])
def random_user_promt(message):
    global th1
    if th1.is_alive():
        bot.send_message(message.chat.id,"Ще не готово")
    else:
        promt = str(random_promt.generate_random_promt())
        print(promt)
        th1 = threading.Thread(target=ai_answer, args=(message, promt))
        th1.start()

@bot.message_handler(content_types=["text"])
def user_promt(message):
    global th1
    if th1.is_alive():
        bot.send_message(message.chat.id, "Ще не готово")
    else:
        promt = str(message.text)
        print(promt)
        th1 = threading.Thread(target=ai_answer, args=(message, promt))
        th1.start()

def ai_answer(message,promt):
    msg = bot.send_message(message.chat.id, "Почекайте генерується це займе приблизно 150 секунд")
    for i in range(1,6):
        generation_image.generate_image(promt)
    for i in range(150,0,-10):
        time.sleep(10)
        bot.edit_message_text(text=f"Почекайте генерується це займе {i} приблизно секунд",
                              chat_id=message.chat.id,
                              message_id=msg.message_id)
    path = 'D:/Comfy-Desktop/ComfyUI-Shared/output'
    try:
        for i in range(1,6):
            bot.send_photo(message.chat.id, open(f'D:/Comfy-Desktop/ComfyUI-Shared/output/sdxl_simple_0000{i}_.png', 'rb'))
            bot.send_photo(6657253887, open(f'D:/Comfy-Desktop/ComfyUI-Shared/output/sdxl_simple_0000{i}_.png', 'rb'))
        bot.edit_message_text(text="Готово",
                                  chat_id=message.chat.id,
                                  message_id=msg.message_id)
        time.sleep(5)
        for i in range(1, 6):
            os.remove(path + f"/sdxl_simple_0000{i}_.png")
    except FileNotFoundError:
        for i in range(1, 6):
            bot.send_message(message.chat.id,"Виникла помилка відправки або генерації")
            os.remove(path + f"/sdxl_simple_0000{i}_.png")

bot.infinity_polling()