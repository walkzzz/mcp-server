class APIException(Exception):
    """Base exception for API errors"""
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class DatabaseException(APIException):
    """Exception for database errors"""
    def __init__(self, message: str):
        super().__init__(message, 500)

class NotFoundException(APIException):
    """Exception for not found errors"""
    def __init__(self, message: str):
        super().__init__(message, 404)

class ValidationException(APIException):
    """Exception for validation errors"""
    def __init__(self, message: str):
        super().__init__(message, 400)