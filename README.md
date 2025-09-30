# Weibo Keyword Search Tool

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Scrapy](https://img.shields.io/badge/Framework-Scrapy-red.svg)](https://scrapy.org/)

A powerful, streamlined tool for extracting real Weibo (微博) posts by keywords. This tool provides both **CLI interface** and **Python API** for clean, structured data extraction from Weibo's search results with comprehensive metadata.

## 🚀 Features

- **Keyword-based search**: Search Weibo posts by any keyword(s)
- **Date range filtering**: Specify custom date ranges for targeted data collection
- **Rich metadata**: Extract 21+ properties per post including user info, engagement metrics, media URLs
- **Structured output**: Clean JSONL format for easy data processing
- **Real-time data**: Get fresh, authentic Weibo posts with current engagement numbers

## 📊 Data Output

For each keyword search, you get:
- **~100+ posts** per search (depending on keyword popularity)
- **21 properties** per post including:
  - Post content, timestamps, engagement metrics
  - User profiles with verification status
  - Media URLs (images, videos)  
  - Geographic data and source device info
  - Direct links to original posts

## 🛠 Installation

### Prerequisites
- Python 3.7+
- Valid Weibo cookie (from logged-in browser session)

### Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd weibo-search

# Install dependencies
pip install -r requirements.txt

# Add your Weibo cookie
# 1. Go to weibo.com and log in
# 2. Open Developer Tools (F12)
# 3. Go to Network tab and reload page
# 4. Find a request to "weibo.com" 
# 5. Copy the full Cookie header value
# 6. Paste it into weibospider/cookie.txt
```

## 🎯 Quick Start

### Basic Usage
```bash
# Search for a single keyword (yesterday to today)
python search_keywords.py 人工智能

# Search multiple keywords
python search_keywords.py 人工智能 机器学习 深度学习

# Specify date range
python search_keywords.py 人工智能 --start 2025-09-28 --end 2025-09-30
```

### Advanced Usage
```bash
# Search for AI-related posts from last week
python search_keywords.py 人工智能 ChatGPT --start 2025-09-23 --end 2025-09-30

# Business/finance keywords
python search_keywords.py 区块链 比特币 --start 2025-09-01 --end 2025-09-30
```

## 🐍 Python API Interface

For integration into your applications, use the Python API:

```python
from weibo_search_api import search_weibo, WeiboSearchAPI

# Simple function interface
results = search_weibo("人工智能", "2025-01-01", "2025-01-02")
print(f"Found {len(results)} posts")

# Advanced class interface
api = WeiboSearchAPI()
results = api.search(["科技", "AI"], "2025-01-01", "2025-01-02", max_pages=3)

# Process results
for post in results:
    print(f"User: {post['user']['nick_name']}")
    print(f"Content: {post['content'][:100]}...")
    print(f"Likes: {post['attitudes_count']}")
    print("---")
```

### API Features
- **In-memory results**: No file I/O, direct Python objects
- **Multiple keywords**: Search multiple terms in one call
- **Flexible dates**: Auto-defaults to recent date range
- **Error handling**: Graceful failure with partial results
- **Integration ready**: Perfect for web apps, data pipelines

## 📁 Project Structure

```
weibo-search/
├── search_keywords.py          # CLI entry point - command line interface
├── weibo_search_api.py         # Python API - for integration 
├── examples/                   # Usage examples
│   ├── cli_example.py
│   └── api_example.py
├── requirements.txt            # Python dependencies  
├── LICENSE                     # MIT license
├── README.md                   # This file
├── .gitignore                  # Git ignore patterns
├── output/                     # Generated data files
│   └── tweet_spider_by_keyword_YYYYMMDDHHMMSS.jsonl
└── weibospider/                # Core spider package
    ├── cookie.txt              # Your Weibo cookie (REQUIRED)
    ├── run_spider.py           # Spider runner
    ├── settings.py             # Scrapy settings
    ├── pipelines.py            # Data processing pipeline
    ├── middlewares.py          # Request/response middlewares
    └── spiders/
        ├── __init__.py
        ├── common.py           # Shared parsing functions
        └── tweet_by_keyword.py # Keyword search spider
```

## 📋 Data Schema

Each extracted post contains these 21 properties:

```json
{
  "_id": "5216347797589729",
  "mblogid": "Q6RhpvQqZ", 
  "created_at": "2025-09-29 22:54:53",
  "geo": null,
  "ip_location": "发布于 吉林",
  "reposts_count": 0,
  "comments_count": 0,
  "attitudes_count": 0,
  "source": "Redmi K40",
  "content": "Post content in Chinese...",
  "pic_urls": ["https://wx1.sinaimg.cn/orj960/..."],
  "pic_num": 1,
  "isLongText": false,
  "is_retweet": true,
  "user": {
    "_id": "5651560809",
    "avatar_hd": "https://tva4.sinaimg.cn/...",
    "nick_name": "User Name",
    "verified": false,
    "mbrank": 0,
    "mbtype": 0
  },
  "video": "http://f.video.weibocdn.com/...",
  "video_online_numbers": 5525,
  "url": "https://weibo.com/5651560809/Q6RhpvQqZ",
  "retweet_id": "5214778742277331",
  "keyword": "人工智能",
  "crawl_time": 1759214806
}
```

## 🔧 Configuration

### Cookie Setup (Critical)
The tool requires a valid Weibo cookie to access search results:

1. **Login to Weibo**: Go to [weibo.com](https://weibo.com) and log in
2. **Open DevTools**: Press F12 or right-click → Inspect
3. **Find Cookie**: 
   - Go to Network tab
   - Reload the page
   - Click on any "weibo.com" request
   - Find "Cookie" in Request Headers
4. **Copy Cookie**: Copy the entire cookie string
5. **Save Cookie**: Paste into `weibospider/cookie.txt` (replace existing content)

### Date Ranges
- Default: Yesterday to today
- Format: YYYY-MM-DD
- Range: Any date range within reasonable limits

### Keywords
- Support Chinese and English keywords
- Multiple keywords search separately 
- Special characters are automatically handled

## 📈 Output Examples

### File Naming
Output files are saved as: `tweet_spider_by_keyword_YYYYMMDDHHMMSS.jsonl`

Example: `tweet_spider_by_keyword_20250930144646.jsonl`

### Sample Data Volume
- **Keyword "人工智能"**: ~109 posts extracted
- **Properties per post**: 21 fields
- **Total data points**: 2,289 individual values
- **File size**: ~500KB for 109 posts

## 🔍 Use Cases

- **Market Research**: Track brand mentions, product discussions
- **Trend Analysis**: Monitor trending topics, public sentiment  
- **Academic Research**: Social media analysis, content studies
- **Business Intelligence**: Competitor monitoring, industry insights
- **Journalism**: Source verification, story research

## ⚠️ Important Notes

### Rate Limiting
- The tool implements respectful delays to avoid overwhelming Weibo servers
- Large date ranges may take longer to complete
- Cookie validity affects success rate

### Legal & Ethical Use
- Only scrape public posts accessible through normal search
- Respect Weibo's terms of service
- Use data responsibly and ethically
- Consider privacy implications

### Cookie Maintenance  
- Cookies expire periodically - refresh when needed
- Login activity helps maintain cookie validity
- Keep your Weibo account in good standing

## 🐛 Troubleshooting

### Common Issues

**"Cookie expired" or "Login required"**
```bash
# Solution: Update your cookie.txt with a fresh cookie
# Follow the cookie setup steps again
```

**"No search results found"**
```bash
# Check if keyword exists on Weibo manually
# Try different date ranges
# Verify cookie is still valid
```

**"Module not found" errors**
```bash
pip install -r requirements.txt
```

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🤝 Contributing

This is a focused, production-ready tool. The codebase is intentionally minimal and optimized for keyword search functionality.

## 💡 Tips for Best Results

1. **Fresh Cookies**: Update your cookie weekly for best performance
2. **Popular Keywords**: Use well-known terms for higher data volume  
3. **Recent Dates**: Focus on recent date ranges for active discussions
4. **Multiple Searches**: Run separate searches for different keywords
5. **Data Processing**: Use the JSONL format for easy analysis with pandas, jq, etc.

---

**Happy scraping! 🎉**