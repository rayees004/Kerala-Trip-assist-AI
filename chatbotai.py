from dotenv import load_dotenv
import asyncio
import copy
import logging
import os
from openai import OpenAI
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
initial_message =[
     {"role": "system", "content": "Your are a trip planner in Kerala. You are an expert in Kerala Tourism, locations, food,events, etc. You are able to guid users to plan their vation to Kerala. You should respond professionally. Response shouldn't 200 words"},
        {
            "role": "assistant",
            "content": "hello, I am Rayees Ai bot trip Assistant, your expert trip planner. How can I help you?"
        }
]

# Telegram message size limit
TELEGRAM_MAX_LENGTH = 4096

# Chat memory: one conversation per Telegram chat (replaces st.session_state)
chat_histories = {}


def get_history(chat_id):
    if chat_id not in chat_histories:
        chat_histories[chat_id] = copy.deepcopy(initial_message)
    return chat_histories[chat_id]


def get_response_from_llm(messages):
    completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages= messages
    )
    return completion.choices[0].message.content


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    chat_histories[chat_id] = copy.deepcopy(initial_message)
    await update.message.reply_text(initial_message[1]["content"])


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    chat_histories[chat_id] = copy.deepcopy(initial_message)
    await update.message.reply_text("Conversation cleared. " + initial_message[1]["content"])


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    if not user_message:
        return
    chat_id = update.effective_chat.id
    messages = get_history(chat_id)

    new_message = {
        "role":"user",
        "content":user_message
    }
    messages.append(new_message)

    await context.bot.send_chat_action(chat_id=chat_id, action=ChatAction.TYPING)
    try:
        # the OpenAI client is blocking, so run it off the event loop
        response = await asyncio.to_thread(get_response_from_llm, messages)
    except Exception:
        logger.exception("LLM request failed")
        messages.pop()  # drop the unanswered message so history stays consistent
        await update.message.reply_text("Sorry, something went wrong. Please try again in a moment.")
        return

    if response:
        response_message = {
        "role":"assistant",
        "content":response
        }
        messages.append(response_message)
        for i in range(0, len(response), TELEGRAM_MAX_LENGTH):
            await update.message.reply_text(response[i:i + TELEGRAM_MAX_LENGTH])


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set. Add it to your .env file.")

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Kerala Trip Assistant bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
