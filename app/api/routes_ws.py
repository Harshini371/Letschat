from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from app.websockets.manager import ConnectionManager
from app.websockets.redis_handlers import RedisHandler
from app.core.security import verify_token
from app.services.chat_service import ChatService
import json
import asyncio

router = APIRouter()
manager = ConnectionManager()
chat_service = ChatService()
redis = RedisHandler()

@router.on_event("startup")
async def startup_event():
    await redis.connect()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, user_email: str = Depends(verify_token)):
    await manager.connect(user_email, websocket)

    pubsub = await redis.subscribe(user_email)

    async def listen_to_redis():
        async for msg in pubsub.listen():
            if msg["type"] == "message":
                await manager.send_personal_message(msg["data"], user_email)

    asyncio.create_task(listen_to_redis())

    try:
        while True:
            data = await websocket.receive_text()
            data_json = json.loads(data)
            receiver = data_json["receiver"]
            content = data_json["content"]

            msg = await chat_service.save_message(user_email, receiver, content)
            await redis.publish(receiver, {"sender": user_email, "content": content})
    except WebSocketDisconnect:
        manager.disconnect(user_email)
