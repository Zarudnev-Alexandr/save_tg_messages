from sqlalchemy.ext.asyncio import AsyncSession

from db.models import ChatMessage
from db.settings import async_session_maker


async def save_chat_message_to_db(**kwargs):
    async with async_session_maker() as session:
        chat_message = ChatMessage(**kwargs)
        session.add(chat_message)
        await session.commit()