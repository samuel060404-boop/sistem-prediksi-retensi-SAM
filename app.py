"""
Sistem Prediksi Retensi Pelanggan E-Commerce
Aplikasi Flask untuk memprediksi apakah pelanggan akan bertahan atau churn
Menggunakan Naive Bayes dan Logistic Regression
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import os
import numpy as np
import json

app = Flask(__name__)

# Path ke model
NB_MODEL_PATH = 'models/naive_bayes_model.pkl'
LR_MODEL_PATH = 'models/logistic_regression_model.pkl'
ENSEMBLE_MODEL_PATH = 'models/ensemble_model.pkl'
DEFAULT_MODEL_PATH = 'models/customer_retention_model.pkl'  # Default: ensemble
SCALER_PATH = 'models/scaler.pkl'
ENCODERS_PATH = 'models/label_encoders.pkl'
FEATURE_NAMES_PATH = 'models/feature_names.json'

# Global variables untuk model, scaler, dan encoders
nb_model = None
lr_model = None
ensemble_model = None
default_model = None
scaler = None
label_encoders = None
feature_names = None
current_model = None
current_model_name = None

def load_models():
    """Load semua model, scaler, dan label encoders yang sudah ditraining"""
    global nb_model, lr_model, ensemble_model, default_model, scaler, label_encoders, feature_names, current_model, current_model_name
    
    try:
        # Load Naive Bayes
        if os.path.exists(NB_MODEL_PATH):
            nb_model = joblib.load(NB_MODEL_PATH)
            print(f"Naive Bayes model loaded from {NB_MODEL_PATH}")
        
        # Load Logistic Regression
        if os.path.exists(LR_MODEL_PATH):
            lr_model = joblib.load(LR_MODEL_PATH)
            print(f"Logistic Regression model loaded from {LR_MODEL_PATH}")
        
        # Load Ensemble
        if os.path.exists(ENSEMBLE_MODEL_PATH):
            ensemble_model = joblib.load(ENSEMBLE_MODEL_PATH)
            print(f"Ensemble model loaded from {ENSEMBLE_MODEL_PATH}")
        
        # Load default model (ensemble)
        if os.path.exists(DEFAULT_MODEL_PATH):
            default_model = joblib.load(DEFAULT_MODEL_PATH)
            print(f"Default model loaded from {DEFAULT_MODEL_PATH}")
        
        # Load scaler
        if os.path.exists(SCALER_PATH):
            scaler = joblib.load(SCALER_PATH)
            print(f"Scaler loaded from {SCALER_PATH}")
        
        # Load label encoders
        if os.path.exists(ENCODERS_PATH):
            label_encoders = joblib.load(ENCODERS_PATH)
            print(f"Label encoders loaded from {ENCODERS_PATH}")
        
        # Load feature names
        if os.path.exists(FEATURE_NAMES_PATH):
            with open(FEATURE_NAMES_PATH, 'r') as f:
                feature_names = json.load(f)
            print(f"Feature names loaded from {FEATURE_NAMES_PATH}")
        
        # Set default model (ensemble jika ada, jika tidak gunakan yang tersedia)
        if ensemble_model is not None:
            current_model = ensemble_model
            current_model_name = "Ensemble (Naive Bayes + Logistic Regression)"
        elif default_model is not None:
            current_model = default_model
            current_model_name = "Ensemble (Default)"
        elif lr_model is not None:
            current_model = lr_model
            current_model_name = "Logistic Regression"
        elif nb_model is not None:
            current_model = nb_model
            current_model_name = "Naive Bayes"
        else:
            current_model = None
            current_model_name = None
        
        return current_model is not None and scaler is not None
    except Exception as e:
        print(f"Error loading models: {e}")
        return False

def encode_categorical_value(col_name, value):
    """Encode nilai kategorikal menggunakan label encoder"""
    if label_encoders and col_name in label_encoders:
        try:
            return label_encoders[col_name].transform([str(value)])[0]
        except ValueError:
            # Jika value tidak ada di encoder, return 0
            return 0
    return 0

@app.route('/')
def index():
    """Halaman utama"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint untuk prediksi retensi pelanggan"""
    try:
        if current_model is None or scaler is None or feature_names is None:
            return jsonify({
                'error': 'Model belum dimuat. Silakan training model terlebih dahulu dengan menjalankan train_model.py'
            }), 500
        
        # Ambil data dari request
        data = request.json
        
        # Ambil model yang dipilih (jika ada parameter model_type)
        model_type = data.get('model_type', 'ensemble').lower()
        selected_model = current_model
        selected_model_name = current_model_name
        
        if model_type == 'naive_bayes' and nb_model is not None:
            selected_model = nb_model
            selected_model_name = "Naive Bayes"
        elif model_type == 'logistic_regression' and lr_model is not None:
            selected_model = lr_model
            selected_model_name = "Logistic Regression"
        elif model_type == 'ensemble' and ensemble_model is not None:
            selected_model = ensemble_model
            selected_model_name = "Ensemble (Naive Bayes + Logistic Regression)"
        
        # Siapkan features sesuai urutan feature_names
        features = []
        for feat_name in feature_names:
            if feat_name.endswith('_encoded'):
                # Ini adalah kolom kategorikal yang sudah di-encode
                original_col = feat_name.replace('_encoded', '')
                if original_col in data:
                    encoded_val = encode_categorical_value(original_col, data[original_col])
                    features.append(float(encoded_val))
                else:
                    features.append(0.0)
            else:
                # Kolom numerik
                if feat_name in data:
                    features.append(float(data.get(feat_name, 0)))
                else:
                    features.append(0.0)
        
        # Transform features
        features_array = np.array(features).reshape(1, -1)
        features_scaled = scaler.transform(features_array)
        
        # Prediksi
        prediction = selected_model.predict(features_scaled)[0]
        prediction_proba = selected_model.predict_proba(features_scaled)[0]
        
        # Interpretasi hasil
        # prediction = 1 berarti retained, 0 berarti churned
        result = {
            'prediction': 'Retained' if prediction == 1 else 'Churned',
            'confidence': float(max(prediction_proba)) * 100,
            'retention_probability': float(prediction_proba[1]) * 100,
            'churn_probability': float(prediction_proba[0]) * 100,
            'model_used': selected_model_name
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'nb_model_loaded': nb_model is not None,
        'lr_model_loaded': lr_model is not None,
        'ensemble_model_loaded': ensemble_model is not None,
        'default_model_loaded': default_model is not None,
        'current_model': current_model_name,
        'scaler_loaded': scaler is not None,
        'encoders_loaded': label_encoders is not None,
        'feature_names_loaded': feature_names is not None
    })

@app.route('/features')
def get_features():
    """Endpoint untuk mendapatkan daftar features yang diperlukan"""
    if feature_names is None:
        return jsonify({'error': 'Feature names belum dimuat'}), 500
    
    return jsonify({
        'features': feature_names,
        'count': len(feature_names)
    })

@app.route('/models')
def get_models():
    """Endpoint untuk mendapatkan daftar model yang tersedia"""
    models = []
    
    if nb_model is not None:
        models.append({'name': 'naive_bayes', 'display_name': 'Naive Bayes'})
    if lr_model is not None:
        models.append({'name': 'logistic_regression', 'display_name': 'Logistic Regression'})
    if ensemble_model is not None:
        models.append({'name': 'ensemble', 'display_name': 'Ensemble (NB + LR)'})
    
    return jsonify({
        'available_models': models,
        'current_model': current_model_name,
        'default_model': 'ensemble'
    })

if __name__ == '__main__':
    # Load model saat aplikasi start
    print("Loading models...")
    if load_models():
        print(f"Models loaded successfully! Current model: {current_model_name}")
    else:
        print("Warning: Models belum dimuat. Jalankan train_model.py terlebih dahulu.")
    
    # Production: gunakan environment variable PORT, default 5000
    # Development: bisa set FLASK_DEBUG=True
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    app.run(debug=debug, host='0.0.0.0', port=port)
