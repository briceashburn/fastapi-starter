"""
Combined request middleware for logging and timing HTTP requests.
"""

import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from typing import Callable

logger = logging.getLogger(__name__)

class RequestMiddleware(BaseHTTPMiddleware):
    """
    Combined middleware to log all incoming HTTP requests with timing information.
    """
    
    def __init__(self, app):
        """
        Initialize the request middleware.
        
        Args:
            app: The ASGI application
        """
        super().__init__(app)
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process the request, measure timing, and log basic information.
        
        Args:
            request: The incoming HTTP request
            call_next: The next middleware/route handler in the chain
            
        Returns:
            The HTTP response with timing headers added
        """
        start_time = time.perf_counter()
        
        # Extract client information
        client_host = getattr(request.client, 'host', 'unknown') if request.client else 'unknown'
        
        # Process the request
        try:
            response = await call_next(request)
            
            # Calculate processing time
            process_time = time.perf_counter() - start_time
            
            # Add timing header
            response.headers["X-Process-Time"] = f"{process_time:.6f}"
            
            # Log basic request information
            logger.info(
                f"{request.method} {request.url.path} | "
                f"Status: {response.status_code} | "
                f"Time: {process_time:.6f}s | "
                f"Client: {client_host}"
            )
            
            return response
            
        except Exception as e:
            # Calculate processing time even for errors
            process_time = time.perf_counter() - start_time
            
            # Log error with timing information
            logger.error(
                f"ERROR: {request.method} {request.url.path} | "
                f"Error: {str(e)} | "
                f"Time: {process_time:.6f}s | "
                f"Client: {client_host}"
            )
            raise
