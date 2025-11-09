"""
Script untuk menganalisis dataset E-Commerce secara mendalam
"""

import pandas as pd
import numpy as np
import os

def analyze_dataset(file_path):
    """
    Analisis mendalam dataset E-Commerce
    """
    print("=" * 80)
    print("ANALISIS DATASET E-COMMERCE")
    print("=" * 80)
    
    # Load dataset
    print(f"\nLoading dataset dari: {file_path}")
    df = pd.read_excel(file_path)
    
    # 1. Informasi Dasar
    print("\n" + "=" * 80)
    print("1. INFORMASI DASAR DATASET")
    print("=" * 80)
    print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nNama Kolom ({len(df.columns)} kolom):")
    for i, col in enumerate(df.columns, 1):
        print(f"  {i:2d}. {col}")
    
    # 2. Tipe Data
    print("\n" + "=" * 80)
    print("2. TIPE DATA SETIAP KOLOM")
    print("=" * 80)
    print(df.dtypes)
    
    # 3. Preview Data
    print("\n" + "=" * 80)
    print("3. PREVIEW DATA (5 baris pertama)")
    print("=" * 80)
    print(df.head())
    
    # 4. Preview Data (5 baris terakhir)
    print("\n" + "=" * 80)
    print("4. PREVIEW DATA (5 baris terakhir)")
    print("=" * 80)
    print(df.tail())
    
    # 5. Statistik Deskriptif
    print("\n" + "=" * 80)
    print("5. STATISTIK DESKRIPTIF (Kolom Numerik)")
    print("=" * 80)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        print(df[numeric_cols].describe())
    else:
        print("Tidak ada kolom numerik")
    
    # 6. Missing Values
    print("\n" + "=" * 80)
    print("6. MISSING VALUES")
    print("=" * 80)
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    missing_df = pd.DataFrame({
        'Missing Count': missing,
        'Missing Percentage': missing_pct
    })
    missing_df = missing_df[missing_df['Missing Count'] > 0]
    if len(missing_df) > 0:
        print(missing_df)
    else:
        print("Tidak ada missing values")
    
    # 7. Unique Values per Kolom
    print("\n" + "=" * 80)
    print("7. UNIQUE VALUES PER KOLOM")
    print("=" * 80)
    for col in df.columns:
        unique_count = df[col].nunique()
        print(f"{col:30s}: {unique_count:6d} unique values", end="")
        if unique_count <= 20:
            print(f" -> {list(df[col].unique())}")
        else:
            print(f" -> Sample: {list(df[col].unique()[:5])}...")
    
    # 8. Distribusi Kolom Kategorikal
    print("\n" + "=" * 80)
    print("8. DISTRIBUSI KOLOM KATEGORIKAL")
    print("=" * 80)
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    for col in categorical_cols:
        print(f"\n{col}:")
        print(df[col].value_counts().head(10))
    
    # 9. Analisis Kolom Potensial untuk Retensi
    print("\n" + "=" * 80)
    print("9. ANALISIS KOLOM POTENSIAL UNTUK PREDIKSI RETENSI")
    print("=" * 80)
    
    # Cari kolom yang relevan dengan retensi
    retention_keywords = [
        'order', 'purchase', 'buy', 'transaction', 'spent', 'amount', 'value',
        'day', 'date', 'time', 'last', 'first', 'active', 'churn', 'retention',
        'customer', 'user', 'client', 'product', 'item', 'return', 'cancel'
    ]
    
    potential_features = []
    for col in df.columns:
        col_lower = col.lower()
        if any(keyword in col_lower for keyword in retention_keywords):
            potential_features.append(col)
            print(f"[*] {col} (tipe: {df[col].dtype})")
    
    if len(potential_features) == 0:
        print("Tidak ditemukan kolom yang jelas terkait retensi")
        print("Semua kolom numerik akan dipertimbangkan sebagai features")
    
    # 10. Cek Kolom Target Potensial
    print("\n" + "=" * 80)
    print("10. KOLOM TARGET POTENSIAL (Retention/Churn)")
    print("=" * 80)
    target_keywords = ['churn', 'retention', 'active', 'status', 'label', 'target']
    target_cols = []
    for col in df.columns:
        col_lower = col.lower()
        if any(keyword in col_lower for keyword in target_keywords):
            target_cols.append(col)
            print(f"[TARGET] {col}")
            if df[col].dtype in ['object', 'category']:
                print(f"  Values: {df[col].unique()}")
            else:
                print(f"  Value counts: {df[col].value_counts().to_dict()}")
    
    if len(target_cols) == 0:
        print("Tidak ditemukan kolom target eksplisit")
        print("Perlu membuat label retensi berdasarkan logika bisnis")
    
    # 11. Sample Data untuk Analisis
    print("\n" + "=" * 80)
    print("11. SAMPLE DATA (Random 3 rows)")
    print("=" * 80)
    print(df.sample(min(3, len(df))))
    
    # 12. Export Summary
    print("\n" + "=" * 80)
    print("12. EKSPOR SUMMARY")
    print("=" * 80)
    
    summary = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'columns': list(df.columns),
        'numeric_columns': list(numeric_cols),
        'categorical_columns': list(categorical_cols),
        'missing_values': df.isnull().sum().to_dict(),
        'potential_features': potential_features,
        'target_columns': target_cols
    }
    
    import json
    with open('dataset_analysis.json', 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False, default=str)
    
    print("Summary disimpan ke: dataset_analysis.json")
    
    return df, summary

if __name__ == '__main__':
    dataset_path = 'dataset/E Commerce Dataset.xlsx'
    
    if not os.path.exists(dataset_path):
        print(f"Error: File {dataset_path} tidak ditemukan!")
    else:
        df, summary = analyze_dataset(dataset_path)
        print("\n" + "=" * 80)
        print("ANALISIS SELESAI!")
        print("=" * 80)

