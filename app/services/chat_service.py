from app.db.sessions import async_session
from app.models.chat_models import Message, MessageStatus
from app.repo.connection_repo import ConnectionRepo


class ChatService:
    def __init__(self):
        self.conn_repo = ConnectionRepo()

    async def create_connection(self, user_email: str, friend_email: str):
        return await self.conn_repo.create_connection(user_email, friend_email)

    async def get_channels(self, user_email: str):
        return await self.conn_repo.get_user_channels(user_email)
    async def save_message(self, sender_email: str, receiver_email: str, content: str):
        async with async_session() as session:
            msg = Message(
                sender_email=sender_email,
                receiver_email=receiver_email,
                content=content,
                status=MessageStatus.NOT_DELIVERED,
            )
            session.add(msg)
            await session.commit()
            await session.refresh(msg)
            return msg

    async def get_messages(self, user1: str, user2: str):
        async with async_session() as session:
            q = await session.execute(
                f"""
                SELECT * FROM messages
                WHERE (sender_email=:u1 AND receiver_email=:u2)
                   OR (sender_email=:u2 AND receiver_email=:u1)
                ORDER BY timestamp ASC
                """,
                {"u1": user1, "u2": user2}
            )
            return q.fetchall()

