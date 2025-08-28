#!/usr/bin/env python3
"""
Labellerr SDK Demo Script
=========================

This script demonstrates the Labellerr SDK workflow step by step.
It's a simplified version of fruit_annotation.py for learning purposes.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def demo_step_1_initialization():
    """Step 1: Initialize the Labellerr client."""
    print("🔧 Step 1: Initializing Labellerr Client")
    print("-" * 50)
    
    try:
        from labellerr.client import LabellerrClient
        
        # Get credentials from environment
        api_key = os.getenv('LABELLERR_API_KEY')
        api_secret = os.getenv('LABELLERR_API_SECRET')
        
        if not api_key or not api_secret:
            print("❌ Missing API credentials. Please check your .env file.")
            return None
        
        # Initialize client
        client = LabellerrClient(api_key, api_secret)
        print("✅ Labellerr client initialized successfully")
        print(f"   API Key: {api_key[:8]}...{api_key[-4:]}")
        print(f"   API Secret: {api_secret[:8]}...{api_secret[-4:]}")
        
        return client
        
    except Exception as e:
        print(f"❌ Failed to initialize client: {e}")
        return None

def demo_step_2_project_configuration():
    """Step 2: Configure the annotation project."""
    print("\n📋 Step 2: Project Configuration")
    print("-" * 50)
    
    # Project settings
    client_id = os.getenv('LABELLERR_CLIENT_ID')
    email = os.getenv('LABELLERR_EMAIL')
    
    print(f"   Client ID: {client_id}")
    print(f"   Email: {email}")
    
    # Annotation guide for object detection
    annotation_guide = [
        {
            "question_number": 1,
            "question": "Draw bounding box around each fruit and classify its ripeness",
            "option_type": "bounding_box",
            "required": True,
            "options": [
                {"option_name": "Ripe"},
                {"option_name": "Unripe"}
            ]
        }
    ]
    
    print("   Annotation Guide:")
    for guide in annotation_guide:
        print(f"     Question {guide['question_number']}: {guide['question']}")
        print(f"     Type: {guide['option_type']}")
        print(f"     Options: {[opt['option_name'] for opt in guide['options']]}")
    
    return {
        'client_id': client_id,
        'email': email,
        'annotation_guide': annotation_guide
    }

def demo_step_3_dataset_preparation():
    """Step 3: Prepare the dataset."""
    print("\n📁 Step 3: Dataset Preparation")
    print("-" * 50)
    
    # Check if data directory exists
    data_dir = Path('data/images')
    if data_dir.exists():
        image_count = len(list(data_dir.glob('*')))
        print(f"✅ Data directory found: {data_dir}")
        print(f"   Images found: {image_count}")
        
        # Show some sample images
        sample_images = list(data_dir.glob('*'))[:5]
        print("   Sample images:")
        for img in sample_images:
            print(f"     - {img.name}")
        
        return str(data_dir)
    else:
        print("⚠️  Data directory not found")
        print("   Run the full script to download the dataset")
        return None

def demo_step_4_project_creation(client, config, data_path):
    """Step 4: Create the annotation project."""
    print("\n🚀 Step 4: Project Creation")
    print("-" * 50)
    
    if not client or not config or not data_path:
        print("❌ Cannot create project - missing required components")
        return None
    
    try:
        # Project payload
        project_payload = {
            "client_id": config['client_id'],
            "project_name": "Demo_Fruit_Ripeness",
            "data_type": "image",
            "created_by": config['email'],
            "annotation_guide": config['annotation_guide'],
            "folder_to_upload": data_path,
            "dataset_name": "Demo_Fruit_Dataset",
            "dataset_description": "Demo dataset for fruit ripeness classification"
        }
        
        print("   Project Payload:")
        for key, value in project_payload.items():
            if key == 'annotation_guide':
                print(f"     {key}: [Annotation Guide]")
            elif key == 'folder_to_upload':
                print(f"     {key}: {value}")
            else:
                print(f"     {key}: {value}")
        
        print("\n   Note: This is a demo - project creation is not executed")
        print("   To actually create the project, run: python fruit_annotation.py")
        
        return "demo_project_id"
        
    except Exception as e:
        print(f"❌ Project creation failed: {e}")
        return None

def demo_step_5_export_configuration():
    """Step 5: Configure data export."""
    print("\n📤 Step 5: Export Configuration")
    print("-" * 50)
    
    export_config = {
        "export_name": "Demo_Fruit_Export",
        "export_description": "Demo export of fruit ripeness classifications",
        "export_format": "json",
        "statuses": ["accepted"]
    }
    
    print("   Export Configuration:")
    for key, value in export_config.items():
        print(f"     {key}: {value}")
    
    print("\n   Note: This is a demo - export is not executed")
    print("   To actually export data, run: python fruit_annotation.py")
    
    return export_config

def demo_workflow():
    """Run the complete demo workflow."""
    print("🎯 Labellerr SDK Demo Workflow")
    print("=" * 60)
    print("This demo shows the step-by-step process without executing API calls.")
    print("=" * 60)
    
    # Step 1: Initialize client
    client = demo_step_1_initialization()
    
    # Step 2: Configure project
    config = demo_step_2_project_configuration()
    
    # Step 3: Prepare dataset
    data_path = demo_step_3_dataset_preparation()
    
    # Step 4: Create project
    project_id = demo_step_4_project_creation(client, config, data_path)
    
    # Step 5: Configure export
    export_config = demo_step_5_export_configuration()
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Demo Summary")
    print("=" * 60)
    print("✅ Client initialization: {'Success' if client else 'Failed'}")
    print("✅ Project configuration: {'Success' if config else 'Failed'}")
    print("✅ Dataset preparation: {'Success' if data_path else 'Failed'}")
    print("✅ Project creation: {'Success' if project_id else 'Failed'}")
    print("✅ Export configuration: {'Success' if export_config else 'Failed'}")
    
    print("\n🎉 Demo completed successfully!")
    print("\nNext steps:")
    print("1. Run: python test_setup.py (to verify your setup)")
    print("2. Run: python fruit_annotation.py (to execute the full workflow)")
    print("3. Visit the Labellerr dashboard to monitor your project")

def main():
    """Main function."""
    try:
        demo_workflow()
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo failed with error: {e}")

if __name__ == "__main__":
    main()
