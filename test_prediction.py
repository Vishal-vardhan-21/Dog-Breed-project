import requests
import os
import random

# Base URL
url = "http://127.0.0.1:5000/predict"

# Get a random image from dataset
dataset_dir = "dataset/train"
breeds = os.listdir(dataset_dir)
random_breed = random.choice(breeds)
breed_dir = os.path.join(dataset_dir, random_breed)
images = os.listdir(breed_dir)
random_image = random.choice(images)
image_path = os.path.join(breed_dir, random_image)

print(f"Testing with image: {image_path} (True Breed: {random_breed})")

# Send POST request
with open(image_path, "rb") as img:
    files = {"file": img}
    try:
        response = requests.post(url, files=files)
        print(f"Status Code: {response.status_code}")
        # Print first 1000 chars safely by encoding to ascii and back
        print(response.text.encode('ascii', 'ignore').decode('ascii')[:1000]) 
    except Exception as e:
        print(f"Error: {e}")
