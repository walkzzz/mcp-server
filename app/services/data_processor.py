from typing import List, Dict
from app.db.models import FreeAPI
from sqlalchemy.orm import Session
from app.utils.helpers import validate_api_data
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    def __init__(self, db_session: Session):
        self.db_session = db_session
    
    def process_apis(self, apis: List[Dict]) -> int:
        """Process and store APIs in the database"""
        try:
            added_count = 0
            for api_data in apis:
                # Validate API data
                if not validate_api_data(api_data):
                    logger.warning(f"Invalid API data, skipping: {api_data}")
                    continue
                
                # Check if API already exists
                existing_api = self.db_session.query(FreeAPI).filter(FreeAPI.url == api_data["url"]).first()
                
                if existing_api:
                    # Update existing API
                    existing_api.name = api_data["name"]
                    existing_api.description = api_data["description"]
                    existing_api.category = api_data["category"]
                    # Note: We're not updating last_checked here to avoid too frequent updates
                else:
                    # Add new API
                    new_api = FreeAPI(
                        name=api_data["name"],
                        description=api_data["description"],
                        url=api_data["url"],
                        category=api_data["category"]
                    )
                    self.db_session.add(new_api)
                    added_count += 1
            
            # Commit changes
            self.db_session.commit()
            logger.info(f"Processed {len(apis)} APIs, added {added_count} new APIs")
            return added_count
        except Exception as e:
            logger.error(f"Error processing APIs: {str(e)}")
            self.db_session.rollback()
            return 0