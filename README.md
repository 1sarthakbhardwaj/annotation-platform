# Labellerr SDK: Fruit Object Detection

This project demonstrates how to use Labellerr's Python SDK to create an object detection annotation project for drawing bounding boxes around fruits and classifying their ripeness.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Kaggle API
1. Go to [Kaggle](https://www.kaggle.com/) and sign in
2. Go to Account → API → Create New API Token
3. Download `kaggle.json` and place it in `~/.kaggle/` directory
4. Set permissions: `chmod 600 ~/.kaggle/kaggle.json`

### 3. Set Up Labellerr API
1. Sign up at [Labellerr](https://labellerr.com/)
2. Get your API credentials from Account Settings
3. Copy `.env.example` to `.env` and fill in your credentials

### 4. Run the Project
```bash
python fruit_annotation.py
```

## 📁 Project Structure
```
.
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .env                     # Your API credentials (create this)
├── fruit_annotation.py      # Main annotation script
├── data/                    # Dataset directory (created automatically)
│   └── images/             # Fruit images for annotation
└── exports/                 # Exported labeled data (created automatically)
```

## 🔑 Environment Variables
Create a `.env` file with your Labellerr credentials:
```bash
LABELLERR_CLIENT_ID=your_client_id
LABELLERR_API_KEY=your_api_key
LABELLERR_API_SECRET=your_api_secret
LABELLERR_EMAIL=your_email@example.com
```

## 📊 Dataset
This project uses the "Ripe and Unripe Tomatoes" dataset from Kaggle, which contains:
- Ripe tomatoes (red/orange)
- Unripe tomatoes (green)
- Perfect for binary classification

## 🎯 Annotation Process
1. **Project Creation**: Creates a Labellerr project with bounding box annotation + ripeness classification
2. **Image Upload**: Automatically uploads all fruit images
3. **Annotation**: Annotators draw bounding boxes around each fruit and classify ripeness
4. **Export**: Download labeled data with bounding box coordinates in JSON/CSV/COCO format

## 📝 Output
The script will:
- Create a Labellerr project
- Upload fruit images
- Provide project ID for monitoring
- Export labeled data when complete

## 🛠️ Customization
- Modify `annotation_guide` in the script to change annotation types (bounding_box, polygon, keypoint)
- Change dataset by modifying the Kaggle dataset ID
- Adjust export format (JSON, CSV, COCO with bounding box coordinates)
- Add more annotation types for complex object detection tasks

## 📚 API Reference
- [Labellerr SDK Documentation](https://docs.labellerr.com/)
- [Kaggle API Documentation](https://github.com/Kaggle/kaggle-api)

## 🤝 Support
- Labellerr Support: [support@labellerr.com](mailto:support@labellerr.com)
- Issues: Create an issue in this repository

## 📄 License
This project is for educational purposes. Please respect Kaggle's dataset terms and Labellerr's service terms.
