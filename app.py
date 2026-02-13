from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)

# Load trained model
model = load_model("model/dogbreed.h5")

# Class names (must match training folders)
class_names = sorted(os.listdir("dataset/train"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST", "GET"])

def predict():
    file = request.files["file"]

    # Save uploaded file
    filepath = os.path.join("uploads", file.filename)
    file.save(filepath)

    # Load and preprocess image
    img = image.load_img(filepath, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    preds = model.predict(img_array)[0] # Get first sample predictions
    
    # Get top 3 indices
    top_3_indices = preds.argsort()[-3:][::-1]
    
    top_predictions = []
    for i in top_3_indices:
        breed = class_names[i]
        prob = float(preds[i]) * 100
        top_predictions.append({"breed": breed, "probability": round(prob, 2)})
        print(f"{breed}: {prob:.2f}%")

    # Primary prediction
    primary_pred = top_predictions[0]

    return render_template(
        "output.html",
        prediction=primary_pred["breed"],
        confidence=primary_pred["probability"],
        top_predictions=top_predictions
    )

if __name__ == "__main__":
    app.run(debug=True)
