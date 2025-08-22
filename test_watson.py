#!/usr/bin/env python3
"""
Test script for Watsonx.ai Chatbot setup verification.
Run this to test your configuration before launching the main application.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_dependencies():
    """Test if all required packages are installed."""
    print("🔍 Testing dependencies...")
    
    required_packages = [
        'streamlit',
        'langchain',
        'langchain_community',
        'pypdf',
        'chromadb',
        'sentence_transformers',
        'torch',
        'transformers',
        'requests',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies are installed!")
        return True

def test_credentials():
    """Test if Watsonx.ai credentials are set."""
    print("\n🔑 Testing credentials...")
    
    required_vars = [
        'IBM_CLOUD_API_KEY',
        'ML_SERVICE_URL', 
        'WATSONX_PROJECT_ID'
    ]
    
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value and value != f"your_{var.lower()}_here":
            print(f"✅ {var}")
        else:
            print(f"❌ {var} - NOT SET")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\n⚠️  Missing environment variables: {', '.join(missing_vars)}")
        print("Set them in your shell or create a .env file")
        return False
    else:
        print("\n✅ All credentials are set!")
        return True

def test_watsonx_connection():
    """Test Watsonx.ai API connection."""
    print("\n🌐 Testing Watsonx.ai API...")
    
    try:
        # Import the custom WatsonxLLM class from app.py
        sys.path.append('.')
        from app import WatsonxLLM
        
        credentials = {
            "apikey": os.getenv("IBM_CLOUD_API_KEY"),
            "url": os.getenv("ML_SERVICE_URL"),
            "project_id": os.getenv("WATSONX_PROJECT_ID")
        }
        
        llm = WatsonxLLM(
            credentials=credentials,
            model_id="ibm/granite-3-8b-instruct",
            max_new_tokens=10,
            min_new_tokens=1,
            temperature=0.7,
            repetition_penalty=1.1
        )
        
        # Try a simple test
        response = llm.invoke("Hello")
        if response.startswith("Error:"):
            print(f"❌ Watsonx.ai connection failed: {response}")
            return False
        else:
            print("✅ Watsonx.ai connection successful!")
            print(f"   Test response: {response[:100]}...")
            return True
        
    except Exception as e:
        print(f"❌ Watsonx.ai connection failed: {str(e)}")
        return False

def main():
    """Run all tests."""
    print("🚀 Watsonx.ai Chatbot Setup Test")
    print("=" * 50)
    
    deps_ok = test_dependencies()
    creds_ok = test_credentials()
    
    if deps_ok and creds_ok:
        print("\n🎉 Setup looks good! Testing Watsonx.ai connection...")
        connection_ok = test_watsonx_connection()
        
        if connection_ok:
            print("\n🎊 All tests passed! You're ready to run the chatbot.")
            print("Run: streamlit run app.py")
        else:
            print("\n⚠️  Watsonx.ai connection failed. Check your credentials and network.")
    else:
        print("\n❌ Setup incomplete. Please fix the issues above.")
    
    print("\n" + "=" * 50)

if __name__ == "__main__":
    main()