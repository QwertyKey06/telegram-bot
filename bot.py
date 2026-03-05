









import telebot
import os

TOKEN = os.environ.get("8672594640:AAEuoXRncHqOC358GnQO2ewidY1VHbS94iQ")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Бот работает 🚀")

bot.polling(none_stop=True)





