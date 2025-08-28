# 🚀 Quick Start Guide

Get up and running with Labellerr SDK for Object Detection in 5 minutes!

## ⚡ Super Quick Setup

### 1. Clone and Setup (30 seconds)
```bash
# Run the automated setup script
./setup.sh

# Or on Windows:
setup.bat
```

### 2. Configure Credentials (1 minute)
1. Copy `env_template.txt` to `.env`
2. Fill in your Labellerr API credentials:
   - `LABELLERR_CLIENT_ID`
   - `LABELLERR_API_KEY` 
   - `LABELLERR_API_SECRET`
   - `LABELLERR_EMAIL`

### 3. Test Setup (30 seconds)
```bash
python test_setup.py
```

### 4. Run Demo (1 minute)
```bash
python demo.py
```

### 5. Execute Full Workflow (2 minutes)
```bash
python fruit_annotation.py
```

## 🎯 What You'll Get

- ✅ Labellerr project with bounding box object detection
- ✅ Fruit images automatically uploaded from Kaggle
- ✅ Ready for annotators to draw bounding boxes around fruits
- ✅ Export configuration for labeled data with coordinates

## 🔑 Required Credentials

1. **Labellerr Account**: Sign up at [labellerr.com](https://labellerr.com)
2. **Kaggle API**: Download `kaggle.json` from [Kaggle](https://kaggle.com)

## 📁 Project Structure

```
.
├── 🚀 setup.sh              # Automated setup (Mac/Linux)
├── 🚀 setup.bat             # Automated setup (Windows)
├── 🧪 test_setup.py         # Verify your setup
├── 🎯 demo.py               # Step-by-step demo
├── 🍎 fruit_annotation.py   # Full workflow
├── 📚 README.md              # Detailed documentation
└── 🔑 env_template.txt      # Credentials template
```

## 🆘 Need Help?

- **Setup Issues**: Run `python test_setup.py`
- **Demo**: Run `python demo.py` 
- **Full Workflow**: Run `python fruit_annotation.py`
- **Documentation**: See `README.md`

## 🎉 Success!

Once running, you'll have:
- A Labellerr project with fruit images
- "Ripe" vs "Unripe" classification setup
- Ready for your annotation team
- Export configuration for ML training data

Happy labeling! 🍎🍌🍊
