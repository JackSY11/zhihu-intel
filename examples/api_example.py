#!/usr/bin/env python
# encoding: utf-8
"""
Python API Usage Examples for Weibo Keyword Search Tool

This script demonstrates how to use the Python API interface
for integrating Weibo search into your applications.
"""
import os
import sys
import json
from datetime import datetime, timedelta

# Add parent directory to path to import the API
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from weibo_search_api import search_weibo, WeiboSearchAPI
except ImportError:
    print("❌ Error: Cannot import weibo_search_api module")
    print("Make sure weibo_search_api.py is in the project root directory")
    sys.exit(1)

def example_simple_function():
    """Example using the simple function interface"""
    print("📝 Example 1: Simple Function Interface")
    print("-" * 40)
    
    try:
        # Simple single keyword search
        results = search_weibo("科技", max_pages=2)
        
        print(f"✅ Found {len(results)} posts for keyword '科技'")
        if results:
            post = results[0]
            print(f"📄 First post preview:")
            print(f"   User: {post.get('user', {}).get('nick_name', 'N/A')}")
            print(f"   Content: {post.get('content', 'N/A')[:100]}...")
            print(f"   Likes: {post.get('attitudes_count', 0)}")
            print(f"   Comments: {post.get('comments_count', 0)}")
            print(f"   Reposts: {post.get('reposts_count', 0)}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print()

def example_class_interface():
    """Example using the class interface"""
    print("📝 Example 2: Class Interface")
    print("-" * 40)
    
    try:
        # Initialize API
        api = WeiboSearchAPI()
        
        # Get API stats
        stats = api.get_stats()
        print("📊 API Statistics:")
        for key, value in stats.items():
            print(f"   {key}: {value}")
        print()
        
        # Search multiple keywords
        keywords = ["人工智能", "机器学习"]
        results = api.search(keywords, max_pages=2)
        
        print(f"✅ Found {len(results)} posts for keywords: {', '.join(keywords)}")
        
        # Analyze results by keyword
        keyword_counts = {}
        for post in results:
            keyword = post.get('keyword', 'Unknown')
            keyword_counts[keyword] = keyword_counts.get(keyword, 0) + 1
        
        print("📈 Posts per keyword:")
        for keyword, count in keyword_counts.items():
            print(f"   {keyword}: {count} posts")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print()

def example_date_range_search():
    """Example with specific date range"""
    print("📝 Example 3: Date Range Search")
    print("-" * 40)
    
    try:
        # Calculate date range (last 3 days)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=3)
        
        start_str = start_date.strftime("%Y-%m-%d")
        end_str = end_date.strftime("%Y-%m-%d")
        
        print(f"🗓️  Searching from {start_str} to {end_str}")
        
        results = search_weibo("区块链", start_str, end_str, max_pages=2)
        
        print(f"✅ Found {len(results)} posts about blockchain")
        
        if results:
            # Analyze post times
            post_times = []
            for post in results:
                created_at = post.get('created_at')
                if created_at:
                    post_times.append(created_at)
            
            print(f"⏰ Post time range:")
            if post_times:
                print(f"   Earliest: {min(post_times)}")
                print(f"   Latest: {max(post_times)}")
                
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print()

def example_data_analysis():
    """Example showing data analysis capabilities"""
    print("📝 Example 4: Data Analysis")
    print("-" * 40)
    
    try:
        results = search_weibo(["数字货币", "虚拟货币"], max_pages=1)
        
        if not results:
            print("😔 No results found for analysis")
            return
            
        print(f"📊 Analyzing {len(results)} posts...")
        
        # User verification analysis
        verified_users = sum(1 for post in results if post.get('user', {}).get('verified', False))
        print(f"✅ Verified users: {verified_users}/{len(results)} ({verified_users/len(results)*100:.1f}%)")
        
        # Content length analysis
        content_lengths = [len(post.get('content', '')) for post in results]
        avg_length = sum(content_lengths) / len(content_lengths) if content_lengths else 0
        print(f"📝 Average content length: {avg_length:.1f} characters")
        
        # Engagement analysis
        total_likes = sum(post.get('attitudes_count', 0) for post in results)
        total_comments = sum(post.get('comments_count', 0) for post in results)
        total_reposts = sum(post.get('reposts_count', 0) for post in results)
        
        print(f"❤️  Total engagement:")
        print(f"   Likes: {total_likes:,}")
        print(f"   Comments: {total_comments:,}")
        print(f"   Reposts: {total_reposts:,}")
        
        # Top engaged post
        top_post = max(results, key=lambda x: x.get('attitudes_count', 0))
        print(f"🏆 Most liked post: {top_post.get('attitudes_count', 0)} likes")
        print(f"   Content: {top_post.get('content', 'N/A')[:80]}...")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print()

def example_export_data():
    """Example showing how to export data"""
    print("📝 Example 5: Data Export")
    print("-" * 40)
    
    try:
        results = search_weibo("创业", max_pages=1)
        
        if not results:
            print("😔 No results found for export")
            return
        
        # Export to JSON
        export_file = "examples/sample_export.json"
        with open(export_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        print(f"💾 Exported {len(results)} posts to {export_file}")
        
        # Show first few properties of first post
        if results:
            post = results[0]
            print("📋 Sample post structure:")
            for key, value in list(post.items())[:8]:  # Show first 8 fields
                if isinstance(value, str) and len(value) > 50:
                    value = value[:50] + "..."
                print(f"   {key}: {value}")
            print(f"   ... and {len(post) - 8} more properties")
                
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print()

def main():
    """Run all examples"""
    print("🚀 Weibo Search API - Python Examples")
    print("=" * 50)
    print("This script demonstrates various ways to use the Python API")
    print("for integrating Weibo search into your applications.")
    print()
    
    examples = [
        ("Simple Function Interface", example_simple_function),
        ("Class Interface with Stats", example_class_interface),
        ("Date Range Search", example_date_range_search),
        ("Data Analysis", example_data_analysis),
        ("Data Export", example_export_data)
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        print(f"{i}. {name}")
        response = input("Run this example? (y/n/q to quit): ").lower().strip()
        
        if response == 'q':
            print("👋 Goodbye!")
            break
        elif response == 'y':
            try:
                func()
            except KeyboardInterrupt:
                print("⏹️  Interrupted by user")
                break
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
        else:
            print("⏭️  Skipped")
        print()
    
    print("💡 Tips for using the API in your applications:")
    print("   1. Handle exceptions gracefully")
    print("   2. Implement rate limiting for large-scale usage") 
    print("   3. Cache results when appropriate")
    print("   4. Validate cookie freshness regularly")
    print("   5. Process data incrementally for large datasets")

if __name__ == "__main__":
    main()