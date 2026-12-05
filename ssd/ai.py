import asyncio
from pathlib import Path
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL

# Создаём подключение к OpenAI
client = OpenAI(api_key=OPENAI_API_KEY)

# Загружаем системную инструкцию
PROMPT = Path("PROMPT-v1.md").read_text(encoding="utf-8")

# Храним историю диалогов пользователей
user_history = {}

def generate_answer(user_id, message):
    history = user_history.setdefault(user_id, [])

    history.append({
        "role": "user",
        "content": message
    })

    history = history[-12:]

    response = client.responses.create(
        model=OPENAI_MODEL,
        instructions=PROMPT,
        input=history
    )

    answer = response.output_text

    history.append({
        "role": "assistant",
        "content": answer
    })

    user_history[user_id] = history[-12:]

    return answer

async def ask_ai(user_id, message):
    return await asyncio.to_thread(
        generate_answer,
        user_id,
        message
    )