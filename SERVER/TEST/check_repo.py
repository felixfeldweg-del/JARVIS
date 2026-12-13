import asyncio

from SERVER.persistence.database import SessionLocal, init_db
from SERVER.persistence.repository import get_history, list_sessions_for_user


async def main() -> None:
    await init_db()
    async with SessionLocal() as db:
        sessions = await list_sessions_for_user(db, "felix")
        print("Sessions:", len(sessions))
        if not sessions:
            return
        session = sessions[0]
        print("id:", session.id)
        print("status:", session.status)
        print("created_at:", session.created_at, "| tz:", session.created_at.tzinfo)
        history = await get_history(db, session.id)
        print("Verlauf:", [(m.role, m.content) for m in history])


asyncio.run(main())