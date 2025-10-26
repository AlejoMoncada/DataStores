#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para extraer métricas del notebook LL.ipynb y generar visualizaciones
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json
import sys

# Configuración
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

VIZ_DIR = Path('visualizaciones')
VIZ_DIR.mkdir(exist_ok=True)

print("="*70)
print("EXTRACCIÓN DE MÉTRICAS DESDE EL NOTEBOOK")
print("="*70)

# Cargar dataset original
print("\n📊 Cargando dataset original...")
df = pd.read_excel('data/Online Retail.xlsx', sheet_name='Online Retail')
print(f"✅ Dataset original: {df.shape[0]:,} filas x {df.shape[1]} columnas")

# ============================================================================
# ANÁLISIS DE DATOS Y LIMPIEZA
# ============================================================================

print("\n🧹 Realizando análisis de limpieza...")

# Estadísticas iniciales
total_filas_original = len(df)
filas_sin_customer_id = df['CustomerID'].isna().sum()
transacciones_cancelacion = (df['InvoiceNo'].astype(str).str.startswith('C')).sum()
transacciones_precio_cero = (df['UnitPrice'] == 0).sum()

# Limpiar datos
df_clean = df.copy()
df_clean = df_clean.dropna(subset=['CustomerID'])  # Eliminar filas sin CustomerID
df_clean = df_clean[~df_clean['InvoiceNo'].astype(str).str.startswith('C')]  # Eliminar cancelaciones
df_clean = df_clean[df_clean['UnitPrice'] > 0]  # Eliminar precio cero
df_clean = df_clean[df_clean['Quantity'] > 0]  # Eliminar cantidad negativa
df_clean = df_clean.drop_duplicates()  # Eliminar duplicados

total_filas_limpio = len(df_clean)
clientes_unicos = df_clean['CustomerID'].nunique()

print(f"\n📋 ESTADÍSTICAS DE LIMPIEZA:")
print(f"   • Filas originales: {total_filas_original:,}")
print(f"   • Filas sin CustomerID: {filas_sin_customer_id:,}")
print(f"   • Transacciones de cancelación: {transacciones_cancelacion:,}")
print(f"   • Transacciones con precio cero: {transacciones_precio_cero:,}")
print(f"   • Filas después de limpieza: {total_filas_limpio:,}")
print(f"   • Clientes únicos: {clientes_unicos:,}")

# ============================================================================
# INGENIERÍA DE CARACTERÍSTICAS
# ============================================================================

print("\n⚙️  Creando características de clientes...")

# Convertir InvoiceDate a datetime
df_clean['InvoiceDate'] = pd.to_datetime(df_clean['InvoiceDate'])

# Calcular valores
df_clean['TotalPrice'] = df_clean['Quantity'] * df_clean['UnitPrice']

# Fecha de referencia (última fecha del dataset)
reference_date = df_clean['InvoiceDate'].max() + pd.Timedelta(days=1)

# Crear características RFM a nivel de cliente
customer_features = df_clean.groupby('CustomerID').agg({
    'InvoiceNo': 'nunique',  # Frecuencia (número de facturas únicas)
    'TotalPrice': 'sum',     # Valor Monetario (total gastado)
    'InvoiceDate': ['max', 'min'],  # Para calcular Recencia y Tenure
    'Quantity': 'sum',       # Cantidad total comprada
    'Description': 'count'   # Número de ítems
}).reset_index()

# Renombrar columnas
customer_features.columns = ['CustomerID', 'Frequency', 'MonetaryValue',
                             'LastPurchase', 'FirstPurchase',
                             'TotalQuantity', 'TotalItems']

# Calcular métricas adicionales
customer_features['Recency'] = (reference_date - customer_features['LastPurchase']).dt.days
customer_features['Tenure'] = (customer_features['LastPurchase'] - customer_features['FirstPurchase']).dt.days
customer_features['AOV'] = customer_features['MonetaryValue'] / customer_features['Frequency']  # Average Order Value
customer_features['CLV'] = customer_features['MonetaryValue']  # Simplificado como Monetary Value

print(f"✅ {len(customer_features):,} características de clientes creadas")
print(f"   Columnas: {list(customer_features.columns)}")

# ============================================================================
# CLUSTERING K-MEANS
# ============================================================================

print("\n🎯 Aplicando K-Means Clustering...")

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score

# Seleccionar características para clustering
features_for_clustering = ['CLV', 'Frequency', 'Recency']
X = customer_features[features_for_clustering].copy()

# Log transformation para corregir asimetría
X_log = np.log1p(X)

# Estandarización
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_log)

# K-Means con k=3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
customer_features['KMeans_Cluster'] = kmeans.fit_predict(X_scaled)

# Métricas de evaluación
silhouette_kmeans = silhouette_score(X_scaled, customer_features['KMeans_Cluster'])
davies_bouldin_kmeans = davies_bouldin_score(X_scaled, customer_features['KMeans_Cluster'])

print(f"   ✅ Silhouette Score: {silhouette_kmeans:.3f}")
print(f"   ✅ Davies-Bouldin Index: {davies_bouldin_kmeans:.3f}")

# ============================================================================
# DBSCAN PARA OUTLIERS
# ============================================================================

print("\n🔍 Detectando outliers con DBSCAN...")

from sklearn.cluster import DBSCAN

dbscan = DBSCAN(eps=0.5, min_samples=5)
customer_features['DBSCAN_Cluster'] = dbscan.fit_predict(X_scaled)

outliers_count = (customer_features['DBSCAN_Cluster'] == -1).sum()
outliers_percentage = (outliers_count / len(customer_features)) * 100

print(f"   ✅ Outliers detectados: {outliers_count:,} ({outliers_percentage:.1f}%)")

# ============================================================================
# PERFILES DE CLUSTERS
# ============================================================================

print("\n📊 Calculando perfiles de clusters...")

cluster_profiles = {}
for cluster_id in range(3):
    cluster_data = customer_features[customer_features['KMeans_Cluster'] == cluster_id]

    cluster_profiles[cluster_id] = {
        'tamano': len(cluster_data),
        'porcentaje': (len(cluster_data) / len(customer_features)) * 100,
        'clv_promedio': cluster_data['CLV'].mean(),
        'clv_total': cluster_data['CLV'].sum(),
        'frecuencia_promedio': cluster_data['Frequency'].mean(),
        'recencia_promedio': cluster_data['Recency'].mean(),
        'aov_promedio': cluster_data['AOV'].mean(),
        'tenure_promedio': cluster_data['Tenure'].mean()
    }

# Calcular porcentaje de ingresos
total_clv = sum([cluster_profiles[i]['clv_total'] for i in range(3)])
for cluster_id in range(3):
    cluster_profiles[cluster_id]['porcentaje_ingresos'] = \
        (cluster_profiles[cluster_id]['clv_total'] / total_clv) * 100

# Ordenar clusters por CLV (asignar nombres)
clusters_ordenados = sorted(range(3), key=lambda x: cluster_profiles[x]['clv_promedio'], reverse=True)
cluster_names = {
    clusters_ordenados[0]: '🌟 Clientes Estrella (VIPs)',
    clusters_ordenados[1]: '📈 Potenciales/Leales',
    clusters_ordenados[2]: '⚠️ En Riesgo/Hibernando'
}

# Mostrar perfiles
print("\n" + "="*70)
print("PERFILES DE CLUSTERS")
print("="*70)

for cluster_id in range(3):
    profile = cluster_profiles[cluster_id]
    print(f"\n{cluster_names.get(cluster_id, f'Cluster {cluster_id}')}")
    print(f"   Tamaño: {profile['tamano']:,} clientes ({profile['porcentaje']:.1f}%)")
    print(f"   Ingresos: £{profile['clv_total']:,.0f} ({profile['porcentaje_ingresos']:.1f}%)")
    print(f"   CLV Promedio: £{profile['clv_promedio']:,.2f}")
    print(f"   Frecuencia: {profile['frecuencia_promedio']:.1f} compras")
    print(f"   Recencia: {profile['recencia_promedio']:.0f} días")

# ============================================================================
# GUARDAR MÉTRICAS
# ============================================================================

metricas_completas = {
    'dataset': {
        'filas_originales': int(total_filas_original),
        'filas_limpio': int(total_filas_limpio),
        'clientes_unicos': int(clientes_unicos),
        'filas_sin_customer_id': int(filas_sin_customer_id),
        'transacciones_cancelacion': int(transacciones_cancelacion),
        'transacciones_precio_cero': int(transacciones_precio_cero)
    },
    'clustering': {
        'silhouette_score_kmeans': float(silhouette_kmeans),
        'davies_bouldin_kmeans': float(davies_bouldin_kmeans),
        'n_clusters': 3,
        'outliers_dbscan': int(outliers_count),
        'outliers_porcentaje': float(outliers_percentage)
    },
    'segmentos': {}
}

for cluster_id in range(3):
    profile = cluster_profiles[cluster_id]
    metricas_completas['segmentos'][f'cluster_{cluster_id}'] = {
        'nombre': cluster_names.get(cluster_id, f'Cluster {cluster_id}'),
        'tamano': int(profile['tamano']),
        'porcentaje': float(round(profile['porcentaje'], 1)),
        'clv_promedio': float(round(profile['clv_promedio'], 2)),
        'clv_total': float(round(profile['clv_total'], 2)),
        'porcentaje_ingresos': float(round(profile['porcentaje_ingresos'], 1)),
        'frecuencia_promedio': float(round(profile['frecuencia_promedio'], 1)),
        'recencia_promedio': float(round(profile['recencia_promedio'], 1)),
        'aov_promedio': float(round(profile['aov_promedio'], 2)),
        'tenure_promedio': float(round(profile['tenure_promedio'], 1))
    }

with open('metricas_informe.json', 'w', encoding='utf-8') as f:
    json.dump(metricas_completas, f, indent=2, ensure_ascii=False)

print("\n✅ Métricas guardadas en 'metricas_informe.json'")

# Guardar DataFrames para visualizaciones
customer_features.to_csv('customer_features_temp.csv', index=False)
print("✅ Características guardadas en 'customer_features_temp.csv'")

print("\n" + "="*70)
print("✅ EXTRACCIÓN COMPLETADA")
print("="*70)
