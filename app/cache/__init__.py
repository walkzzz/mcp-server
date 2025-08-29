import redis
from app.config import Config
import json
import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

class Cache:
    def __init__(self):
        self.redis_client = redis.Redis(
            host=Config.REDIS_HOST,
            port=Config.REDIS_PORT,
            db=Config.REDIS_DB,
            password=Config.REDIS_PASSWORD,
            decode_responses=True
        )
    
    def get(self, key: str) -> Optional[Any]:
        """Get a value from cache"""
        try:
            value = self.redis_client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            logger.error(f"Error getting value from cache: {str(e)}")
            return None
    
    def set(self, key: str, value: Any, expire: int = 3600) -> bool:
        """Set a value in cache"""
        try:
            serialized_value = json.dumps(value)
            result = self.redis_client.setex(key, expire, serialized_value)
            return result
        except Exception as e:
            logger.error(f"Error setting value in cache: {str(e)}")
            return False
    
    def delete(self, key: str) -> bool:
        """Delete a value from cache"""
        try:
            result = self.redis_client.delete(key)
            return result > 0
        except Exception as e:
            logger.error(f"Error deleting value from cache: {str(e)}")
            return False
    
    def exists(self, key: str) -> bool:
        """Check if a key exists in cache"""
        try:
            return self.redis_client.exists(key) > 0
        except Exception as e:
            logger.error(f"Error checking key existence in cache: {str(e)}")
            return False