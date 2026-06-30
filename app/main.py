from fastapi import FastAPI
from app.api import auth
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bookmark Manager API")

app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Bookmark Manager API is running"}
