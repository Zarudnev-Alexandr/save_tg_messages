import asyncio
import os
from datetime import datetime, time, timedelta

import openai
from aiogram import Bot, Dispatcher, types, F
from dotenv import load_dotenv
from openai import OpenAI

from utils.db_getter import get_summary_logs, get_unique_chats, get_yesterday_messages, delete_yesterday_messages, \
    log_summary_execution, get_settings_string
from utils.db_saver import save_chat_message_to_db
from utils.generate_funcs import generate_gpt_response

load_dotenv()

bot = Bot(os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(F.text, F.text[0] != '/')
async def save_message(message: types.Message):
    if message.chat.type not in ["group", "supergroup"]:
        return
    message_dict = {
        "chat_id": message.chat.id,
        "message_id": message.message_id,
        "user_id": message.from_user.id,
        "username": message.from_user.username,
        "text": message.text,
        "timestamp": datetime.now().date(),
    }
    await save_chat_message_to_db(**message_dict)


# Проверка времени и выполнение саммари
async def check_time(aiogram_bot: Bot):
    while True:
        now = datetime.now()
        target_time = time(19, 40)

        if now.hour == target_time.hour and now.minute in range(target_time.minute, target_time.minute + 2):
            #ПОТОМ ВОССТАНОВИТЬ!!!🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑🤑
            today = now.date()
            yesterday = today - timedelta(days=1)

            # временный кал👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑
            # today = now.date() + timedelta(days=1)
            # yesterday = today - timedelta(days=1)

            # print('💀', today, flush=True)
            # print('❌', yesterday, flush=True)

            # Проверяем, было ли уже саммари сегодня
            executed = await get_summary_logs(today)
            if executed:
                print(f"Саммари за {today} уже выполнено.")
                await asyncio.sleep(60)
                # await asyncio.sleep(30)#❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌
                continue

            # Получаем уникальные чаты
            chat_ids = await get_unique_chats()
            for chat_id in chat_ids:
                # Извлекаем сообщения за вчера
                messages = await get_yesterday_messages(chat_id, yesterday, today)
                texts = [m.text for m in messages if m.text]
                if texts:
                    # Генерируем саммари
                    summary = await generate_gpt_response(texts)
                    await aiogram_bot.send_message(chat_id, f"Саммари за {yesterday}:\n{summary}")

                    # Удаляем сообщения
                    deleted_count = await delete_yesterday_messages(chat_id, yesterday, today)
                    print(f"Удалено {deleted_count} сообщений для чата {chat_id} за {yesterday}.")

                    # Логируем выполнение
                    await log_summary_execution(chat_id, today)

        await asyncio.sleep(60)  # Проверяем каждую минуту
        # await asyncio.sleep(30)  # Проверяем каждую минуту❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌





async def main():
    asyncio.create_task(check_time(bot))
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
