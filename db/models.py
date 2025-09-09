from sqlalchemy import DateTime, func, BigInteger, String, Integer, Date
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    created: Mapped[DateTime] = mapped_column(DateTime, default=func.now())
    updated: Mapped[DateTime] = mapped_column(DateTime, default=func.now(), onupdate=func.now())


class SettingsStrings(Base):
    __tablename__ = "settings_strings"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    gpt_prompt: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    gpt_token: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    timezone: Mapped[str] = mapped_column(
        String,
        default="Europe/Moscow",
        nullable=False,
    )


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        index=True,
    )
    chat_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    message_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    user_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    username: Mapped[str] = mapped_column(
        String,
        nullable=True,
    )
    text: Mapped[str] = mapped_column(
        String,
        nullable=True,
    )
    timestamp: Mapped[Date] = mapped_column(
        Date,
        nullable=False,
    )


class SummaryLogs(Base):
    __tablename__ = "summary_logs"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        index=True,
    )
    chat_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )
    summary_date: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False,
    )
    executed_at: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False,
        default=func.now(),
    )
    
