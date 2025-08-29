#!/usr/bin/env python3

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.models import Base, FreeAPI
from configs.config import config

def init_db():
    # Create the database engine
    engine = create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False})
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    # Create a session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    # Add some sample data if the table is empty
    if db.query(FreeAPI).count() == 0:
        sample_apis = [
            FreeAPI(
                name="JSONPlaceholder",
                description="A free online REST API that you can use whenever you need some fake data.",
                url="https://jsonplaceholder.typicode.com/",
                category="Testing"
            ),
            FreeAPI(
                name="OpenWeatherMap",
                description="Get current weather, daily forecast for 16 days, and 3-hourly forecast 5 days for your city.",
                url="https://openweathermap.org/api",
                category="Weather"
            ),
            FreeAPI(
                name="REST Countries",
                description="Get information about countries via a RESTful API.",
                url="https://restcountries.com/",
                category="Geography"
            )
        ]
        
        db.add_all(sample_apis)
        db.commit()
        print("Sample data added to the database.")
    else:
        print("Database already contains data.")
    
    db.close()
    print("Database initialized successfully.")

if __name__ == "__main__":
    init_db()