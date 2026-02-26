from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from app.api.routes import router

app = FastAPI(
    title="Domain-Specific RAG Chatbot",
    version="1.0.0"
)

# Include existing API routes (/ask)
app.include_router(router)

# Mount static files
app.mount("/static", StaticFiles(directory="app/ui/static"), name="static")

# Templates directory
templates = Jinja2Templates(directory="app/ui/templates")

# UI route
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})