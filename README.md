# 🔍 Face Detection Project

A complete face detection and recognition system built with Python, TensorFlow, OpenCV, and Streamlit. This project uses both traditional computer vision techniques and deep learning approaches for accurate face detection in images.

## 🚀 Features

- **Real-time Face Detection** using MTCNN (Multi-task CNN)
- **Traditional Face Detection** with OpenCV Haar Cascades
- **Custom CNN Model** for face recognition
- **Interactive Web Interface** with Streamlit
- **Batch Processing** for multiple images
- **Confidence Scoring** for detection accuracy
- **Bounding Box Visualization** with confidence levels

## 🛠 Tech Stack

- **Python 3.8+**
- **TensorFlow 2.x** - Deep learning framework
- **OpenCV** - Computer vision library
- **MTCNN** - Multi-task face detection
- **Streamlit** - Web interface
- **NumPy** - Numerical computations
- **Matplotlib** - Visualization
- **Kaggle API** - Dataset management

## 📦 Installation

### 1. Clone the Repository

### 2. Create Virtual Environment

### 3. Install Dependencies

### 4. Setup Kaggle API (Optional for dataset download)
- Download `kaggle.json` from Kaggle Account Settings
- Place it in `~/.kaggle/` directory
- Set permissions: `chmod 600 ~/.kaggle/kaggle.json`

## 📋 Directory & File Descriptions

### 📂 Directories

| Directory | Description |
|-----------|-------------|
| `data/` | Contains all dataset files and data-related folders |
| `data/raw/` | Original downloaded datasets from Kaggle/other sources |
| `data/processed/` | Cleaned and preprocessed data ready for training |
| `models/` | Stores trained machine learning models and encodings |

### 📄 Files


| File | Purpose |
|------|---------|
| `face_detector.py` | Main face detection class with MTCNN and OpenCV implementations |
| `data_loader.py` | Functions for downloading, loading, and preprocessing datasets |
| `model_trainer.py` | CNN model architecture, training, and evaluation scripts |
| `app.py` | Streamlit web application for interactive face detection |
| `requirements.txt` | List of Python package dependencies for the project |
| `README.md` | Project documentation, setup instructions, and usage guide |
| `test_image.jpg` | Sample image file for testing face detection functionality |

### 🏗️ Model Files

| Model File | Description |
|------------|-------------|
| `face_detector.h5` | Trained TensorFlow/Keras CNN model for face detection |
| `encodings.pkl` | Serialized face encodings for face recognition tasks |

## Author
Sujal


