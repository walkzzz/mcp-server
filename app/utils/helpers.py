import hashlib
import secrets
import re
from typing import List, Any
from app.config import Config
import logging

logger = logging.getLogger(__name__)

def generate_api_key() -> str:
    """Generate a secure API key"""
    return secrets.token_urlsafe(32)

def validate_url(url: str) -> bool:
    """Validate a URL format"""
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return url_pattern.match(url) is not None

def clean_text(text: str) -> str:
    """Clean and normalize text"""
    # Remove extra whitespace and normalize
    return ' '.join(text.split())

def hash_string(text: str) -> str:
    """Hash a string using SHA256"""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def paginate_list(items: List[Any], page: int, page_size: int) -> List[Any]:
    """Paginate a list of items"""
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]

def validate_api_data(api_data: dict) -> bool:
    """Validate API data before storing"""
    required_fields = ['name', 'description', 'url', 'category']
    
    # Check if all required fields are present
    for field in required_fields:
        if field not in api_data or not api_data[field]:
            logger.warning(f"Missing or empty required field: {field}")
            return False
    
    # Validate URL format
    if not validate_url(api_data['url']):
        logger.warning(f"Invalid URL format: {api_data['url']}")
        return False
    
    # Clean text fields
    api_data['name'] = clean_text(api_data['name'])
    api_data['description'] = clean_text(api_data['description'])
    api_data['category'] = clean_text(api_data['category'])
    
    return True