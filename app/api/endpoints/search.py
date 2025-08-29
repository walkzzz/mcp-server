from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.models import FreeAPI
from app.services.search_service import SearchService
from app.api.dependencies import get_db

router = APIRouter()

@router.get("/search", response_model=List[dict])
async def search_apis(
    q: str = Query(..., min_length=1, description="Search query"),
    category: Optional[str] = Query(None, description="Filter by category"),
    limit: int = Query(20, le=100, description="Maximum number of results to return"),
    db: Session = Depends(get_db)
):
    search_service = SearchService(db)
    results = search_service.search_apis(q, category, limit)
    return [
        {
            "id": api.id,
            "name": api.name,
            "description": api.description,
            "url": api.url,
            "category": api.category,
            "added_date": api.added_date,
            "last_checked": api.last_checked
        }
        for api in results
    ]

@router.get("/categories", response_model=List[str])
async def get_categories(db: Session = Depends(get_db)):
    search_service = SearchService(db)
    return search_service.get_categories()

@router.get("/random", response_model=dict)
async def get_random_api(db: Session = Depends(get_db)):
    search_service = SearchService(db)
    api = search_service.get_random_api()
    if api:
        return {
            "id": api.id,
            "name": api.name,
            "description": api.description,
            "url": api.url,
            "category": api.category,
            "added_date": api.added_date,
            "last_checked": api.last_checked
        }
    return {"message": "No active APIs found"}