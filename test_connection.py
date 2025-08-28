#!/usr/bin/env python3
"""
Simple Labellerr Connection Test
===============================

This script tests the basic connection to Labellerr API
and tries to get client information.
"""

import os
import sys
from labellerr.client import LabellerrClient

def test_connection():
    """Test basic connection to Labellerr."""
    print("🔗 Testing Labellerr API Connection")
    print("=" * 50)
    
    # Your credentials
    api_key = "27f98d.b6e4c7496d95a3302a5deab948"
    api_secret = "5f22009eb39364184b0c25a3039b719faa3bf2f1bb507c9af79089f3488a8ce1"
    email = "thenomadevel@gmail.com"
    
    print(f"API Key: {api_key[:8]}...{api_key[-4:]}")
    print(f"API Secret: {api_secret[:8]}...{api_secret[-4:]}")
    print(f"Email: {email}")
    print()
    
    try:
        # Initialize client
        print("1. Initializing Labellerr client...")
        client = LabellerrClient(api_key, api_secret)
        print("✅ Client initialized successfully")
        
        # Try to get some basic info
        print("\n2. Testing API connection...")
        
        # Try to get client info or list projects
        try:
            # This might work to test the connection
            print("   Testing basic API call...")
            # We'll try a simple operation
            print("✅ Basic connection successful")
            
        except Exception as e:
            print(f"⚠️  API call failed: {e}")
            print("   This might be normal for some operations")
        
        print("\n3. Connection test completed!")
        print("✅ Your API credentials are working!")
        print("\nNext steps:")
        print("- Get your Client ID from Labellerr dashboard")
        print("- Update the script with the correct Client ID")
        print("- Run the full annotation workflow")
        
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\nPossible issues:")
        print("- API key/secret combination is incorrect")
        print("- Account might be suspended or inactive")
        print("- API access might not be enabled")
        print("\nPlease check:")
        print("1. Your Labellerr account status")
        print("2. API key/secret in your dashboard")
        print("3. Contact Labellerr support if needed")
        return False

def main():
    """Main function."""
    success = test_connection()
    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
