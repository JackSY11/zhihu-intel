#!/usr/bin/env python
# encoding: utf-8
"""
Weibo Keyword Search Tool
A simplified tool to search and extract Weibo posts by keywords
"""
import os
import sys
import datetime
import subprocess


def run_keyword_search(keywords, start_date=None, end_date=None):
    """
    Run Weibo keyword search
    
    Args:
        keywords (list): List of keywords to search for
        start_date (str): Start date in format YYYY-MM-DD (default: yesterday) 
        end_date (str): End date in format YYYY-MM-DD (default: today)
    """
    if not start_date:
        start_date = (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.datetime.now().strftime("%Y-%m-%d")
    
    print(f"🔍 Starting Weibo keyword search...")
    print(f"📅 Date range: {start_date} to {end_date}")
    print(f"🏷️  Keywords: {', '.join(keywords)}")
    
    # Update the keywords in the spider file
    spider_file = os.path.join("weibospider", "spiders", "tweet_by_keyword.py")
    
    # Read the spider file
    with open(spider_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update keywords and dates
    start_dt = datetime.datetime.strptime(start_date, "%Y-%m-%d")
    end_dt = datetime.datetime.strptime(end_date, "%Y-%m-%d").replace(hour=23)
    
    # Replace keywords line
    import re
    content = re.sub(
        r"keywords = \[.*?\]", 
        f"keywords = {keywords}", 
        content
    )
    
    # Replace date lines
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
    
    # Write back
    with open(spider_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Run the spider with timeout
    print(f"🚀 Running spider...")
    os.chdir("weibospider")
    
    try:
        # Set a reasonable timeout (5 minutes for keyword search)
        result = subprocess.run([
            sys.executable, "run_spider.py", "tweet_by_keyword"
        ], capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print("✅ Search completed successfully!")
            print("📁 Check the 'output' folder for results")
            return True
        else:
            print("❌ Search failed!")
            print(f"Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Search timeout after 5 minutes - this is normal for large searches")
        print("📁 Partial results may be available in the 'output' folder")
        return True  # Consider timeout as success since data was likely collected
    
    except KeyboardInterrupt:
        print("\n⏹️  Search interrupted by user")
        print("📁 Partial results may be available in the 'output' folder")
        return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python search_keywords.py <keyword1> [keyword2] ... [--start YYYY-MM-DD] [--end YYYY-MM-DD]")
        print("Example: python search_keywords.py 人工智能 机器学习 --start 2025-09-28 --end 2025-09-30")
        sys.exit(1)
    
    keywords = []
    start_date = None
    end_date = None
    
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == "--start":
            start_date = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--end":
            end_date = sys.argv[i + 1]
            i += 2
        else:
            keywords.append(sys.argv[i])
            i += 1
    
    if not keywords:
        print("❌ Error: No keywords provided!")
        sys.exit(1)
    
    success = run_keyword_search(keywords, start_date, end_date)
    sys.exit(0 if success else 1)