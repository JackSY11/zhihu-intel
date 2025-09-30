#!/usr/bin/env python
# encoding: utf-8
"""
CLI Usage Examples for Weibo Keyword Search Tool

This script demonstrates various ways to use the command-line interface
for searching Weibo posts by keywords.
"""
import os
import sys
import subprocess
from datetime import datetime, timedelta

def run_command(cmd):
    """Run a command and print the output"""
    print(f"🔍 Running: {' '.join(cmd)}")
    print("-" * 50)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ Success!")
        print(result.stdout)
    else:
        print("❌ Error!")
        print(result.stderr)
    print("=" * 50)
    print()

def main():
    """Run various CLI examples"""
    print("🚀 Weibo Search Tool - CLI Examples")
    print("=" * 50)
    
    # Calculate dates
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    last_week = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    
    examples = [
        {
            "name": "Basic single keyword search",
            "cmd": ["python", "search_keywords.py", "人工智能"],
            "description": "Search for '人工智能' (AI) posts from yesterday to today"
        },
        {
            "name": "Multiple keywords search", 
            "cmd": ["python", "search_keywords.py", "科技", "创新", "未来"],
            "description": "Search for multiple tech-related keywords"
        },
        {
            "name": "Date range search",
            "cmd": ["python", "search_keywords.py", "比特币", "--start", last_week, "--end", today],
            "description": f"Search for Bitcoin posts from {last_week} to {today}"
        },
        {
            "name": "Specific date range",
            "cmd": ["python", "search_keywords.py", "机器学习", "深度学习", "--start", "2025-09-01", "--end", "2025-09-30"],
            "description": "Search for ML/DL posts in September 2025"
        },
        {
            "name": "Single day search",
            "cmd": ["python", "search_keywords.py", "区块链", "--start", yesterday, "--end", yesterday], 
            "description": f"Search for blockchain posts only on {yesterday}"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example['name']}")
        print(f"   Description: {example['description']}")
        print(f"   Command: {' '.join(example['cmd'])}")
        print()
        
        # Ask if user wants to run this example
        response = input(f"Run this example? (y/n/q to quit): ").lower().strip()
        if response == 'q':
            print("👋 Goodbye!")
            break
        elif response == 'y':
            run_command(example['cmd'])
        else:
            print("⏭️  Skipped")
            print()
    
    print("📝 Note: Make sure you have:")
    print("   1. Valid cookie.txt in weibospider/ directory")
    print("   2. All dependencies installed (pip install -r requirements.txt)")
    print("   3. Stable internet connection")
    print()
    print("📁 Check the 'output' folder for generated JSONL files")
    print("💡 Each file contains structured data with ~21 properties per post")

if __name__ == "__main__":
    main()