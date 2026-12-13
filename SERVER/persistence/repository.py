"""
Session and Message creation Handeling, commits and archiving
"""
from uuid import uuid4
from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from SERVER.persistence.models import Session as SessionModel
from SERVER.persistence.models import Message as MessageModel

async def create_session(db: AsyncSession, user_id: str) -> SessionModel:
    new_session = SessionModel(id=str(uuid4()), user_id=user_id)
    db.add(new_session)
    await db.commit()
    await db.refresh(new_session)
    return new_session

async def append_message(db: AsyncSession, session_id: str, role: str, content: str) -> MessageModel:
    session = await db.get(SessionModel, session_id)
    if session is None:
        raise LookupError(f"unknown session:{session_id}")
    new_message = MessageModel(session_id =session_id, role = role, content = content)
    db.add(new_message)

    session.updated_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(new_message)
    return new_message

async def get_session(db: AsyncSession, session_id: str) -> SessionModel | None:
    session = await db.get(SessionModel, session_id)
    return session

async def get_history(db: AsyncSession, session_id: str) -> list[MessageModel]:
    stmt = select(MessageModel).where(MessageModel.session_id == session_id).order_by(MessageModel.id)
    result = await db.execute(stmt)
    return result.scalars().all()

async def list_sessions_for_user(db: AsyncSession, user_id: str) -> list[SessionModel]:

    stmt = select(SessionModel).where(SessionModel.user_id == user_id).order_by(SessionModel.created_at.desc())
    result = await db.execute(stmt)
    return result.scalars().all()

async def archive_session(db: AsyncSession, session_id: str) -> SessionModel:
    session = await db.get(SessionModel, session_id)
    if session is None:
            raise LookupError(f"unknown session:{session_id}")
    if session.status == "archived":
        return session

    session.status = "archived"
    session.updated_at = datetime.now(timezone.utc) 

    await db.commit()
    await db.refresh(session)
    return session