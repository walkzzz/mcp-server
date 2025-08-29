import click
from app.db.models import FreeAPI
from app.api.dependencies import get_db
from app.crawler.api_crawler import APICrawler
from app.services.data_processor import DataProcessor
import logging

logger = logging.getLogger(__name__)

@click.group()
def cli():
    """Free API Finder CLI"""
    pass

@cli.command()
def crawl():
    """Crawl and update APIs"""
    try:
        click.echo("Starting API crawl...")
        crawler = APICrawler()
        apis = crawler.crawl()
        
        if not apis:
            click.echo("No APIs crawled.")
            return
        
        with get_db() as db:
            processor = DataProcessor(db)
            added_count = processor.process_apis(apis)
            click.echo(f"Successfully crawled and added {added_count} new APIs.")
    except Exception as e:
        logger.error(f"Error in CLI crawl command: {str(e)}")
        click.echo(f"Error: {str(e)}")

@cli.command()
def stats():
    """Show database statistics"""
    try:
        with get_db() as db:
            total_apis = db.query(FreeAPI).count()
            categories = db.query(FreeAPI.category).distinct().count()
            click.echo(f"Total APIs: {total_apis}")
            click.echo(f"Total Categories: {categories}")
    except Exception as e:
        logger.error(f"Error in CLI stats command: {str(e)}")
        click.echo(f"Error: {str(e)}")

if __name__ == "__main__":
    cli()