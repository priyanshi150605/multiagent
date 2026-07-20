from fastapi import APIRouter
from pydantic import BaseModel

from agents.router import route_message

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):
    return route_message(request.message)