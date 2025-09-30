import streamlit as st
import cv2
import numpy as np
from PIL import Image
from face_detector import FaceDetector

st.title("🔍 Face Detection App")
st.write("Upload an image to detect faces!")

# Initialize detector
@st.cache_resource
def load_detector():
    return FaceDetector()

detector = load_detector()

# File uploader
uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    # Load image
    image = Image.open(uploaded_file)
    image_np = np.array(image)
    
    # Display original
    st.subheader("Original Image")
    st.image(image, width=400)
    
    # Detect faces
    with st.spinner("Detecting faces..."):
        # Convert PIL to OpenCV format
        image_cv = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)
        
        # Save temporarily for detection
        temp_path = 'temp_image.jpg'
        cv2.imwrite(temp_path, image_cv)
        
        # Detect
        img_rgb, faces = detector.detect_faces(temp_path)
        result = detector.draw_boxes(img_rgb.copy(), faces)
    
    # Display results
    st.subheader(f"Detected {len(faces)} faces")
    st.image(result, width=400)
    
    # Face details
    for i, face in enumerate(faces):
        st.write(f"Face {i+1}: Confidence = {face['confidence']:.2f}")

# Sidebar info
st.sidebar.markdown("## How it works:")
st.sidebar.write("1. Upload an image")
st.sidebar.write("2. MTCNN detects faces")
st.sidebar.write("3. Results displayed with bounding boxes")
