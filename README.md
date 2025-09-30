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

## 🏗 Project Structure
face_detection_project/
├── data/                    # Datasets and training data
│   ├── raw/                 # Raw downloaded datasets
│   └── processed/           # Preprocessed data
├── models/                  # Trained models
│   ├── face_detector.h5     # Custom CNN model
│   └── encodings.pkl        # Face encodings
├── face_detector.py         # Core face detection class
├── data_loader.py           # Dataset loading utilities
├── model_trainer.py         # CNN training script
├── app.py                   # Streamlit web application
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
└── test_image.jpg          # Sample test image

## Author
Sujal


