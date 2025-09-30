#!/usr/bin/env python
# encoding: utf-8
"""
Weibo Search Tool - Setup and Verification Script

This script helps set up the Weibo search tool and verifies that everything is working correctly.
"""
import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.7+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Error: Python 3.7+ is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    else:
        print(f"✅ Python version: {version.major}.{version.minor}.{version.micro} (OK)")
        return True

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'scrapy', 'twisted', 'cryptography', 
        'pyOpenSSL', 'python_dateutil', 'requests', 'lxml'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_').replace('python_', ''))
            print(f"✅ {package}: installed")
        except ImportError:
            print(f"❌ {package}: missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n📦 To install missing packages, run:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def check_project_structure():
    """Verify project structure is correct"""
    print("🏗️  Checking project structure...")
    
    required_files = [
        'search_keywords.py',
        'weibo_search_api.py',
        'requirements.txt',
        'README.md',
        'LICENSE',
        '.gitignore',
        'weibospider/settings.py',
        'weibospider/run_spider.py',
        'weibospider/spiders/tweet_by_keyword.py',
        'examples/cli_example.py',
        'examples/api_example.py'
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}: missing")
            missing_files.append(file_path)
    
    return len(missing_files) == 0

def check_cookie_setup():
    """Check if cookie is properly set up"""
    print("🍪 Checking cookie setup...")
    
    cookie_file = "weibospider/cookie.txt"
    example_file = "weibospider/cookie.example.txt"
    
    if os.path.exists(example_file):
        print(f"✅ {example_file}: template available")
    
    if os.path.exists(cookie_file):
        with open(cookie_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        
        if content and not content.startswith('#') and len(content) > 50:
            print(f"✅ {cookie_file}: configured (length: {len(content)} chars)")
            return True
        else:
            print(f"⚠️  {cookie_file}: exists but appears to be empty or template")
    else:
        print(f"❌ {cookie_file}: not found")
    
    print("\n📋 Cookie setup instructions:")
    print("   1. Copy weibospider/cookie.example.txt to weibospider/cookie.txt")
    print("   2. Login to weibo.com in your browser")
    print("   3. Open Developer Tools (F12) → Network tab")
    print("   4. Find any weibo.com request and copy the Cookie header")
    print("   5. Replace the template content with your actual cookie")
    
    return False

def create_output_directory():
    """Create output directory if it doesn't exist"""
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"✅ Created {output_dir}/ directory")
    else:
        print(f"✅ {output_dir}/ directory exists")

def run_basic_test():
    """Run a basic test to verify everything works"""
    print("🧪 Running basic functionality test...")
    
    # Test API import
    try:
        sys.path.insert(0, '.')
        from weibo_search_api import WeiboSearchAPI
        api = WeiboSearchAPI()
        stats = api.get_stats()
        print("✅ API import and initialization: OK")
        print(f"   Properties per post: {stats['properties_per_post']}")
        print(f"   Default max pages: {stats['default_max_pages']}")
        return True
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Weibo Search Tool - Setup & Verification")
    print("=" * 50)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project Structure", check_project_structure),
        ("Cookie Setup", check_cookie_setup),
        ("Basic Test", run_basic_test)
    ]
    
    passed = 0
    total = len(checks)
    
    create_output_directory()
    print()
    
    for name, check_func in checks:
        print(f"🔍 {name}:")
        if check_func():
            passed += 1
        print()
    
    print("📊 Setup Results:")
    print(f"   Passed: {passed}/{total} checks")
    
    if passed == total:
        print("\n🎉 Setup Complete! Everything looks good.")
        print("\n🚀 Quick Start:")
        print("   CLI: python search_keywords.py 科技")
        print("   API: python examples/api_example.py")
        print("   Examples: python examples/cli_example.py")
        
    elif passed >= total - 1:  # Missing only cookie
        print("\n⚠️  Almost ready! You just need to set up your cookie.")
        print("   Follow the cookie setup instructions above.")
        
    else:
        print("\n❌ Setup incomplete. Please fix the issues above.")
        
    print(f"\n📚 Documentation: README.md")
    print(f"🐛 Issues: Check the troubleshooting section in README.md")

if __name__ == "__main__":
    main()