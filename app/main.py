
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.routes import employee_routes, ai_routes
from app.routes import code_generator_routes
from app.routes import policy_routes

app = FastAPI(title="AI Employee Agent")

# Static folder path: app/static
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

# Mount frontend static files
app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)

# Existing Employee CRUD routes
app.include_router(employee_routes.router)
app.include_router(code_generator_routes.router)

# Policy XML Formatter
app.include_router(policy_routes.router)

# Existing Gemini AI routes
app.include_router(ai_routes.router)


@app.get("/")
def home():
    return {"message": "Welcome to AI Employee Agent"}


@app.get("/ui")
def frontend():
    return FileResponse(str(STATIC_DIR / "index.html"))
