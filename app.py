from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load('sonar_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get 60 features from form
        features = [float(request.form.get(str(i))) for i in range(60)]
        final_features = np.array(features).reshape(1, -1)

        # Predict
        prediction = model.predict(final_features)[0]

        # Map to label and color
        if prediction == 'R':
            result = "Rock"
            color_class = "rock"
        elif prediction == 'M':
            result = "Mine"
            color_class = "mine"
        else:
            result = "Unknown"
            color_class = "unknown"

        return render_template('index.html', prediction_text=result, color_class=color_class)
    
    except Exception as e:
        return render_template('index.html', prediction_text=f"⚠️ Error: {str(e)}", color_class="unknown")

if __name__ == "__main__":
    app.run(debug=True)
