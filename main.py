from fastapi import FastAPI
from api.websocket import router as ws_router
from api.routes import router as api_router

app = FastAPI()

app.include_router(api_router)
app.include_router(ws_router)
