# app/api/routes_chat.py
from fastapi import APIRouter, Depends
from app.core.security import verify_token
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["Chat"])
chat_service = ChatService()

@router.post("/connect")
async def connect_users(friend_email: str, current_user: str = Depends(verify_token)):
    await chat_service.create_connection(current_user, friend_email)
    return {"message": f"Connection created between {current_user} and {friend_email}"}

@router.get("/channels")
async def get_user_channels(current_user: str = Depends(verify_token)):
    channels = await chat_service.get_channels(current_user)
    return {"channels": channels}

@router.get("/messages")
async def get_messages(friend_email: str, current_user: str = Depends(verify_token)):
    msgs = await chat_service.get_messages(current_user, friend_email)
    return {"messages": [dict(row) for row in msgs]}