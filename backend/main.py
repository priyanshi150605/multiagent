from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.chat import router as chat_router
from database import connect_to_mongo, close_mongo

app = FastAPI(
    title="Multi-Agent Customer Support API",
    version="1.0.0"
)
app.include_router(chat_router)
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    connect_to_mongo()
    print("Backend Started Successfully")


@app.on_event("shutdown")
def shutdown():
    close_mongo()


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Backend Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }