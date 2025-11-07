from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import logging
import uvicorn
from .models.api_response import ApiResponse
from .middleware.config import setup_middleware

# Configure colorized logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Get logger for this module
logger = logging.getLogger(__name__)

# Create FastAPI instance
app = FastAPI(
    title="FastAPI Starter",
    description="A clean FastAPI starter template",
    version="1.0.0",
    openapi_url="/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Setup middleware
setup_middleware(app)

# Setup templates
templates = Jinja2Templates(directory="app")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """
    Home page endpoint that returns HTML content from template
    """
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health", response_model=ApiResponse)
async def health_check():
    """
    Health check endpoint
    """
    return ApiResponse.success(
        data={"status": "healthy"},
        message="Service is running"
    )

if __name__ == "__main__":
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8080,
        log_level="info",
        use_colors=True,
        access_log=True
    )
