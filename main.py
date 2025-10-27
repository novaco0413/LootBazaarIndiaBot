from telegram.ext import Updater, CommandHandler

def start(update, context):
    update.message.reply_text("👋 Welcome to LootBazaar India! Type /deal to see today’s offer.")

def deal(update, context):
    update.message.reply_text("🔥 Today's Loot Deal: https://www.amazon.in/deals?tag=lootbazaari01-21")

def main():
    import os
    token = os.environ["TELEGRAM_TOKEN"]
    updater = Updater(token, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("deal", deal))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
