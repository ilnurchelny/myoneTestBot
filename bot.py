from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

 

def start(update, context):

    update.message.reply_text('Привет! Как дела?')

 

def echo(update, context):

    text = update.message.text.lower()

    if 'хорошо' in text or 'отлично' in text:

        update.message.reply_text('Рад это слышать! 😊')

    elif 'плохо' in text or 'не очень' in text:

        update.message.reply_text('Надеюсь, скоро станет лучше! 💪')

    else:

        update.message.reply_text('Спасибо, что написал!!!')

 

def main():

    updater = Updater("8286526566:AAF86olcFs45zhFmdN5T-aCHx46BH7ul5vo", use_context=True)

    dp = updater.dispatcher

 

    dp.add_handler(CommandHandler("start", start))

    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))

 

    updater.start_polling()

    updater.idle()

 

if __name__ == '__main__':

    main()