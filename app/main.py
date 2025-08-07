from fastapi import FastAPI
from app.api.routes import router as api_router
from app.core.middleware import log_request_time

app = FastAPI()

# Add middleware
app.middleware("http")(log_request_time)

# Include routes
app.include_router(api_router)
