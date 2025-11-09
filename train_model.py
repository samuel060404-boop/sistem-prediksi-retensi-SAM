"""
Script untuk training model prediksi retensi pelanggan
Menggunakan Naive Bayes dan Logistic Regression
Disesuaikan dengan dataset E-Commerce yang sebenarnya
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score, f1_score
from sklearn.ensemble import VotingClassifier
import joblib
import os

def load_and_preprocess_data(file_path):
    """
    Load dan preprocess data dari Excel file
    """
    print("Loading data...")
    df = pd.read_excel(file_path)
    
    print(f"Data shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Tampilkan beberapa baris pertama untuk debugging
    print("\nFirst few rows:")
    print(df.head())
    
    return df

def create_retention_label(df):
    """
    Buat label retensi berdasarkan kolom Churn
    Churn = 1 berarti churned (tidak retained)
    Churn = 0 berarti retained
    Jadi retention = 1 - Churn
    """
    if 'Churn' in df.columns:
        # Churn=0 berarti retained, Churn=1 berarti churned
        # Untuk prediksi retensi: retention = 1 jika Churn=0
        df['retention'] = (1 - df['Churn']).astype(int)
        print(f"\nChurn distribution:")
        print(df['Churn'].value_counts())
        print(f"\nRetention distribution (1=retained, 0=churned):")
        print(df['retention'].value_counts())
    else:
        raise ValueError("Kolom 'Churn' tidak ditemukan dalam dataset!")
    
    return df

def encode_categorical_features(df):
    """
    Encode kolom kategorikal menjadi numerik
    """
    df_encoded = df.copy()
    
    categorical_cols = [
        'PreferredLoginDevice',
        'PreferredPaymentMode',
        'Gender',
        'PreferedOrderCat',
        'MaritalStatus'
    ]
    
    label_encoders = {}
    
    for col in categorical_cols:
        if col in df_encoded.columns:
            le = LabelEncoder()
            df_encoded[col + '_encoded'] = le.fit_transform(df_encoded[col].astype(str))
            label_encoders[col] = le
            print(f"Encoded {col}: {len(le.classes_)} unique values")
    
    return df_encoded, label_encoders

def prepare_features(df):
    """
    Siapkan features untuk training berdasarkan dataset yang sebenarnya
    """
    # Kolom yang akan digunakan sebagai features
    # Exclude: CustomerID (identifier), Churn (target), retention (target)
    feature_columns = [
        # Numerik features
        'Tenure',
        'CityTier',
        'WarehouseToHome',
        'HourSpendOnApp',
        'NumberOfDeviceRegistered',
        'SatisfactionScore',
        'NumberOfAddress',
        'Complain',
        'OrderAmountHikeFromlastYear',
        'CouponUsed',
        'OrderCount',
        'DaySinceLastOrder',
        'CashbackAmount',
        # Encoded categorical features
        'PreferredLoginDevice_encoded',
        'PreferredPaymentMode_encoded',
        'Gender_encoded',
        'PreferedOrderCat_encoded',
        'MaritalStatus_encoded'
    ]
    
    # Filter hanya kolom yang ada
    available_features = [col for col in feature_columns if col in df.columns]
    
    print(f"\nFeatures yang digunakan ({len(available_features)} features):")
    for i, feat in enumerate(available_features, 1):
        print(f"  {i:2d}. {feat}")
    
    # Handle missing values - fill dengan median untuk numerik
    X = df[available_features].copy()
    
    # Fill missing values
    for col in X.columns:
        if X[col].isnull().sum() > 0:
            if X[col].dtype in ['int64', 'float64']:
                median_val = X[col].median()
                X[col].fillna(median_val, inplace=True)
                print(f"  Filled {col} missing values with median: {median_val}")
            else:
                X[col].fillna(0, inplace=True)
    
    y = df['retention']
    
    return X, y, available_features

def evaluate_model(model, X_test, y_test, model_name):
    """
    Evaluasi model menggunakan Confusion Matrix dan metrics terkait
    """
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    
    # Ekstrak nilai dari confusion matrix
    # Format: [[TN, FP], [FN, TP]] untuk binary classification
    # y_test: 0=Churned, 1=Retained
    # y_pred: 0=Churned, 1=Retained
    # cm[0][0] = True Negative (TN) - Predicted Churned, Actual Churned
    # cm[0][1] = False Positive (FP) - Predicted Retained, Actual Churned
    # cm[1][0] = False Negative (FN) - Predicted Churned, Actual Retained
    # cm[1][1] = True Positive (TP) - Predicted Retained, Actual Retained
    
    TN = cm[0][0]  # True Negative: Predicted Churned, Actual Churned
    FP = cm[0][1]  # False Positive: Predicted Retained, Actual Churned
    FN = cm[1][0]  # False Negative: Predicted Churned, Actual Retained
    TP = cm[1][1]  # True Positive: Predicted Retained, Actual Retained
    
    # Hitung metrics dari Confusion Matrix
    accuracy = (TP + TN) / (TP + TN + FP + FN)
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0  # Precision untuk Retained
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0  # Recall (Sensitivity) untuk Retained
    specificity = TN / (TN + FP) if (TN + FP) > 0 else 0  # Specificity
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    auc = roc_auc_score(y_test, y_pred_proba)
    
    # Print evaluasi
    print(f"\n{'='*60}")
    print(f"EVALUASI MODEL: {model_name}")
    print(f"{'='*60}")
    
    # Confusion Matrix
    print(f"\nCONFUSION MATRIX:")
    print(f"{'':20s} {'Predicted':^20s}")
    print(f"{'':20s} {'Churned':^10s} {'Retained':^10s}")
    separator = '-' * 20
    print(f"{'Actual':20s} {separator}")
    print(f"{'Churned':20s} {TN:^10d} {FP:^10d}")
    print(f"{'Retained':20s} {FN:^10d} {TP:^10d}")
    
    # Metrics dari Confusion Matrix
    print(f"\nMETRICS DARI CONFUSION MATRIX:")
    print(f"{'='*60}")
    print(f"True Positive (TP):  {TP:4d} - Predicted Retained, Actual Retained")
    print(f"True Negative (TN):  {TN:4d} - Predicted Churned, Actual Churned")
    print(f"False Positive (FP): {FP:4d} - Predicted Retained, Actual Churned")
    print(f"False Negative (FN): {FN:4d} - Predicted Churned, Actual Retained")
    print(f"{'='*60}")
    
    # Performance Metrics
    print(f"\nPERFORMANCE METRICS:")
    print(f"{'='*60}")
    print(f"Accuracy:    {accuracy:.4f} ({accuracy*100:.2f}%)")
    print(f"Precision:   {precision:.4f} ({precision*100:.2f}%) - Dari prediksi Retained, berapa yang benar")
    print(f"Recall:      {recall:.4f} ({recall*100:.2f}%) - Dari yang sebenarnya Retained, berapa yang terdeteksi")
    print(f"Specificity: {specificity:.4f} ({specificity*100:.2f}%) - Dari yang sebenarnya Churned, berapa yang terdeteksi")
    print(f"F1-Score:   {f1:.4f} - Harmonic mean dari Precision dan Recall")
    print(f"AUC-ROC:     {auc:.4f}")
    print(f"{'='*60}")
    
    # Classification Report
    print(f"\nCLASSIFICATION REPORT:")
    print(classification_report(y_test, y_pred, target_names=['Churned', 'Retained']))
    
    return {
        'model': model,
        'confusion_matrix': cm,
        'TN': TN,
        'FP': FP,
        'FN': FN,
        'TP': TP,
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'specificity': specificity,
        'f1_score': f1,
        'auc': auc,
        'name': model_name
    }

def train_naive_bayes(X_train, X_test, y_train, y_test):
    """
    Training Naive Bayes model
    """
    print("\n" + "="*60)
    print("TRAINING NAIVE BAYES MODEL")
    print("="*60)
    
    # Naive Bayes tidak memerlukan scaling, tapi kita tetap gunakan scaled data untuk konsistensi
    model = GaussianNB()
    
    print("Training Gaussian Naive Bayes...")
    model.fit(X_train, y_train)
    
    # Evaluasi
    results = evaluate_model(model, X_test, y_test, "Naive Bayes")
    
    return results

def train_logistic_regression(X_train, X_test, y_train, y_test):
    """
    Training Logistic Regression model
    """
    print("\n" + "="*60)
    print("TRAINING LOGISTIC REGRESSION MODEL")
    print("="*60)
    
    # Logistic Regression memerlukan scaling
    model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight='balanced',
        solver='lbfgs'
    )
    
    print("Training Logistic Regression...")
    model.fit(X_train, y_train)
    
    # Evaluasi
    results = evaluate_model(model, X_test, y_test, "Logistic Regression")
    
    return results

def train_ensemble_model(X_train, X_test, y_train, y_test):
    """
    Training Ensemble model (Voting Classifier) dari Naive Bayes dan Logistic Regression
    """
    print("\n" + "="*60)
    print("TRAINING ENSEMBLE MODEL (Voting Classifier)")
    print("="*60)
    
    nb = GaussianNB()
    lr = LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight='balanced',
        solver='lbfgs'
    )
    
    # Voting Classifier dengan soft voting (menggunakan probabilitas)
    ensemble = VotingClassifier(
        estimators=[('nb', nb), ('lr', lr)],
        voting='soft',
        weights=[1, 1]  # Equal weights
    )
    
    print("Training Ensemble Model (Naive Bayes + Logistic Regression)...")
    ensemble.fit(X_train, y_train)
    
    # Evaluasi
    results = evaluate_model(ensemble, X_test, y_test, "Ensemble (NB + LR)")
    
    return results

def train_models(X, y):
    """
    Training semua model: Naive Bayes, Logistic Regression, dan Ensemble
    """
    print("\nSplitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    print("\nScaling features...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train semua model
    nb_results = train_naive_bayes(X_train_scaled, X_test_scaled, y_train, y_test)
    lr_results = train_logistic_regression(X_train_scaled, X_test_scaled, y_train, y_test)
    ensemble_results = train_ensemble_model(X_train_scaled, X_test_scaled, y_train, y_test)
    
    # Bandingkan performa berdasarkan Confusion Matrix
    print("\n" + "="*80)
    print("PERBANDINGAN MODEL BERDASARKAN CONFUSION MATRIX")
    print("="*80)
    print(f"{'Model':<30s} {'Accuracy':<12s} {'Precision':<12s} {'Recall':<12s} {'F1-Score':<12s}")
    print("-"*80)
    print(f"{nb_results['name']:<30s} {nb_results['accuracy']*100:>10.2f}%  {nb_results['precision']*100:>10.2f}%  {nb_results['recall']*100:>10.2f}%  {nb_results['f1_score']:>10.4f}")
    print(f"{lr_results['name']:<30s} {lr_results['accuracy']*100:>10.2f}%  {lr_results['precision']*100:>10.2f}%  {lr_results['recall']*100:>10.2f}%  {lr_results['f1_score']:>10.4f}")
    print(f"{ensemble_results['name']:<30s} {ensemble_results['accuracy']*100:>10.2f}%  {ensemble_results['precision']*100:>10.2f}%  {ensemble_results['recall']*100:>10.2f}%  {ensemble_results['f1_score']:>10.4f}")
    
    # Perbandingan Confusion Matrix
    print(f"\n{'='*80}")
    print("PERBANDINGAN CONFUSION MATRIX")
    print("="*80)
    print(f"{'Model':<30s} {'TP':<8s} {'TN':<8s} {'FP':<8s} {'FN':<8s}")
    print("-"*80)
    print(f"{nb_results['name']:<30s} {nb_results['TP']:>6d}  {nb_results['TN']:>6d}  {nb_results['FP']:>6d}  {nb_results['FN']:>6d}")
    print(f"{lr_results['name']:<30s} {lr_results['TP']:>6d}  {lr_results['TN']:>6d}  {lr_results['FP']:>6d}  {lr_results['FN']:>6d}")
    print(f"{ensemble_results['name']:<30s} {ensemble_results['TP']:>6d}  {ensemble_results['TN']:>6d}  {ensemble_results['FP']:>6d}  {ensemble_results['FN']:>6d}")
    
    # Pilih model terbaik berdasarkan F1-Score (balance antara precision dan recall)
    models = [nb_results, lr_results, ensemble_results]
    best_model = max(models, key=lambda x: x['f1_score'])
    
    print(f"\n{'='*80}")
    print(f"MODEL TERBAIK: {best_model['name']}")
    print(f"{'='*80}")
    print(f"Confusion Matrix:")
    print(f"  TP: {best_model['TP']:4d}  FP: {best_model['FP']:4d}")
    print(f"  FN: {best_model['FN']:4d}  TN: {best_model['TN']:4d}")
    print(f"\nMetrics:")
    print(f"  Accuracy:    {best_model['accuracy']*100:.2f}%")
    print(f"  Precision:  {best_model['precision']*100:.2f}%")
    print(f"  Recall:     {best_model['recall']*100:.2f}%")
    print(f"  Specificity: {best_model['specificity']*100:.2f}%")
    print(f"  F1-Score:   {best_model['f1_score']:.4f}")
    print(f"  AUC-ROC:    {best_model['auc']:.4f}")
    print("="*80)
    
    return best_model['model'], scaler, X.columns.tolist()

def save_models(nb_model, lr_model, ensemble_model, nb_results, lr_results, ensemble_results, scaler, label_encoders, feature_names, model_dir='models'):
    """
    Simpan semua model, scaler, label encoders, dan hasil evaluasi
    """
    os.makedirs(model_dir, exist_ok=True)
    
    # Simpan semua model
    nb_path = os.path.join(model_dir, 'naive_bayes_model.pkl')
    lr_path = os.path.join(model_dir, 'logistic_regression_model.pkl')
    ensemble_path = os.path.join(model_dir, 'ensemble_model.pkl')
    scaler_path = os.path.join(model_dir, 'scaler.pkl')
    encoders_path = os.path.join(model_dir, 'label_encoders.pkl')
    feature_names_path = os.path.join(model_dir, 'feature_names.json')
    
    joblib.dump(nb_model, nb_path)
    joblib.dump(lr_model, lr_path)
    joblib.dump(ensemble_model, ensemble_path)
    joblib.dump(scaler, scaler_path)
    joblib.dump(label_encoders, encoders_path)
    
    import json
    with open(feature_names_path, 'w') as f:
        json.dump(feature_names, f, indent=2)
    
    # Simpan hasil evaluasi (confusion matrix dan metrics)
    evaluation_results = {
        'naive_bayes': {
            'confusion_matrix': nb_results['confusion_matrix'].tolist(),
            'TP': int(nb_results['TP']),
            'TN': int(nb_results['TN']),
            'FP': int(nb_results['FP']),
            'FN': int(nb_results['FN']),
            'accuracy': float(nb_results['accuracy']),
            'precision': float(nb_results['precision']),
            'recall': float(nb_results['recall']),
            'specificity': float(nb_results['specificity']),
            'f1_score': float(nb_results['f1_score']),
            'auc': float(nb_results['auc'])
        },
        'logistic_regression': {
            'confusion_matrix': lr_results['confusion_matrix'].tolist(),
            'TP': int(lr_results['TP']),
            'TN': int(lr_results['TN']),
            'FP': int(lr_results['FP']),
            'FN': int(lr_results['FN']),
            'accuracy': float(lr_results['accuracy']),
            'precision': float(lr_results['precision']),
            'recall': float(lr_results['recall']),
            'specificity': float(lr_results['specificity']),
            'f1_score': float(lr_results['f1_score']),
            'auc': float(lr_results['auc'])
        },
        'ensemble': {
            'confusion_matrix': ensemble_results['confusion_matrix'].tolist(),
            'TP': int(ensemble_results['TP']),
            'TN': int(ensemble_results['TN']),
            'FP': int(ensemble_results['FP']),
            'FN': int(ensemble_results['FN']),
            'accuracy': float(ensemble_results['accuracy']),
            'precision': float(ensemble_results['precision']),
            'recall': float(ensemble_results['recall']),
            'specificity': float(ensemble_results['specificity']),
            'f1_score': float(ensemble_results['f1_score']),
            'auc': float(ensemble_results['auc'])
        }
    }
    
    evaluation_path = os.path.join(model_dir, 'evaluation_results.json')
    with open(evaluation_path, 'w') as f:
        json.dump(evaluation_results, f, indent=2)
    
    print(f"\n{'='*60}")
    print("MODEL SAVED")
    print(f"{'='*60}")
    print(f"Naive Bayes: {nb_path}")
    print(f"Logistic Regression: {lr_path}")
    print(f"Ensemble: {ensemble_path}")
    print(f"Scaler: {scaler_path}")
    print(f"Label Encoders: {encoders_path}")
    print(f"Feature Names: {feature_names_path}")
    print(f"Evaluation Results: {evaluation_path}")
    
    # Simpan model default (ensemble sebagai default)
    default_model_path = os.path.join(model_dir, 'customer_retention_model.pkl')
    joblib.dump(ensemble_model, default_model_path)
    print(f"Default Model (Ensemble): {default_model_path}")

def main():
    """
    Main function untuk training
    """
    # Path ke dataset
    dataset_path = 'dataset/E Commerce Dataset.xlsx'
    
    if not os.path.exists(dataset_path):
        print(f"Error: File {dataset_path} tidak ditemukan!")
        return
    
    # Load dan preprocess data
    df = load_and_preprocess_data(dataset_path)
    
    # Buat label retensi dari kolom Churn
    df = create_retention_label(df)
    
    # Encode categorical features
    print("\nEncoding categorical features...")
    df, label_encoders = encode_categorical_features(df)
    
    # Siapkan features
    X, y, feature_names = prepare_features(df)
    
    # Training semua model
    print("\n" + "="*60)
    print("TRAINING SEMUA MODEL")
    print("="*60)
    
    # Split data dan scale
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Naive Bayes
    nb_model = GaussianNB()
    nb_model.fit(X_train_scaled, y_train)
    nb_results = evaluate_model(nb_model, X_test_scaled, y_test, "Naive Bayes")
    
    # Train Logistic Regression
    lr_model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight='balanced',
        solver='lbfgs'
    )
    lr_model.fit(X_train_scaled, y_train)
    lr_results = evaluate_model(lr_model, X_test_scaled, y_test, "Logistic Regression")
    
    # Train Ensemble
    ensemble_model = VotingClassifier(
        estimators=[('nb', GaussianNB()), ('lr', LogisticRegression(max_iter=1000, random_state=42, class_weight='balanced', solver='lbfgs'))],
        voting='soft',
        weights=[1, 1]
    )
    ensemble_model.fit(X_train_scaled, y_train)
    ensemble_results = evaluate_model(ensemble_model, X_test_scaled, y_test, "Ensemble (NB + LR)")
    
    # Bandingkan performa
    print("\n" + "="*60)
    print("PERBANDINGAN MODEL")
    print("="*60)
    print(f"{'Model':<30s} {'Accuracy':<12s} {'F1-Score':<12s} {'AUC-ROC':<12s}")
    print("-"*60)
    print(f"{nb_results['name']:<30s} {nb_results['accuracy']*100:>10.2f}%  {nb_results['f1_score']:>10.4f}  {nb_results['auc']:>10.4f}")
    print(f"{lr_results['name']:<30s} {lr_results['accuracy']*100:>10.2f}%  {lr_results['f1_score']:>10.4f}  {lr_results['auc']:>10.4f}")
    print(f"{ensemble_results['name']:<30s} {ensemble_results['accuracy']*100:>10.2f}%  {ensemble_results['f1_score']:>10.4f}  {ensemble_results['auc']:>10.4f}")
    
    # Pilih model terbaik
    models = [nb_results, lr_results, ensemble_results]
    best_model = max(models, key=lambda x: x['f1_score'])
    
    print(f"\n{'='*60}")
    print(f"MODEL TERBAIK: {best_model['name']}")
    print(f"  Accuracy: {best_model['accuracy']*100:.2f}%")
    print(f"  F1-Score: {best_model['f1_score']:.4f}")
    print(f"  AUC-ROC: {best_model['auc']:.4f}")
    print("="*60)
    
    # Simpan semua model dan hasil evaluasi
    save_models(nb_model, lr_model, ensemble_model, nb_results, lr_results, ensemble_results, scaler, label_encoders, feature_names)
    
    print("\n" + "="*60)
    print("TRAINING SELESAI!")
    print("="*60)
    print("\nCatatan:")
    print("- Semua model telah disimpan")
    print("- Model default (ensemble) akan digunakan di app.py")
    print("- Anda bisa mengubah model yang digunakan di app.py jika diperlukan")

if __name__ == '__main__':
    main()
