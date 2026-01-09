from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from database.db import engine
from database import models
from routes.auth_routes import router

app = FastAPI(docs_url=None, redoc_url=None)

models.Base.metadata.create_all(bind=engine)

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# 👇 THIS IS THE KEY
@app.get("/")
def open_register_page():
    return FileResponse("static/register.html")

# API routes
app.include_router(router)
