from fastapi import APIRouter, Depends, HTTPException
from app.db.models import FreeAPI
from app.api.dependencies import get_db
from app.services.api_service import APIService
from sqlalchemy.orm import Session
from typing import List

router = APIRouter()

@router.get("/search", response_model=List[FreeAPI])
def search_apis(query: str, limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    service = APIService(db)
    results = service.search_apis(query, limit, offset)
    return results

@router.get("/categories", response_model=List[str])
def get_categories(db: Session = Depends(get_db)):
    service = APIService(db)
    categories = service.get_all_categories()
    return categories

@router.get("/random", response_model=List[FreeAPI])
def get_random_apis(count: int = 5, db: Session = Depends(get_db)):
    service = APIService(db)
    results = service.get_random_apis(count)
    return results