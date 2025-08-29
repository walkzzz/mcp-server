from typing import List, Optional
from app.db.models import FreeAPI
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from app.cache import Cache
import logging

logger = logging.getLogger(__name__)

class APIService:
    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.cache = Cache()
    
    def search_apis(self, query: str, limit: int = 10, offset: int = 0) -> List[FreeAPI]:
        """Search APIs by name or description"""
        # Try to get from cache first
        cache_key = f"search:{query}:{limit}:{offset}"
        cached_result = self.cache.get(cache_key)
        
        if cached_result:
            logger.info(f"Found {len(cached_result)} APIs for query '{query}' in cache")
            return [FreeAPI(**api) for api in cached_result]
        
        try:
            results = self.db_session.query(FreeAPI).filter(
                or_(
                    FreeAPI.name.contains(query),
                    FreeAPI.description.contains(query)
                )
            ).offset(offset).limit(limit).all()
            
            # Cache the results
            self.cache.set(cache_key, [api.__dict__ for api in results], expire=300)  # Cache for 5 minutes
            
            logger.info(f"Found {len(results)} APIs for query '{query}'")
            return results
        except Exception as e:
            logger.error(f"Error searching APIs: {str(e)}")
            return []
    
    def get_apis_by_category(self, category: str, limit: int = 10, offset: int = 0) -> List[FreeAPI]:
        """Get APIs by category"""
        # Try to get from cache first
        cache_key = f"category:{category}:{limit}:{offset}"
        cached_result = self.cache.get(cache_key)
        
        if cached_result:
            logger.info(f"Found {len(cached_result)} APIs in category '{category}' in cache")
            return [FreeAPI(**api) for api in cached_result]
        
        try:
            results = self.db_session.query(FreeAPI).filter(
                FreeAPI.category == category
            ).offset(offset).limit(limit).all()
            
            # Cache the results
            self.cache.set(cache_key, [api.__dict__ for api in results], expire=600)  # Cache for 10 minutes
            
            logger.info(f"Found {len(results)} APIs in category '{category}'")
            return results
        except Exception as e:
            logger.error(f"Error getting APIs by category: {str(e)}")
            return []
    
    def get_random_apis(self, count: int = 5) -> List[FreeAPI]:
        """Get random APIs"""
        # Try to get from cache first
        cache_key = f"random:{count}"
        cached_result = self.cache.get(cache_key)
        
        if cached_result:
            logger.info(f"Retrieved {len(cached_result)} random APIs from cache")
            return [FreeAPI(**api) for api in cached_result]
        
        try:
            results = self.db_session.query(FreeAPI).order_by(func.random()).limit(count).all()
            
            # Cache the results
            self.cache.set(cache_key, [api.__dict__ for api in results], expire=120)  # Cache for 2 minutes
            
            logger.info(f"Retrieved {len(results)} random APIs")
            return results
        except Exception as e:
            logger.error(f"Error getting random APIs: {str(e)}")
            return []
    
    def get_all_categories(self) -> List[str]:
        """Get all unique categories"""
        # Try to get from cache first
        cache_key = "categories"
        cached_result = self.cache.get(cache_key)
        
        if cached_result:
            logger.info(f"Found {len(cached_result)} categories in cache")
            return cached_result
        
        try:
            results = self.db_session.query(FreeAPI.category).distinct().all()
            categories = [row[0] for row in results]
            
            # Cache the results
            self.cache.set(cache_key, categories, expire=3600)  # Cache for 1 hour
            
            logger.info(f"Found {len(categories)} categories")
            return categories
        except Exception as e:
            logger.error(f"Error getting categories: {str(e)}")
            return []