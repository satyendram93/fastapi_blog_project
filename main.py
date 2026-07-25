import os

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from database import Base, engine
from models import Blog
from routers.blog import router as blog_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog API")
app.include_router(blog_router)

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/")
def read_root():
    return {"message": "Blog API is running"}
