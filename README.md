# Kerala Trip Assist AI

## Project Description
Kerala Trip Assist AI is a smart travel chatbot for **Telegram**, built with Python. It helps users plan trips in Kerala by answering travel questions, suggesting tourist places, recommending food, and guiding trip planning using a language model.

## Project Working Report
This project runs as a Telegram bot (using `python-telegram-bot`) that connects to the OpenRouter API with an OpenAI-compatible client. The bot keeps a separate conversation history for every Telegram chat and responds to user messages as a Kerala travel assistant.

The system works like this:
- The bot loads environment variables from a .env file.
- It initializes the OpenAI client using the API key from OPENAI_API_KEY.
- A system prompt is set to act like a professional Kerala trip planner.
- User messages from Telegram are sent to the LLM along with prior chat context.
- The model returns travel guidance, which the bot sends back in the chat.

## How to Use the Project

### 1. Create your Telegram bot
1. Open Telegram and chat with [@BotFather](https://t.me/BotFather).
2. Send `/newbot` and follow the steps.
3. Copy the bot token BotFather gives you.

### 2. Install Python dependencies
Open the project folder in a terminal and run:

```bash
pip install -r requirments.txt
```

### 3. Set up your API keys
Create a `.env` file in the project folder and add your keys:

```env
OPENAI_API_KEY=your_openrouter_api_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
```

### 4. Run the bot
Start the bot with:

```bash
python chatbotai.py
```

Then open your bot in Telegram and send `/start`.

## Bot Commands
- `/start` - greet the assistant and start a fresh conversation
- `/reset` - clear the conversation memory
- Any other text message - ask your Kerala trip question

## Features
- Kerala-focused travel guidance
- Tourist place recommendations
- Trip planning assistance
- Food and local experience suggestions
- Chat-based interface on Telegram
- Per-chat memory for ongoing conversation
- Easy deployment with Python

## Troubleshooting
If the bot does not respond, ensure:
- Python is installed
- Dependencies are installed
- The `.env` file has a valid OPENAI_API_KEY and TELEGRAM_BOT_TOKEN
- The bot is started from the project folder and the terminal is still running

## Technologies Used
- Python
- python-telegram-bot
- OpenAI-compatible API via OpenRouter
- Python-dotenv

## Notes
Chat memory is kept in the bot's memory, so it resets when the bot restarts. This is a lightweight AI travel assistant project designed for learning. It can be expanded by adding features such as hotel suggestions, route planning, budget calculations, and destination maps.
