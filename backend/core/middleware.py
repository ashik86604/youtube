"""Common middleware and decorators."""

from functools import wraps
from rest_framework.response import Response
from rest_framework import status


def require_authentication(view_func):
    """Decorator to require authentication."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        return view_func(request, *args, **kwargs)
    return wrapper


def require_creator(view_func):
    """Decorator to require user to be a creator."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        if not request.user.profile.is_creator:
            return Response(
                {'error': 'You must be a creator to perform this action'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return view_func(request, *args, **kwargs)
    return wrapper


class RequestLoggingMiddleware:
    """Middleware to log API requests."""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Log incoming request
        import logging
        logger = logging.getLogger(__name__)
        logger.info(f"{request.method} {request.path}")
        
        response = self.get_response(request)
        return response
