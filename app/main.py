from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.api.routes import retirement
import os

app = FastAPI(title="Finideas Calculator Engine")

# Include API
app.include_router(retirement.router, prefix="/retirement", tags=["Retirement"])

# Serve static folder
app.mount("/static", StaticFiles(directory="frontend"), name="static")


# Root route → load your calculator
@app.get("/")
def home():
    return FileResponse(os.path.join("frontend", "retirement.html"))