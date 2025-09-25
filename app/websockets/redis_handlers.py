import json
from redis import asyncio as aioredis   # ✅ modern async client
from app.core.config import settings


class RedisHandler:
    """
    Handles Redis Pub/Sub for real-time chat.
    Uses redis.asyncio (built into redis>=4.2) instead of the old aioredis package.
    """

    def __init__(self):
        self.redis = None

    async def connect(self):
        """
        Lazily create a single Redis connection.
        URL comes from settings.REDIS_URL (e.g., redis://host:6379/0).
        """
        if not self.redis:
            self.redis = await aioredis.from_url(
                settings.REDIS_URL,
                decode_responses=True
            )

    async def publish(self, channel: str, message: dict):
        """
        Publish a JSON-serializable message to a channel.
        """
        if not self.redis:
            await self.connect()
        await self.redis.publish(channel, json.dumps(message))

    async def subscribe(self, channel: str):
        """
        Subscribe to a channel and return a PubSub object.
        Caller should use `async for msg in pubsub.listen(): ...`
        """
        if not self.redis:
            await self.connect()
        pubsub = self.redis.pubsub()
        await pubsub.subscribe(channel)
        return pubsub
