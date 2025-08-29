from fastapi import Request
from fastapi.responses import JSONResponse
import time
import logging

logger = logging.getLogger(__name__)

class LoggingMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive)
        start_time = time.time()
        
        # Log the request
        logger.info(f"{request.method} {request.url}")
        
        async def send_with_logging(response):
            # Calculate and log the response time
            process_time = time.time() - start_time
            logger.info(f"{request.method} {request.url} - Completed in {process_time:.4f}s")
            await send(response)
        
        await self.app(scope, receive, send_with_logging)