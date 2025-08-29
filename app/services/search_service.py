from typing import List, Dict
from app.db.models import FreeAPI
from sqlalchemy.orm import Session
from sqlalchemy import or_, func

class SearchService:
    def __init__(self, db_session: Session):
        self.db_session = db_session
    
    def search_apis(self, query: str, category: str = None, limit: int = 20) -> List[FreeAPI]:
        # Create the query
        db_query = self.db_session.query(FreeAPI).filter(FreeAPI.is_active == 1)
        
        # Add category filter if specified
        if category:
            db_query = db_query.filter(FreeAPI.category == category)
        
        # Add search query filter
        if query:
            db_query = db_query.filter(
                or_(
                    FreeAPI.name.ilike(f'%{query}%'),
                    FreeAPI.description.ilike(f'%{query}%')
                )
            )
        
        # Order by name and limit results
        results = db_query.order_by(FreeAPI.name).limit(limit).all()
        
        return results
    
    def get_categories(self) -> List[str]:
        categories = self.db_session.query(FreeAPI.category).filter(FreeAPI.is_active == 1).distinct().all()
        return [cat[0] for cat in categories if cat[0]]
    
    def get_api_by_id(self, api_id: int) -> FreeAPI:
        return self.db_session.query(FreeAPI).filter(FreeAPI.id == api_id, FreeAPI.is_active == 1).first()
    
    def get_random_api(self) -> FreeAPI:
        return self.db_session.query(FreeAPI).filter(FreeAPI.is_active == 1).order_by(func.random()).first()