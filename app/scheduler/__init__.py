from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.crawler.api_crawler import APICrawler
from app.services.data_processor import DataProcessor
from app.api.dependencies import get_db
import logging

logger = logging.getLogger(__name__)

# Initialize scheduler
scheduler = AsyncIOScheduler()

@scheduler.scheduled_job('interval', hours=24, id='crawl_apis')
def crawl_and_update_apis():
    """Crawl and update APIs daily"""
    try:
        logger.info("Starting daily API crawl and update job")
        
        # Initialize crawler
        crawler = APICrawler()
        
        # Crawl APIs
        apis = crawler.crawl()
        
        if not apis:
            logger.warning("No APIs crawled, skipping update")
            return
        
        # Process and store APIs
        with get_db() as db:
            processor = DataProcessor(db)
            added_count = processor.process_apis(apis)
            logger.info(f"API crawl and update job completed. Added {added_count} new APIs.")
    except Exception as e:
        logger.error(f"Error in daily API crawl and update job: {str(e)}")

def start_scheduler():
    """Start the scheduler"""
    scheduler.start()
    logger.info("Scheduler started")

def shutdown_scheduler():
    """Shutdown the scheduler"""
    scheduler.shutdown()
    logger.info("Scheduler shutdown")