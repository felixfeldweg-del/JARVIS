"""
create the api endpoints 
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from SERVER.api.schemas import SessionCreate, SessionOut
from SERVER.persistence.repository import list_sessions_for_user, create_session, get_session, archive_session
from SERVER.persistence.database import get_db_session

routes = APIRouter(prefix="/sessions", tags=["sessions"])

@routes.post("", status_code=201, response_model=SessionOut)
async def create_session_route(session: SessionCreate, db: AsyncSession = Depends(get_db_session)) -> SessionOut:
    new_session = await create_session(db, user_id=session.user_id)
    return new_session

@routes.get("")
async def list_sessions_for_user_route(user_id: str, db: AsyncSession = Depends(get_db_session)) -> list[SessionOut]:
    sessions = await list_sessions_for_user(db, user_id)
    return sessions

@routes.get("/{session_id}")
async def get_session_route(session_id: str, db: AsyncSession = Depends(get_db_session)) -> SessionOut:
    session = await get_session(db, session_id)

    if session is None: 
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@routes.post("/{session_id}/archive")
async def archive_session_route(session_id: str, db: AsyncSession = Depends(get_db_session)) -> SessionOut:
    try:
        session = await archive_session(db, session_id)
    except LookupError:
        raise HTTPException(status_code=404, detail="Session not found")
    return session