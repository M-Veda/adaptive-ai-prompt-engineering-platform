from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.prompt_engine import generate_prompt

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PromptRequest(BaseModel):
    category: str
    user_input: str
    tone: str = "professional"
    creativity: float = 0.8


@app.get("/")
def home():
    return {"message": "AI Prompt Generator API Running"}


@app.post("/generate")
def generate(data: PromptRequest):

    result = generate_prompt(
        data.category,
        data.user_input,
        data.tone,
        data.creativity
    )

    return result