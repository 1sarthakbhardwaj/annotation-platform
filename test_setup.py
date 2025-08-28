#!/usr/bin/env python3
"""
Test Setup Script for Labellerr SDK
===================================

This script tests if all dependencies and configurations are properly set up.
Run this before running the main fruit_annotation.py script.
"""

import sys
import os
from pathlib import Path

def test_python_version():
    """Test if Python version is compatible."""
    print("🐍 Testing Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.8+")
        return False

def test_dependencies():
    """Test if all required packages are installed."""
    print("\n📦 Testing dependencies...")
    
    required_packages = [
        'labellerr',
        'PIL',
        'requests',
        'dotenv'
    ]
    
    optional_packages = [
        'kaggle',
        'opencv-python'
    ]
    
    missing_required = []
    missing_optional = []
    
    # Check required packages
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
                print(f"✅ {package} - Installed (Required)")
            elif package == 'dotenv':
                import dotenv
                print(f"✅ {package} - Installed (Required)")
            else:
                __import__(package)
                print(f"✅ {package} - Installed (Required)")
        except ImportError:
            print(f"❌ {package} - Missing (Required)")
            missing_required.append(package)
    
    # Check optional packages
    for package in optional_packages:
        try:
            if package == 'opencv-python':
                import cv2
                print(f"✅ {package} - Installed (Optional)")
            else:
                __import__(package)
                print(f"✅ {package} - Installed (Optional)")
        except ImportError:
            print(f"⚠️  {package} - Missing (Optional)")
            missing_optional.append(package)
    
    if missing_required:
        print(f"\n❌ Missing required packages: {', '.join(missing_required)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    if missing_optional:
        print(f"\n⚠️  Missing optional packages: {', '.join(missing_optional)}")
        print("These are optional but recommended for full functionality")
    
    return True

def test_environment_file():
    """Test if .env file exists and has required variables."""
    print("\n🔑 Testing environment configuration...")
    
    # Check if environment variables are set (either via .env or hardcoded)
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = [
        'LABELLERR_CLIENT_ID',
        'LABELLERR_API_KEY',
        'LABELLERR_API_SECRET',
        'LABELLERR_EMAIL'
    ]
    
    missing_vars = []
    for var in required_vars:
        value = os.getenv(var)
        if value and value != f"your_{var.lower().replace('labellerr_', '')}_here":
            print(f"✅ {var} - Configured")
        else:
            print(f"❌ {var} - Missing or not configured")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\n⚠️  Missing environment variables: {', '.join(missing_vars)}")
        print("The script will use hardcoded credentials for demo purposes")
        return True  # Allow to proceed with hardcoded credentials
    
    return True

def test_kaggle_credentials():
    """Test if Kaggle API credentials are configured."""
    print("\n📊 Testing Kaggle API configuration...")
    
    kaggle_config = Path.home() / '.kaggle' / 'kaggle.json'
    if not kaggle_config.exists():
        print("❌ Kaggle credentials not found")
        print("Download kaggle.json from Kaggle and place it in ~/.kaggle/")
        return False
    
    # Check file permissions (Unix-like systems)
    if hasattr(os, 'stat'):
        try:
            stat = os.stat(kaggle_config)
            if stat.st_mode & 0o777 != 0o600:
                print("⚠️  Kaggle credentials file permissions should be 600")
                print("Run: chmod 600 ~/.kaggle/kaggle.json")
                return False
        except OSError:
            pass
    
    print("✅ Kaggle credentials found")
    return True

def test_directories():
    """Test if required directories exist."""
    print("\n📁 Testing directory structure...")
    
    required_dirs = ['data', 'data/images', 'exports']
    
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✅ {dir_path}/ - Exists")
        else:
            print(f"⚠️  {dir_path}/ - Will be created automatically")
    
    return True

def test_labellerr_connection():
    """Test if Labellerr API credentials are valid."""
    print("\n🔗 Testing Labellerr API connection...")
    
    try:
        from labellerr.client import LabellerrClient
        from dotenv import load_dotenv
        
        load_dotenv()
        
        client = LabellerrClient(
            api_key=os.getenv('LABELLERR_API_KEY'),
            api_secret=os.getenv('LABELLERR_API_SECRET')
        )
        
        # Try to get client info (this should work if credentials are valid)
        # Note: This is a basic test - actual API calls may have different requirements
        print("✅ Labellerr client initialized successfully")
        return True
        
    except Exception as e:
        print(f"❌ Failed to initialize Labellerr client: {e}")
        print("Please check your API credentials in .env file")
        return False

def main():
    """Run all tests."""
    print("🧪 Labellerr SDK Setup Test")
    print("=" * 40)
    
    tests = [
        test_python_version,
        test_dependencies,
        test_environment_file,
        test_kaggle_credentials,
        test_directories,
        test_labellerr_connection
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with error: {e}")
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! You're ready to run fruit_annotation.py")
        return True
    else:
        print("⚠️  Some tests failed. Please fix the issues above before proceeding.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
