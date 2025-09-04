

from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Вставьте сюда токен, который дал @BotFather
BOT_TOKEN = "8286526566:AAF86olcFs45zhFmdN5T-aCHx46BH7ul5vo"

# Функция, которая будет обрабатывать команду /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Привет! Я бот. Напиши мне что-нибудь!')

# Функция, которая будет отвечать на любое текстовое сообщение
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(f'Вы написали: {user_text}')

def main():
    # Создаем приложение и передаем ему токен
    application = Application.builder().token(BOT_TOKEN).build()

    # Добавляем обработчики команд и сообщений
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Запускаем бота на постоянный опрос серверов Telegram
    application.run_polling()

if __name__ == '__main__':
    main()