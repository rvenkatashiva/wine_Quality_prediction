# Wine Quality Prediction

A Flask-based web application for predicting wine quality using machine learning.

## Features

- Predict wine quality based on physicochemical properties
- User-friendly web interface
- Pre-trained Random Forest model
- Feature scaling for accurate predictions

## Installation

1. Clone the repository:
```bash
git clone https://github.com/rvenkatashiva/wine_Quality_prediction.git
cd wine_quality_prediction
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Flask application:
```bash
python app.py
```

Then open your browser and go to `http://localhost:5000`

## Input Features

- Fixed Acidity
- Volatile Acidity
- Citric Acid
- Residual Sugar
- Chlorides
- Free Sulfur Dioxide
- Total Sulfur Dioxide
- Density
- pH
- Sulphates
- Alcohol

## Model

The prediction is made using a Random Forest classifier trained on wine quality data.

## License

MIT License
