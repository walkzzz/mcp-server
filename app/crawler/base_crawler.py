import requests
from abc import ABC, abstractmethod
from typing import List, Dict
from bs4 import BeautifulSoup

class BaseCrawler(ABC):
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        })
    
    @abstractmethod
    def crawl(self) -> List[Dict]:
        pass
    
    def get_page(self, url: str) -> BeautifulSoup:
        response = self.session.get(url)
        response.raise_for_status()
        return BeautifulSoup(response.content, 'lxml')
    
    def close(self):
        self.session.close()

# Example implementation
# class ExampleCrawler(BaseCrawler):
#     def __init__(self):
#         super().__init__("https://example.com")
#     
#     def crawl(self) -> List[Dict]:
#         # Implementation here
#         pass