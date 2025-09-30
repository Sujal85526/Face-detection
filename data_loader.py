import kaggle
import os
import zipfile

def download_dataset():
    """
    Download face detection dataset from Kaggle
    """
    # Kaggle API setup (kaggle.json required)
    os.system('kaggle datasets download -d dataturks/face-detection-in-images')
    
    # Unzip
    with zipfile.ZipFile('face-detection-in-images.zip', 'r') as zip_ref:
        zip_ref.extractall('./data/')
    
    print("Dataset downloaded successfully!")

def load_images():
    """
    Load images from dataset
    """
    import glob
    
    image_paths = glob.glob('./data/**/*.jpg', recursive=True)
    print(f"Found {len(image_paths)} images")
    
    return image_paths

if __name__ == "__main__":
    download_dataset()
    images = load_images()
