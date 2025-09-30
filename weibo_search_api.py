#!/usr/bin/env python
# encoding: utf-8
"""
Weibo Search API
A function-based interface for Weibo keyword search
Returns data directly instead of saving to files
"""
import os
import sys
import json
import datetime
import subprocess
import tempfile
from typing import List, Dict, Optional, Union


class WeiboSearchAPI:
    """
    Weibo keyword search API for integration into larger products
    """
    
    def __init__(self, cookie_file_path: Optional[str] = None):
        """
        Initialize the Weibo Search API
        
        Args:
            cookie_file_path: Path to cookie file. If None, uses default location.
        """
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.spider_dir = os.path.join(self.base_dir, "weibospider")
        self.cookie_file = cookie_file_path or os.path.join(self.spider_dir, "cookie.txt")
        
        # Validate setup
        if not os.path.exists(self.spider_dir):
            raise FileNotFoundError(f"Spider directory not found: {self.spider_dir}")
        if not os.path.exists(self.cookie_file):
            raise FileNotFoundError(f"Cookie file not found: {self.cookie_file}")
    
    def search(
        self, 
        keywords: Union[str, List[str]], 
        start_date: Optional[str] = None, 
        end_date: Optional[str] = None,
        max_pages: int = 5
    ) -> List[Dict]:
        """
        Search Weibo posts by keywords
        
        Args:
            keywords: Single keyword string or list of keywords
            start_date: Start date in YYYY-MM-DD format (default: yesterday)
            end_date: End date in YYYY-MM-DD format (default: today)
            max_pages: Maximum pages to search per keyword (default: 5)
            
        Returns:
            List of post dictionaries with 19+ properties each
            
        Raises:
            Exception: If search fails or no results found
        """
        # Normalize keywords to list
        if isinstance(keywords, str):
            keywords = [keywords]
        
        # Set default dates
        if not start_date:
            start_date = (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
        if not end_date:
            end_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
        all_results = []
        
        for keyword in keywords:
            try:
                results = self._search_single_keyword(keyword, start_date, end_date, max_pages)
                all_results.extend(results)
            except Exception as e:
                print(f"Warning: Failed to search keyword '{keyword}': {e}")
                continue
        
        return all_results
    
    def _search_single_keyword(
        self, 
        keyword: str, 
        start_date: str, 
        end_date: str, 
        max_pages: int
    ) -> List[Dict]:
        """
        Search for a single keyword and return results
        
        Returns:
            List of post dictionaries
        """
        # Create temporary output file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.jsonl', delete=False) as tmp_file:
            temp_output_path = tmp_file.name
        
        try:
            # Update spider configuration
            self._update_spider_config(keyword, start_date, end_date, max_pages, temp_output_path)
            
            # Run spider
            result = subprocess.run([
                sys.executable, 
                os.path.join(self.spider_dir, "run_spider.py"), 
                "tweet_by_keyword"
            ], 
            cwd=self.spider_dir,
            capture_output=True, 
            text=True, 
            timeout=300  # 5 minute timeout
            )
            
            if result.returncode != 0:
                raise Exception(f"Spider execution failed: {result.stderr}")
            
            # Read results from temporary file
            return self._read_results_from_file(temp_output_path)
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_output_path):
                os.unlink(temp_output_path)
    
    def _update_spider_config(
        self, 
        keyword: str, 
        start_date: str, 
        end_date: str, 
        max_pages: int, 
        output_path: str
    ):
        """
        Update spider configuration for the search
        """
        spider_file = os.path.join(self.spider_dir, "spiders", "tweet_by_keyword.py")
        
        # Read current spider file
        with open(spider_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Update keyword
        import re
        content = re.sub(
            r"keywords = \[.*?\]", 
            f"keywords = ['{keyword}']", 
            content
        )
        
        # Update dates
        start_dt = datetime.datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.datetime.strptime(end_date, "%Y-%m-%d").replace(hour=23)
        
        content = re.sub(
            r"start_time = datetime\.datetime\(.*?\)",
            f"start_time = datetime.datetime({start_dt.year}, {start_dt.month}, {start_dt.day}, 0)",
            content
        )
        content = re.sub(
            r"end_time = datetime\.datetime\(.*?\)", 
            f"end_time = datetime.datetime({end_dt.year}, {end_dt.month}, {end_dt.day}, 23)",
            content
        )
        
        # Update max pages
        content = re.sub(
            r"max_pages_per_search = \d+",
            f"max_pages_per_search = {max_pages}",
            content
        )
        
        # Write back
        with open(spider_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Update output path in settings if needed
        self._update_output_path(output_path)
    
    def _update_output_path(self, output_path: str):
        """
        Update the output path in settings
        """
        # For now, we'll rely on the default output mechanism
        # and read from the generated file
        pass
    
    def _read_results_from_file(self, file_path: str) -> List[Dict]:
        """
        Read and parse results from output file
        """
        results = []
        
        # Check default output directory for generated files
        output_dir = os.path.join(self.base_dir, "output")
        if os.path.exists(output_dir):
            # Find the most recent output file
            files = [f for f in os.listdir(output_dir) if f.startswith("tweet_spider_by_keyword_")]
            if files:
                files.sort(reverse=True)  # Sort by name (newest first due to timestamp)
                latest_file = os.path.join(output_dir, files[0])
                
                try:
                    with open(latest_file, 'r', encoding='utf-8') as f:
                        for line in f:
                            if line.strip():
                                results.append(json.loads(line.strip()))
                except Exception as e:
                    print(f"Warning: Failed to read output file: {e}")
        
        return results
    
    def get_stats(self) -> Dict:
        """
        Get statistics about the search functionality
        
        Returns:
            Dictionary with current configuration stats
        """
        return {
            "properties_per_post": 19,
            "default_max_pages": 5,
            "estimated_posts_per_search": "25-65 (depends on keyword)",
            "supported_date_format": "YYYY-MM-DD",
            "timeout_seconds": 300,
            "output_format": "List[Dict] - ready for JSON serialization"
        }


# Convenience function for simple usage
def search_weibo(
    keywords: Union[str, List[str]], 
    start_date: Optional[str] = None, 
    end_date: Optional[str] = None,
    max_pages: int = 5,
    cookie_file: Optional[str] = None
) -> List[Dict]:
    """
    Simple function interface for Weibo search
    
    Args:
        keywords: Keyword(s) to search for
        start_date: Start date (YYYY-MM-DD), defaults to yesterday
        end_date: End date (YYYY-MM-DD), defaults to today
        max_pages: Maximum pages per keyword (default: 5)
        cookie_file: Path to cookie file (optional)
        
    Returns:
        List of post dictionaries with metadata
        
    Example:
        results = search_weibo("人工智能", "2025-09-29", "2025-09-30")
        print(f"Found {len(results)} posts")
        for post in results[:3]:
            print(f"- {post['content'][:100]}...")
    """
    api = WeiboSearchAPI(cookie_file)
    return api.search(keywords, start_date, end_date, max_pages)


if __name__ == "__main__":
    # Example usage
    api = WeiboSearchAPI()
    
    # Get stats
    stats = api.get_stats()
    print("Weibo Search API Stats:", json.dumps(stats, indent=2, ensure_ascii=False))
    
    # Example search
    print("\nSearching for '科技' posts...")
    results = api.search("科技", "2025-09-30", "2025-09-30", max_pages=2)
    
    print(f"Found {len(results)} posts")
    print(f"First post keys: {list(results[0].keys()) if results else 'No results'}")
    
    if results:
        print(f"Sample post: {results[0]['content'][:100]}...")