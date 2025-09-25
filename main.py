from fastapi import FastAPI
from app.api import routes_chat, routes_ws
from app.models.chat import Base
from app.db.session import engine

app = FastAPI(title="Chat Service")

# include REST + WS routes
app.include_router(routes_chat.router)
app.include_router(routes_ws.router)

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
