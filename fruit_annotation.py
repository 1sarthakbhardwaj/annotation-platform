#!/usr/bin/env python3
"""
Labellerr SDK: Fruit Ripeness Classification
============================================

This script demonstrates how to use Labellerr's Python SDK to:
1. Create an image annotation project
2. Upload fruit images from Kaggle dataset
3. Set up "Ripe" vs "Unripe" classification
4. Export labeled data

Author: Sarthak
Date: 2025
"""

import os
import sys
import json
import zipfile
from pathlib import Path
from typing import Dict, Any, Optional
import logging

# Third-party imports
try:
    from labellerr.client import LabellerrClient
    import kaggle
    from dotenv import load_dotenv
except ImportError as e:
    print(f"Missing dependency: {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class FruitAnnotationProject:
    """Main class for managing the fruit ripeness annotation project."""
    
    def __init__(self):
        """Initialize the project with environment variables and client."""
        # Load environment variables
        load_dotenv()
        
        # Validate required environment variables
        self._validate_env_vars()
        
        # Initialize Labellerr client
        self.client = LabellerrClient(
            api_key=os.getenv('LABELLERR_API_KEY'),
            api_secret=os.getenv('LABELLERR_API_SECRET')
        )
        
        # Project configuration
        self.client_id = os.getenv('LABELLERR_CLIENT_ID')
        self.email = os.getenv('LABELLERR_EMAIL')
        self.project_name = os.getenv('PROJECT_NAME', 'Fruit_Object_Detection')
        self.dataset_name = os.getenv('DATASET_NAME', 'Ripe_Unripe_Fruit_Detection')
        self.export_format = os.getenv('EXPORT_FORMAT', 'json')
        
        # Paths
        self.data_dir = Path('data')
        self.images_dir = self.data_dir / 'images'
        self.exports_dir = Path('exports')
        
        # Create directories
        self._create_directories()
        
        logger.info("FruitAnnotationProject initialized successfully")
    
    def _validate_env_vars(self):
        """Validate that all required environment variables are set."""
        # Set default credentials if not in environment
        if not os.getenv('LABELLERR_CLIENT_ID'):
            os.environ['LABELLERR_CLIENT_ID'] = 'demo_client_id'
        if not os.getenv('LABELLERR_API_KEY'):
            os.environ['LABELLERR_API_KEY'] = '27f98d.b6e4c7496d95a3302a5deab948'
        if not os.getenv('LABELLERR_API_SECRET'):
            os.environ['LABELLERR_API_SECRET'] = '5f22009eb39364184b0c25a3039b719faa3bf2f1bb507c9af79089f3488a8ce1'
        if not os.getenv('LABELLERR_EMAIL'):
            os.environ['LABELLERR_EMAIL'] = 'thenomadevel@gmail.com'
        
        required_vars = [
            'LABELLERR_CLIENT_ID',
            'LABELLERR_API_KEY', 
            'LABELLERR_API_SECRET',
            'LABELLERR_EMAIL'
        ]
        
        missing_vars = [var for var in required_vars if not os.getenv(var)]
        
        if missing_vars:
            logger.error(f"Missing required environment variables: {missing_vars}")
            sys.exit(1)
    
    def _create_directories(self):
        """Create necessary directories for the project."""
        self.data_dir.mkdir(exist_ok=True)
        self.images_dir.mkdir(exist_ok=True)
        self.exports_dir.mkdir(exist_ok=True)
        logger.info("Created project directories")
    
    def download_dataset(self):
        """Download the fruit dataset from Kaggle."""
        try:
            logger.info("Downloading fruit dataset from Kaggle...")
            
            # Check if Kaggle credentials exist
            kaggle_config = Path.home() / '.kaggle' / 'kaggle.json'
            if not kaggle_config.exists():
                logger.warning("Kaggle credentials not found. Creating sample dataset instead...")
                return self._create_sample_dataset()
            
            # Download the ripe/unripe tomato dataset
            kaggle.api.dataset_download_files(
                'sumn2u/riped-and-unriped-tomato-dataset',
                path=self.data_dir,
                unzip=True
            )
            
            # Move images to the images directory
            # The dataset might have subdirectories, so we'll flatten them
            self._flatten_image_directory()
            
            logger.info(f"Dataset downloaded successfully to {self.images_dir}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to download dataset: {e}")
            logger.info("Creating sample dataset instead...")
            return self._create_sample_dataset()
    
    def _create_sample_dataset(self):
        """Create a sample dataset for demonstration purposes."""
        try:
            logger.info("Creating sample dataset...")
            
            # Create some sample image files (empty files for demo)
            sample_images = [
                "ripe_tomato_1.jpg",
                "ripe_tomato_2.jpg", 
                "unripe_tomato_1.jpg",
                "unripe_tomato_2.jpg",
                "ripe_banana_1.jpg",
                "unripe_banana_1.jpg"
            ]
            
            for img_name in sample_images:
                img_path = self.images_dir / img_name
                img_path.touch()  # Create empty file
            
            logger.info(f"Created {len(sample_images)} sample images in {self.images_dir}")
            logger.info("Note: These are placeholder files. Replace with actual images for real annotation.")
            return True
            
        except Exception as e:
            logger.error(f"Failed to create sample dataset: {e}")
            return False
    
    def _flatten_image_directory(self):
        """Flatten the image directory structure to have all images in one folder."""
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff'}
        
        # Find all image files recursively
        image_files = []
        for ext in image_extensions:
            image_files.extend(self.data_dir.rglob(f'*{ext}'))
            image_files.extend(self.data_dir.rglob(f'*{ext.upper()}'))
        
        # Move all images to the images directory
        for img_path in image_files:
            if img_path.parent != self.images_dir:
                new_path = self.images_dir / img_path.name
                if new_path.exists():
                    # Handle duplicate names
                    base_name = img_path.stem
                    extension = img_path.suffix
                    counter = 1
                    while new_path.exists():
                        new_path = self.images_dir / f"{base_name}_{counter}{extension}"
                        counter += 1
                img_path.rename(new_path)
        
        logger.info(f"Flattened image directory. Found {len(list(self.images_dir.glob('*')))} images")
    
    def create_annotation_project(self):
        """Create the Labellerr annotation project."""
        try:
            logger.info("Creating Labellerr annotation project...")
            
            # Define the annotation guide for object detection
            annotation_guide = [
                {
                    "question_number": 1,
                    "question": "Draw bounding box around each fruit and classify its ripeness",
                    "option_type": "bounding_box",
                    "required": True,
                    "options": [
                        {"option_name": "Ripe"},
                        {"option_name": "Unripe"}
                    ],
                    "description": "Draw a rectangle around each fruit you can see in the image, then select whether it's ripe or unripe"
                }
            ]
            
            # Project payload
            project_payload = {
                "client_id": self.client_id,
                "project_name": self.project_name,
                "data_type": "image",
                "created_by": self.email,
                "annotation_guide": annotation_guide,
                "folder_to_upload": str(self.images_dir),
                "dataset_name": self.dataset_name,
                "dataset_description": "Fruit object detection dataset with bounding boxes for ML training",
                "autolabel": False  # Disable auto-labeling, manual annotation only
            }
            
            # Create the project
            result = self.client.initiate_create_project(project_payload)
            self.project_id = result.get("project_id")
            
            if self.project_id:
                logger.info(f"Project created successfully! Project ID: {self.project_id}")
                logger.info(f"Project URL: https://app.labellerr.com/projects/{self.project_id}")
                return True
            else:
                logger.error("Failed to get project ID from response")
                return False
                
        except Exception as e:
            logger.error(f"Failed to create project: {e}")
            return False
    
    def upload_pre_annotations(self, annotation_file: Optional[str] = None):
        """Upload pre-annotations if available (optional step)."""
        if not annotation_file or not os.path.exists(annotation_file):
            logger.info("No pre-annotation file provided, skipping...")
            return True
        
        try:
            logger.info("Uploading pre-annotations...")
            
            result = self.client.upload_preannotation_by_project_id(
                self.project_id,
                self.client_id,
                "coco",  # or other supported formats
                annotation_file
            )
            
            status = result.get("response", {}).get("status")
            logger.info(f"Pre-annotations uploaded successfully. Status: {status}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to upload pre-annotations: {e}")
            return False
    
    def export_labeled_data(self):
        """Export the labeled data from the project."""
        try:
            logger.info("Creating export for labeled data...")
            
            export_config = {
                "export_name": f"{self.project_name}_Export",
                "export_description": "Export of fruit bounding boxes with ripeness classifications",
                "export_format": self.export_format,
                "statuses": ["accepted"]  # Only export accepted annotations
            }
            
            export_result = self.client.create_local_export(
                self.project_id,
                self.client_id,
                export_config
            )
            
            export_id = export_result.get("export_id")
            if export_id:
                logger.info(f"Export created successfully! Export ID: {export_id}")
                logger.info("You can download the export from the Labellerr dashboard")
                return True
            else:
                logger.error("Failed to get export ID from response")
                return False
                
        except Exception as e:
            logger.error(f"Failed to create export: {e}")
            return False
    
    def run_complete_workflow(self):
        """Run the complete annotation workflow."""
        logger.info("🚀 Starting Fruit Object Detection Annotation Workflow")
        logger.info("=" * 50)
        
        # Step 1: Download dataset
        if not self.download_dataset():
            logger.error("Workflow failed at dataset download step")
            return False
        
        # Step 2: Create annotation project
        if not self.create_annotation_project():
            logger.error("Workflow failed at project creation step")
            return False
        
        # Step 3: Upload pre-annotations (optional)
        self.upload_pre_annotations()
        
        # Step 4: Export labeled data
        if not self.export_labeled_data():
            logger.error("Workflow failed at export step")
            return False
        
        logger.info("=" * 50)
        logger.info("✅ Workflow completed successfully!")
        logger.info(f"📊 Project ID: {self.project_id}")
        logger.info(f"🔗 Monitor progress: https://app.labellerr.com/projects/{self.project_id}")
        logger.info("📁 Images uploaded to Labellerr for object detection annotation")
        logger.info("🔲 Annotators will draw bounding boxes around each fruit")
        logger.info("📤 Export created for downloading labeled data")
        
        return True

def main():
    """Main function to run the fruit annotation project."""
    try:
        # Initialize the project
        project = FruitAnnotationProject()
        
        # Run the complete workflow
        success = project.run_complete_workflow()
        
        if success:
            print("\n🎉 Success! Your fruit object detection project is ready!")
            print("Next steps:")
            print("1. Visit the Labellerr dashboard to monitor progress")
            print("2. Assign annotators to draw bounding boxes around fruits")
            print("3. Download the exported labeled data when complete")
            print("4. Use the data to train object detection ML models!")
        else:
            print("\n❌ Workflow failed. Check the logs above for details.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Workflow interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
