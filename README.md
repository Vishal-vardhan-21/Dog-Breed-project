# Dog Breed Identification

This is a Flask-based web application that uses a deep learning model to predict the breed of a dog from an uploaded image.

## Features
-   **Deep Learning Model**: Uses a trained Keras model (`dogbreed.h5`) to classify 20 variations of dog breeds.
-   **Top 3 Predictions**: Displays the top 3 likely breeds with confidence scores.
-   **User Interface**: Simple and clean interface with confidence bars.

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd Dog-Breed-project
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**:
    ```bash
    python app.py
    ```

4.  **Access the app**:
    Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Project Structure
-   `app.py`: Main Flask application file.
-   `model/`: Contains the trained model file.
-   `static/`: CSS and other static assets.
-   `templates/`: HTML templates.
-   `dataset/`: Training dataset (not included in repo if ignored).

## Requirements
-   Python 3.x
-   Flask
-   TensorFlow
-   Pillow
