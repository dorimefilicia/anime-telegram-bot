#import logging
#import random
#from flask import Flask, request
#from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
#from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
#import os
#from dotenv import load_dotenv
import logging, os, random
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN is not set.")

BOT_USERNAME = os.getenv("BOT_USERNAME")
APP_URL = os.getenv("APP_URL")
if not APP_URL:
    raise ValueError("APP_URL is not set.")

PORT = int(os.getenv("PORT", "8080"))
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = f"{APP_URL}{WEBHOOK_PATH}"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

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
    {'chat_id': -1002677092600, 'message_id': 23, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 25, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 25, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 26, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 27, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 28, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 29, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 30, 'preview_text': 'Фильм рекомендация'},
    {'chat_id': -1002677092600, 'message_id': 31, 'preview_text': 'Фильм рекомендация'}
]

# Flask 
#app = Flask(__name__)
#application = Application.builder().token(TOKEN).build()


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
    keyboard = [[
        InlineKeyboardButton("🎲 Выбрать другой тайтл", callback_data="new_recommendation"),
        InlineKeyboardButton("✅ Спасибо, годится!", callback_data="finish"),
        InlineKeyboardButton("✨ Попробовать снова", callback_data="restart"),
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    context.user_data["current_post"] = post

    if is_callback:
        await context.bot.send_message(chat_id=update.effective_chat.id, text="🎲 Новая рекомендация:")

    try:
        await context.bot.copy_message(
            chat_id=update.effective_chat.id,
            from_chat_id=post["chat_id"],
            message_id=post["message_id"]
        )
    except Exception as e:
        logging.error(f"Error copying post (chat {post['chat_id']} msg {post['message_id']}): {e}")
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=f"{post['preview_text']}\n\n❗ Не удалось загрузить полный пост",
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


def main():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_callback))

    # Secret token for webhook verification
    secret_token = os.getenv("WEBHOOK_SECRET_TOKEN")

    application.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path=WEBHOOK_PATH,
        webhook_url=WEBHOOK_URL,
        secret_token=secret_token,
    )

if __name__ == "__main__":
    main()
