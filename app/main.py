from fastapi import FastAPI
from app.exceptions.handlers import (
    api_exception_handler,
    database_exception_handler,
    not_found_exception_handler,
    validation_exception_handler
)
from app.exceptions import APIException, DatabaseException, NotFoundException, ValidationException
from app.middleware import LoggingMiddleware
from app.api.routes import router as api_router
from app.scheduler import start_scheduler, shutdown_scheduler

app = FastAPI(title="Free API Finder MCP", description="A Multi-Capability Provider for aggregating and searching free APIs", version="0.1.0")

# Middleware
app.add_middleware(LoggingMiddleware)

# Exception handlers
app.add_exception_handler(APIException, api_exception_handler)
app.add_exception_handler(DatabaseException, database_exception_handler)
app.add_exception_handler(NotFoundException, not_found_exception_handler)
app.add_exception_handler(ValidationException, validation_exception_handler)

# Include routers
app.include_router(api_router, prefix="/api/v1")

# Start scheduler
start_scheduler()

@app.on_event("shutdown")
def shutdown_event():
    shutdown_scheduler()

@app.get("/")
async def root():
    return {"message": "Welcome to Free API Finder MCP"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)