from datetime import datetime

from fastapi.params import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db import models
from db.settings import get_db, async_session_maker


async def get_settings_string():
    async with async_session_maker() as session:  # Используем async_session_maker напрямую
        query = select(models.SettingsStrings).filter_by(id=1)
        result = await session.execute(query)
        settings_string = result.scalars().first()
        return settings_string


async def get_summary_logs(today):
    async with async_session_maker() as session:
        query = select(models.SummaryLogs).filter_by(summary_date=today)
        result = await session.execute(query)
        executed = result.scalars().fetchall()
        return executed


# Получение сообщений за вчера для чата
async def get_yesterday_messages(chat_id: int, yesterday: datetime.date, today: datetime.date):
    async with async_session_maker() as session:
        query = select(models.ChatMessage).filter(
            models.ChatMessage.chat_id == chat_id,
            models.ChatMessage.timestamp >= yesterday,
            models.ChatMessage.timestamp < today
        )
        result = await session.execute(query)
        messages = result.scalars().all()
        return messages


# Удаление сообщений за вчера для чата
async def delete_yesterday_messages(chat_id: int, yesterday: datetime.date, today: datetime.date):
    async with async_session_maker() as session:
        query = select(models.ChatMessage).filter(
            models.ChatMessage.chat_id == chat_id,
            models.ChatMessage.timestamp >= yesterday,
            models.ChatMessage.timestamp < today
        )
        result = await session.execute(query)
        messages = result.scalars().all()
        for message in messages:
            await session.delete(message)
        await session.commit()
        return len(messages)


# Логирование выполнения саммари
async def log_summary_execution(chat_id: int, summary_date: datetime.date):
    async with async_session_maker() as session:
        summary_log = models.SummaryLogs(chat_id=chat_id, summary_date=summary_date)
        session.add(summary_log)
        await session.commit()


# Получение уникальных чатов
async def get_unique_chats():
    async with async_session_maker() as session:
        query = select(models.ChatMessage.chat_id).distinct()
        result = await session.execute(query)
        chat_ids = [row[0] for row in result]
        return chat_ids
