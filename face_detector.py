import cv2
import numpy as np
import tensorflow as tf
from mtcnn import MTCNN
import matplotlib.pyplot as plt

class FaceDetector:
    def __init__(self):
        """Initialize face detector with MTCNN"""
        self.detector = MTCNN()
        print("Face Detector initialized!")
    
    def detect_faces(self, image_path):
        """
        Detect faces in image
        """
        # Load image
        image = cv2.imread(image_path)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Detect faces
        results = self.detector.detect_faces(image_rgb)
        
        return image_rgb, results
    
    def draw_boxes(self, image, faces):
        """
        Draw bounding boxes around detected faces
        """
        for face in faces:
            x, y, w, h = face['box']
            confidence = face['confidence']
            
            # Draw rectangle
            cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            # Add confidence text
            cv2.putText(image, f'{confidence:.2f}', (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
        
        return image

# Test function
def test_detector():
    detector = FaceDetector()
    
    # Test with sample image (download koi bhi face image)
    image, faces = detector.detect_faces('test_image.jpg')
    result = detector.draw_boxes(image.copy(), faces)
    
    plt.figure(figsize=(10, 8))
    plt.imshow(result)
    plt.axis('off')
    plt.title(f'Detected {len(faces)} faces')
    plt.show()

if __name__ == "__main__":
    test_detector()
