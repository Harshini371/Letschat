# app/repositories/connection_repo.py
from sqlalchemy import select, or_
from app.db.sessions import async_session
from app.models.connections import Connection

class ConnectionRepo:
    async def create_connection(self, user_email: str, friend_email: str):
        async with async_session() as session:
            # check if reverse connection exists
            exists = await session.execute(
                select(Connection).where(
                    or_(
                        (Connection.user_email == user_email) & (Connection.friend_email == friend_email),
                        (Connection.user_email == friend_email) & (Connection.friend_email == user_email),
                    )
                )
            )
            if exists.scalars().first():
                return  # already connected

            conn = Connection(user_email=user_email, friend_email=friend_email)
            session.add(conn)
            await session.commit()
            await session.refresh(conn)
            return conn

    async def get_user_channels(self, email: str):
        async with async_session() as session:
            result = await session.execute(
                select(Connection.friend_email)
                .where(Connection.user_email == email)
            )
            # also fetch reversed connections
            result2 = await session.execute(
                select(Connection.user_email)
                .where(Connection.friend_email == email)
            )
            friends = set(row[0] for row in result.fetchall() + result2.fetchall())
            return list(friends)
