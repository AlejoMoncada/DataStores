#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para extraer métricas del análisis de clustering y generar informe completo
con visualizaciones profesionales para el reporte ejecutivo.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json

# Configuración de estilo
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

# Crear carpeta para visualizaciones
VIZ_DIR = Path('visualizaciones')
VIZ_DIR.mkdir(exist_ok=True)

print("="*70)
print("GENERADOR DE INFORME EJECUTIVO - SEGMENTACIÓN DE CLIENTES")
print("="*70)

# ============================================================================
# PASO 1: CARGAR DATOS Y EXTRAER MÉTRICAS
# ============================================================================

print("\n📊 PASO 1: Cargando datos del análisis...")

# Cargar dataset limpio
try:
    df = pd.read_csv('Online_Retail_Clean.csv')
    print(f"✅ Dataset cargado: {df.shape}")
except FileNotFoundError:
    print("⚠️  Archivo 'Online_Retail_Clean.csv' no encontrado")
    print("   Intentando cargar el dataset original...")
    df = pd.read_excel('Online Retail.xlsx', sheet_name='Online Retail')
    print(f"✅ Dataset original cargado: {df.shape}")

# Cargar características de clientes
try:
    customer_features = pd.read_csv('customer_features.csv')
    print(f"✅ Características de clientes cargadas: {customer_features.shape}")
except FileNotFoundError:
    print("❌ No se encontró 'customer_features.csv'")
    customer_features = None

# Cargar resultados de clustering
try:
    clustering_results = pd.read_csv('clustering_results.csv')
    print(f"✅ Resultados de clustering cargados: {clustering_results.shape}")
except FileNotFoundError:
    print("❌ No se encontró 'clustering_results.csv'")
    clustering_results = None

# ============================================================================
# PASO 2: EXTRAER MÉTRICAS CLAVE
# ============================================================================

print("\n📈 PASO 2: Extrayendo métricas clave del análisis...")

metricas = {
    'dataset': {},
    'limpieza': {},
    'clustering': {},
    'segmentos': {}
}

# Métricas del dataset
metricas['dataset']['filas_originales'] = len(df)
metricas['dataset']['columnas'] = df.shape[1]

if customer_features is not None:
    metricas['dataset']['clientes_unicos'] = len(customer_features)
    metricas['dataset']['caracteristicas_generadas'] = customer_features.shape[1]

    # Estadísticas de CLV
    metricas['dataset']['clv_promedio'] = customer_features['CLV'].mean()
    metricas['dataset']['clv_mediana'] = customer_features['CLV'].median()
    metricas['dataset']['clv_total'] = customer_features['CLV'].sum()

# Si tenemos resultados de clustering
if clustering_results is not None and 'KMeans_Cluster' in clustering_results.columns:
    cluster_col = 'KMeans_Cluster'

    # Contar clientes por cluster
    cluster_counts = clustering_results[cluster_col].value_counts().sort_index()

    for cluster_id in cluster_counts.index:
        cluster_data = clustering_results[clustering_results[cluster_col] == cluster_id]

        metricas['segmentos'][f'cluster_{cluster_id}'] = {
            'tamano': int(cluster_counts[cluster_id]),
            'porcentaje': round(cluster_counts[cluster_id] / len(clustering_results) * 100, 1),
            'clv_promedio': round(cluster_data['CLV'].mean(), 2) if 'CLV' in cluster_data.columns else 0,
            'clv_total': round(cluster_data['CLV'].sum(), 2) if 'CLV' in cluster_data.columns else 0,
            'frecuencia_promedio': round(cluster_data['Frequency'].mean(), 1) if 'Frequency' in cluster_data.columns else 0,
            'recencia_promedio': round(cluster_data['Recency'].mean(), 1) if 'Recency' in cluster_data.columns else 0
        }

    # Outliers de DBSCAN
    if 'DBSCAN_Cluster' in clustering_results.columns:
        outliers_count = (clustering_results['DBSCAN_Cluster'] == -1).sum()
        metricas['clustering']['outliers_dbscan'] = int(outliers_count)
        metricas['clustering']['outliers_porcentaje'] = round(outliers_count / len(clustering_results) * 100, 1)

# Guardar métricas en JSON
with open('metricas_informe.json', 'w', encoding='utf-8') as f:
    json.dump(metricas, f, indent=2, ensure_ascii=False)

print("\n✅ Métricas extraídas y guardadas en 'metricas_informe.json'")
print("\n📋 RESUMEN DE MÉTRICAS:")
print(json.dumps(metricas, indent=2, ensure_ascii=False))

# ============================================================================
# PASO 3: GENERAR VISUALIZACIONES PROFESIONALES
# ============================================================================

print("\n\n🎨 PASO 3: Generando visualizaciones profesionales...")

# Verificar que tenemos los datos necesarios
if clustering_results is None or customer_features is None:
    print("⚠️  No se pueden generar visualizaciones sin los archivos de clustering")
    print("   Asegúrate de tener 'clustering_results.csv' y 'customer_features.csv'")
else:

    # -------------------------------------------------------------------------
    # VISUALIZACIÓN 1: Distribución de Clusters (Tamaño y % Ingresos)
    # -------------------------------------------------------------------------
    print("\n📊 Generando visualización 1: Distribución de clusters...")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    # Gráfico de pastel - Tamaño de clusters
    sizes = [metricas['segmentos'][f'cluster_{i}']['tamano'] for i in range(3)]
    labels = [f"Cluster {i}\n({metricas['segmentos'][f'cluster_{i}']['porcentaje']}%)" for i in range(3)]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    explode = (0.05, 0.05, 0.05)

    ax1.pie(sizes, explode=explode, labels=labels, colors=colors,
            autopct='%1.1f%%', shadow=True, startangle=90, textprops={'fontsize': 11})
    ax1.set_title('Distribución de Clientes por Segmento', fontsize=14, fontweight='bold', pad=20)

    # Gráfico de barras - Ingresos por cluster
    ingresos = [metricas['segmentos'][f'cluster_{i}']['clv_total'] for i in range(3)]
    cluster_names = [f'Cluster {i}' for i in range(3)]

    bars = ax2.barh(cluster_names, ingresos, color=colors, edgecolor='black', linewidth=1.5)
    ax2.set_xlabel('Ingresos Totales (£)', fontsize=12, fontweight='bold')
    ax2.set_title('Ingresos Totales por Segmento', fontsize=14, fontweight='bold', pad=20)
    ax2.grid(axis='x', alpha=0.3)

    # Añadir valores en las barras
    for bar in bars:
        width = bar.get_width()
        ax2.text(width, bar.get_y() + bar.get_height()/2,
                f'£{width:,.0f}', ha='left', va='center', fontsize=10, fontweight='bold')

    plt.tight_layout()
    plt.savefig(VIZ_DIR / '01_distribucion_clusters.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✅ Guardado: 01_distribucion_clusters.png")

    # -------------------------------------------------------------------------
    # VISUALIZACIÓN 2: Perfiles RFM de los Segmentos (Radar Chart)
    # -------------------------------------------------------------------------
    print("\n📊 Generando visualización 2: Perfiles RFM...")

    from math import pi

    # Preparar datos para radar chart
    categories = ['CLV\nPromedio', 'Frecuencia\nPromedio', 'Recencia\n(invertida)']

    fig = plt.figure(figsize=(16, 6))

    for idx in range(3):
        ax = fig.add_subplot(1, 3, idx + 1, projection='polar')

        cluster_data = metricas['segmentos'][f'cluster_{idx}']

        # Normalizar valores (escala 0-100)
        max_clv = max([metricas['segmentos'][f'cluster_{i}']['clv_promedio'] for i in range(3)])
        max_freq = max([metricas['segmentos'][f'cluster_{i}']['frecuencia_promedio'] for i in range(3)])
        max_rec = max([metricas['segmentos'][f'cluster_{i}']['recencia_promedio'] for i in range(3)])

        values = [
            (cluster_data['clv_promedio'] / max_clv * 100) if max_clv > 0 else 0,
            (cluster_data['frecuencia_promedio'] / max_freq * 100) if max_freq > 0 else 0,
            (100 - (cluster_data['recencia_promedio'] / max_rec * 100)) if max_rec > 0 else 0  # Invertir recencia
        ]
        values += values[:1]  # Cerrar el círculo

        angles = [n / float(len(categories)) * 2 * pi for n in range(len(categories))]
        angles += angles[:1]

        ax.plot(angles, values, 'o-', linewidth=2, color=colors[idx])
        ax.fill(angles, values, alpha=0.25, color=colors[idx])
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, size=9)
        ax.set_ylim(0, 100)
        ax.set_title(f'Cluster {idx}\n({cluster_data["tamano"]} clientes)',
                     fontsize=12, fontweight='bold', pad=20)
        ax.grid(True)

    plt.tight_layout()
    plt.savefig(VIZ_DIR / '02_perfiles_rfm_radar.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✅ Guardado: 02_perfiles_rfm_radar.png")

    # -------------------------------------------------------------------------
    # VISUALIZACIÓN 3: Comparativa de Métricas por Cluster (Box Plots)
    # -------------------------------------------------------------------------
    print("\n📊 Generando visualización 3: Comparativa de métricas...")

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    metrics_to_plot = ['CLV', 'Frequency', 'Recency', 'MonetaryValue']
    titles = ['Customer Lifetime Value (£)', 'Frecuencia de Compra',
              'Recencia (días)', 'Valor Monetario (£)']

    for idx, (metric, title) in enumerate(zip(metrics_to_plot, titles)):
        ax = axes[idx // 2, idx % 2]

        if metric in clustering_results.columns:
            data_by_cluster = [
                clustering_results[clustering_results['KMeans_Cluster'] == i][metric].values
                for i in range(3)
            ]

            bp = ax.boxplot(data_by_cluster, labels=[f'Cluster {i}' for i in range(3)],
                           patch_artist=True, showfliers=False)

            for patch, color in zip(bp['boxes'], colors):
                patch.set_facecolor(color)
                patch.set_alpha(0.6)

            ax.set_title(title, fontsize=12, fontweight='bold', pad=10)
            ax.set_ylabel(title.split('(')[1].replace(')', '') if '(' in title else 'Valor',
                         fontsize=10)
            ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(VIZ_DIR / '03_comparativa_metricas_boxplot.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✅ Guardado: 03_comparativa_metricas_boxplot.png")

    # -------------------------------------------------------------------------
    # VISUALIZACIÓN 4: Tabla Resumen de Segmentos
    # -------------------------------------------------------------------------
    print("\n📊 Generando visualización 4: Tabla resumen...")

    fig, ax = plt.subplots(figsize=(14, 6))
    ax.axis('tight')
    ax.axis('off')

    # Preparar datos de la tabla
    table_data = []
    headers = ['Segmento', 'N° Clientes', '% Total', 'CLV Promedio',
               'Ingresos Totales', 'Frecuencia', 'Recencia (días)']

    cluster_names_detailed = ['🌟 VIPs', '📈 Leales', '⚠️ En Riesgo']

    for idx in range(3):
        cluster_info = metricas['segmentos'][f'cluster_{idx}']
        table_data.append([
            cluster_names_detailed[idx],
            f"{cluster_info['tamano']:,}",
            f"{cluster_info['porcentaje']}%",
            f"£{cluster_info['clv_promedio']:,.0f}",
            f"£{cluster_info['clv_total']:,.0f}",
            f"{cluster_info['frecuencia_promedio']:.1f}",
            f"{cluster_info['recencia_promedio']:.0f}"
        ])

    table = ax.table(cellText=table_data, colLabels=headers,
                     cellLoc='center', loc='center',
                     colColours=['#E8E8E8']*len(headers),
                     cellColours=[[colors[i]]*len(headers) for i in range(3)])

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)

    # Estilo de la tabla
    for i in range(len(headers)):
        table[(0, i)].set_facecolor('#4A4A4A')
        table[(0, i)].set_text_props(weight='bold', color='white')

    for i in range(3):
        for j in range(len(headers)):
            table[(i+1, j)].set_alpha(0.3)
            table[(i+1, j)].set_edgecolor('white')
            table[(i+1, j)].set_linewidth(2)

    plt.title('Resumen de Segmentos de Clientes', fontsize=16, fontweight='bold', pad=20)
    plt.savefig(VIZ_DIR / '04_tabla_resumen_segmentos.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   ✅ Guardado: 04_tabla_resumen_segmentos.png")

    # -------------------------------------------------------------------------
    # VISUALIZACIÓN 5: Outliers DBSCAN (si existen)
    # -------------------------------------------------------------------------
    if 'DBSCAN_Cluster' in clustering_results.columns and 'outliers_dbscan' in metricas['clustering']:
        print("\n📊 Generando visualización 5: Outliers DBSCAN...")

        fig, ax = plt.subplots(figsize=(12, 8))

        # Separar outliers y clientes normales
        is_outlier = clustering_results['DBSCAN_Cluster'] == -1
        normal = clustering_results[~is_outlier]
        outliers = clustering_results[is_outlier]

        # Scatter plot
        ax.scatter(normal['CLV'], normal['Frequency'],
                  c=normal['KMeans_Cluster'], cmap='viridis',
                  alpha=0.5, s=50, label='Clientes normales')

        ax.scatter(outliers['CLV'], outliers['Frequency'],
                  c='red', marker='x', s=100, linewidths=2,
                  label=f'Outliers ({len(outliers)} clientes)')

        ax.set_xlabel('Customer Lifetime Value (£)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Frecuencia de Compra', fontsize=12, fontweight='bold')
        ax.set_title('Detección de Anomalías con DBSCAN', fontsize=14, fontweight='bold', pad=20)
        ax.legend(fontsize=10)
        ax.grid(alpha=0.3)

        plt.tight_layout()
        plt.savefig(VIZ_DIR / '05_outliers_dbscan.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("   ✅ Guardado: 05_outliers_dbscan.png")

print("\n\n" + "="*70)
print("✅ GENERACIÓN COMPLETADA CON ÉXITO")
print("="*70)
print(f"\n📁 Visualizaciones guardadas en: {VIZ_DIR.absolute()}")
print(f"📄 Métricas guardadas en: metricas_informe.json")
print("\n🎉 ¡Listo para completar el informe ejecutivo!")
