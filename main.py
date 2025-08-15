import logging
import random
from flask import Flask, request
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8343880100:AAHQZkUaJ7nykeuX1ImdEK6mxtwj6fzT4gw"
BOT_USERNAME = "penpenwork"  
WEBHOOK_URL = f"https://ТВОЙ-ДОМЕН/render/railway/vercel/{TOKEN}"  # URL for webhook

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Data 
CHANNEL_POSTS = [
    {'chat_id': -1002677092600, 'message_id': 5, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 6, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 7, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 8, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 9, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 10, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 11, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 12, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 13, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 14, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 15, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 16, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 17, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 18, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 19, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 20, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 21, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 22, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 23, 'preview_text': 'Фильм рекомендация'}
]

# Flask 
app = Flask(__name__)
application = Application.builder().token(TOKEN).build()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [[InlineKeyboardButton("Да!", callback_data='start_recommendations')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    welcome_text = (
        "Привет, это рекомендательный бот «Покебола с предсказанием» (@penpenwork)! "
        "Хотите подобрать, что посмотреть на выходные?"
    )
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)


async def show_random_post(update: Update, context: ContextTypes.DEFAULT_TYPE, is_callback: bool = False) -> None:
    post = random.choice(CHANNEL_POSTS)
    keyboard = [
        [
            InlineKeyboardButton("🎲 Выбрать другой тайтл", callback_data='new_recommendation'),
            InlineKeyboardButton("✅ Спасибо, годится!", callback_data='finish'),
            InlineKeyboardButton("✨ Попробовать снова", callback_data='restart')
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    context.user_data['current_post'] = post

    try:
        if is_callback:
            await update.callback_query.message.reply_text("🎲 Новая рекомендация:")

        await context.bot.copy_message(
            chat_id=update.effective_chat.id,
            from_chat_id=post['chat_id'],
            message_id=post['message_id']
        )
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="👇 Что думаешь об этой рекомендации?",
            reply_markup=reply_markup
        )
    except Exception as e:
        logging.error(f"Error copying post: {e}")
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=f"{post['preview_text']}\n\n❗ Не удалось загрузить полный пост",
            reply_markup=reply_markup
        )


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == 'start_recommendations':
        await show_random_post(update, context, is_callback=False)
    elif query.data == 'new_recommendation':
        await show_random_post(update, context, is_callback=True)
    elif query.data == 'restart':
        await start(update, context)
    elif query.data == 'finish':
        await query.edit_message_text("Спасибо за использование бота! Увидимся снова! 👋")


# Flask
@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), application.bot)
    application.update_queue.put_nowait(update)
    return "OK", 200


def main():
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_callback))

    import asyncio
    asyncio.run(application.bot.set_webhook(WEBHOOK_URL))

    app.run(host="0.0.0.0", port=5000)


if __name__ == "__main__":
    main()
