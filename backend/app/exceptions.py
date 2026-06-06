"""
Custom Exceptions
"""


class AppException(Exception):
    """Base application exception."""
    
    def __init__(self, detail: str, status_code: int = 400, error_code: str = "ERROR"):
        self.detail = detail
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(self.detail)


class AuthenticationException(AppException):
    """Authentication error."""
    
    def __init__(self, detail: str = "Authentication failed"):
        super().__init__(detail, status_code=401, error_code="AUTH_ERROR")


class AuthorizationException(AppException):
    """Authorization error."""
    
    def __init__(self, detail: str = "Permission denied"):
        super().__init__(detail, status_code=403, error_code="FORBIDDEN")


class NotFoundException(AppException):
    """Resource not found."""
    
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(detail, status_code=404, error_code="NOT_FOUND")


class ValidationException(AppException):
    """Validation error."""
    
    def __init__(self, detail: str):
        super().__init__(detail, status_code=422, error_code="VALIDATION_ERROR")


class RateLimitException(AppException):
    """Rate limit exceeded."""
    
    def __init__(self, detail: str = "Rate limit exceeded"):
        super().__init__(detail, status_code=429, error_code="RATE_LIMIT")
