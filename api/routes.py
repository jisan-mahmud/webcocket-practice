from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

@router.get("/")
def home():
    return HTMLResponse(open('static/client.html', 'r').read())
