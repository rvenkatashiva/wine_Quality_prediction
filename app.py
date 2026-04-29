from flask import Flask, request, render_template
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load the model and scaler
with open('random_forest_model.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

with open('scaler.pkl', 'rb') as scaler_file:
    scaler = pickle.load(scaler_file)

# Assuming you have the feature names from X.columns
# You might need to save X.columns as well, or hardcode them if they are constant
feature_names = ['fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar', 
                 'chlorides', 'free sulfur dioxide', 'total sulfur dioxide', 'density', 
                 'pH', 'sulphates', 'alcohol'] # Replace with your actual feature names if different

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction_text = None
    if request.method == 'POST':
        try:
            # Get form data
            data = [
                float(request.form['fixed_acidity']),
                float(request.form['volatile_acidity']),
                float(request.form['citric_acid']),
                float(request.form['residual_sugar']),
                float(request.form['chlorides']),
                float(request.form['free_sulfur_dioxide']),
                float(request.form['total_sulfur_dioxide']),
                float(request.form['density']),
                float(request.form['pH']),
                float(request.form['sulphates']),
                float(request.form['alcohol'])
            ]
            
            # Create a DataFrame with the correct column names for scaling
            input_df = pd.DataFrame([data], columns=feature_names)
            
            # Scale the input features
            scaled_data = scaler.transform(input_df)
            
            # Make prediction
            prediction = model.predict(scaled_data)[0]
            prediction_text = f"Predicted Wine Quality: {int(prediction)}"
        except ValueError:
            prediction_text = "Invalid input. Please enter numeric values for all fields."
        except Exception as e:
            prediction_text = f"An error occurred: {str(e)}"

    return render_template('index.html', prediction=prediction_text)

if __name__ == '__main__':
    app.run(debug=True)