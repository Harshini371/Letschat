from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from app.api import routes_chat, routes_ws

app = FastAPI(title="Chat Application", version="1.0.0")

# ---- Optional: CORS (handy for local/web testing) ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # change to specific domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Include Routers ----
app.include_router(routes_chat.router)
app.include_router(routes_ws.router)

# ---- Health-check root ----
@app.get("/")
async def root():
    return {"status": "ok", "message": "Chat service running"}

# ---- For local run:  uvicorn app.main:app --reload ----
