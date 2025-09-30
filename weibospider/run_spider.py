#!/usr/bin/env python
# encoding: utf-8
"""
Weibo Keyword Search Spider Runner
Simplified runner for keyword search only
"""
import os
import sys
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
from spiders.tweet_by_keyword import TweetSpiderByKeyword

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python run_spider.py tweet_by_keyword")
        sys.exit(1)
    
    mode = sys.argv[1]
    os.environ['SCRAPY_SETTINGS_MODULE'] = 'settings'
    settings = get_project_settings()
    process = CrawlerProcess(settings)
    
    if mode == 'tweet_by_keyword':
        process.crawl(TweetSpiderByKeyword)
        # the script will block here until the crawling is finished
        process.start()
    else:
        print(f"Error: Unknown mode '{mode}'. Only 'tweet_by_keyword' is supported.")
        sys.exit(1)
