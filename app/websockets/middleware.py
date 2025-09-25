from jose import JWTError, jwt
from fastapi import Websocket, WebSocketDisconnect
from app.core.config import settings

async def verify_ws_token(websocket: Websocket):
    """verify JWT from websocket query parameters."""
    token = websocket.query_params.get("token")
    if not token:
        await websocket.close(code=1008)
        return None
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        await websocket.close(code=1008)
        raise WebSocketDisconnect(code=1008)
    
