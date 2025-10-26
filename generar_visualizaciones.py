#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de visualizaciones profesionales para el informe ejecutivo
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json
from math import pi

# Configuración de estilo profesional
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")
plt.rcParams['figure.dpi'] = 100
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 11
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10
plt.rcParams['legend.fontsize'] = 10
plt.rcParams['figure.titlesize'] = 16

VIZ_DIR = Path('visualizaciones')
VIZ_DIR.mkdir(exist_ok=True)

print("="*70)
print("GENERADOR DE VISUALIZACIONES PROFESIONALES")
print("="*70)

# Cargar métricas
with open('metricas_informe.json', 'r', encoding='utf-8') as f:
    metricas = json.load(f)

# Cargar customer features
customer_features = pd.read_csv('customer_features_temp.csv')

print(f"\n✅ Métricas cargadas: {len(metricas['segmentos'])} clusters")
print(f"✅ Customer features cargados: {len(customer_features):,} clientes")

# Colores corporativos
colors = ['#FF6B6B', '#4ECDC4', '#95E1D3']
cluster_names = ['🌟 VIPs', '📈 Leales', '⚠️ En Riesgo']

# =============================================================================
# VISUALIZACIÓN 1: Distribución de Clusters - Tamaño e Ingresos
# =============================================================================

print("\n📊 [1/6] Generando: Distribución de clusters...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle('Segmentación de Clientes - Distribución y Valor', fontsize=18, fontweight='bold', y=1.02)

# Gráfico de pastel - Distribución de clientes
sizes = [metricas['segmentos'][f'cluster_{i}']['tamano'] for i in range(3)]
labels = [f"{cluster_names[i]}\n{metricas['segmentos'][f'cluster_{i}']['porcentaje']}%"
          for i in range(3)]
explode = (0.05, 0, 0)

wedges, texts, autotexts = ax1.pie(sizes, labels=labels, autopct='%1.0f%%',
                                     colors=colors, explode=explode,
                                     shadow=True, startangle=90,
                                     textprops={'fontsize': 11, 'weight': 'bold'})

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(12)

ax1.set_title('Distribución de Clientes por Segmento', fontsize=14, fontweight='bold', pad=15)

# Gráfico de barras horizontales - Ingresos totales
ingresos = [metricas['segmentos'][f'cluster_{i}']['clv_total'] for i in range(3)]
ingresos_pct = [metricas['segmentos'][f'cluster_{i}']['porcentaje_ingresos'] for i in range(3)]

y_pos = np.arange(len(cluster_names))
bars = ax2.barh(y_pos, ingresos, color=colors, edgecolor='black', linewidth=1.5, height=0.6)

ax2.set_yticks(y_pos)
ax2.set_yticklabels(cluster_names, fontsize=12)
ax2.set_xlabel('Ingresos Totales (£)', fontsize=12, fontweight='bold')
ax2.set_title('Contribución a Ingresos por Segmento', fontsize=14, fontweight='bold', pad=15)
ax2.grid(axis='x', alpha=0.3, linestyle='--')

# Añadir etiquetas en las barras
for i, (bar, pct) in enumerate(zip(bars, ingresos_pct)):
    width = bar.get_width()
    ax2.text(width * 0.5, bar.get_y() + bar.get_height()/2,
            f'£{width:,.0f}\n({pct:.1f}%)',
            ha='center', va='center', fontsize=11, fontweight='bold', color='white')

plt.tight_layout()
plt.savefig(VIZ_DIR / '01_distribucion_y_valor_clusters.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ Guardado: 01_distribucion_y_valor_clusters.png")

# =============================================================================
# VISUALIZACIÓN 2: Perfiles RFM - Radar Charts
# =============================================================================

print("\n📊 [2/6] Generando: Perfiles RFM (Radar Charts)...")

fig = plt.figure(figsize=(18, 6))
fig.suptitle('Perfiles de Segmentos - Análisis RFM', fontsize=18, fontweight='bold', y=1.00)

categories = ['CLV Promedio', 'Frecuencia', 'Recencia\n(invertida)', 'AOV', 'Tenure']
N = len(categories)

# Calcular valores máximos para normalización
max_vals = {
    'clv': max([metricas['segmentos'][f'cluster_{i}']['clv_promedio'] for i in range(3)]),
    'freq': max([metricas['segmentos'][f'cluster_{i}']['frecuencia_promedio'] for i in range(3)]),
    'rec': max([metricas['segmentos'][f'cluster_{i}']['recencia_promedio'] for i in range(3)]),
    'aov': max([metricas['segmentos'][f'cluster_{i}']['aov_promedio'] for i in range(3)]),
    'tenure': max([metricas['segmentos'][f'cluster_{i}']['tenure_promedio'] for i in range(3)])
}

for idx in range(3):
    ax = fig.add_subplot(1, 3, idx + 1, projection='polar')

    cluster_data = metricas['segmentos'][f'cluster_{idx}']

    # Normalizar valores a escala 0-100
    values = [
        (cluster_data['clv_promedio'] / max_vals['clv'] * 100) if max_vals['clv'] > 0 else 0,
        (cluster_data['frecuencia_promedio'] / max_vals['freq'] * 100) if max_vals['freq'] > 0 else 0,
        (100 - (cluster_data['recencia_promedio'] / max_vals['rec'] * 100)) if max_vals['rec'] > 0 else 0,
        (cluster_data['aov_promedio'] / max_vals['aov'] * 100) if max_vals['aov'] > 0 else 0,
        (cluster_data['tenure_promedio'] / max_vals['tenure'] * 100) if max_vals['tenure'] > 0 else 0
    ]
    values += values[:1]

    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]

    ax.plot(angles, values, 'o-', linewidth=3, color=colors[idx], label=cluster_names[idx])
    ax.fill(angles, values, alpha=0.35, color=colors[idx])
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, size=9)
    ax.set_ylim(0, 100)
    ax.set_yticks([25, 50, 75, 100])
    ax.set_yticklabels(['25', '50', '75', '100'], size=8)
    ax.set_title(f'{cluster_names[idx]}\n{cluster_data["tamano"]:,} clientes',
                 fontsize=13, fontweight='bold', pad=20)
    ax.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig(VIZ_DIR / '02_perfiles_rfm_radar.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ Guardado: 02_perfiles_rfm_radar.png")

# =============================================================================
# VISUALIZACIÓN 3: Comparativa de Métricas - Box Plots
# =============================================================================

print("\n📊 [3/6] Generando: Comparativa de métricas (Box Plots)...")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Análisis Detallado de Métricas por Segmento', fontsize=18, fontweight='bold')

metrics_info = [
    ('CLV', 'Customer Lifetime Value (£)', True),
    ('Frequency', 'Frecuencia de Compra', False),
    ('Recency', 'Recencia (días desde última compra)', False),
    ('AOV', 'Valor Promedio por Orden (£)', True),
    ('Tenure', 'Antigüedad del Cliente (días)', False),
    ('MonetaryValue', 'Valor Monetario Total (£)', True)
]

for idx, (metric, title, is_currency) in enumerate(metrics_info):
    ax = axes[idx // 3, idx % 3]

    if metric in customer_features.columns:
        data_by_cluster = [
            customer_features[customer_features['KMeans_Cluster'] == i][metric].values
            for i in range(3)
        ]

        bp = ax.boxplot(data_by_cluster, labels=cluster_names,
                       patch_artist=True, showfliers=False,
                       medianprops=dict(color='red', linewidth=2),
                       whiskerprops=dict(linewidth=1.5),
                       capprops=dict(linewidth=1.5))

        for patch, color in zip(bp['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)

        ax.set_title(title, fontsize=12, fontweight='bold', pad=10)
        if is_currency:
            ax.set_ylabel('£ (Libras)', fontsize=10)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_xticklabels(cluster_names, rotation=15, ha='right')

plt.tight_layout()
plt.savefig(VIZ_DIR / '03_comparativa_metricas_boxplot.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ Guardado: 03_comparativa_metricas_boxplot.png")

# =============================================================================
# VISUALIZACIÓN 4: Tabla Resumen de Segmentos
# =============================================================================

print("\n📊 [4/6] Generando: Tabla resumen de segmentos...")

fig, ax = plt.subplots(figsize=(16, 5))
ax.axis('tight')
ax.axis('off')

# Preparar datos de la tabla
headers = ['Segmento', 'N° Clientes', '% Clientes', 'Ingresos Totales',
           '% Ingresos', 'CLV Promedio', 'Frecuencia', 'Recencia (días)']

table_data = []
for idx in range(3):
    cluster_info = metricas['segmentos'][f'cluster_{idx}']
    table_data.append([
        cluster_names[idx],
        f"{cluster_info['tamano']:,}",
        f"{cluster_info['porcentaje']}%",
        f"£{cluster_info['clv_total']:,.0f}",
        f"{cluster_info['porcentaje_ingresos']:.1f}%",
        f"£{cluster_info['clv_promedio']:,.0f}",
        f"{cluster_info['frecuencia_promedio']:.1f}",
        f"{cluster_info['recencia_promedio']:.0f}"
    ])

table = ax.table(cellText=table_data, colLabels=headers,
                 cellLoc='center', loc='center',
                 colColours=['#f0f0f0']*len(headers))

table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 3)

# Estilo de encabezados
for i in range(len(headers)):
    table[(0, i)].set_facecolor('#2C3E50')
    table[(0, i)].set_text_props(weight='bold', color='white', size=11)
    table[(0, i)].set_height(0.08)

# Estilo de filas
for i in range(3):
    for j in range(len(headers)):
        cell = table[(i+1, j)]
        cell.set_facecolor(colors[i])
        cell.set_alpha(0.4)
        cell.set_edgecolor('white')
        cell.set_linewidth(2)
        cell.set_height(0.08)
        if j == 0:  # Nombre del segmento en negrita
            cell.set_text_props(weight='bold', size=12)

plt.title('Resumen Ejecutivo de Segmentos de Clientes', fontsize=16, fontweight='bold', pad=20)
plt.savefig(VIZ_DIR / '04_tabla_resumen_segmentos.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   ✅ Guardado: 04_tabla_resumen_segmentos.png")

# =============================================================================
# VISUALIZACIÓN 5: Scatter Plot CLV vs Frecuencia + Outliers
# =============================================================================

print("\n📊 [5/6] Generando: Scatter plot con outliers...")

fig, ax = plt.subplots(figsize=(14, 9))

# Separar outliers y clientes normales
is_outlier = customer_features['DBSCAN_Cluster'] == -1
normal = customer_features[~is_outlier]
outliers_df = customer_features[is_outlier]

# Scatter plot de clientes normales
for cluster_id in range(3):
    cluster_data = normal[normal['KMeans_Cluster'] == cluster_id]
    ax.scatter(cluster_data['CLV'], cluster_data['Frequency'],
              c=colors[cluster_id], alpha=0.6, s=80, edgecolors='black',
              linewidth=0.5, label=cluster_names[cluster_id])

# Scatter plot de outliers
if len(outliers_df) > 0:
    ax.scatter(outliers_df['CLV'], outliers_df['Frequency'],
              c='red', marker='x', s=150, linewidths=2.5,
              label=f'Outliers ({len(outliers_df)} clientes)', zorder=10)

ax.set_xlabel('Customer Lifetime Value (£)', fontsize=13, fontweight='bold')
ax.set_ylabel('Frecuencia de Compra', fontsize=13, fontweight='bold')
ax.set_title('Segmentación de Clientes: CLV vs Frecuencia\n(Detección de Anomalías con DBSCAN)',
             fontsize=16, fontweight='bold', pad=20)
ax.legend(fontsize=11, loc='upper right', framealpha=0.9, edgecolor='black')
ax.grid(True, alpha=0.3, linestyle='--')

# Añadir anotación con estadísticas
stats_text = f"Total Clientes: {len(customer_features):,}\nOutliers: {len(outliers_df):,} ({len(outliers_df)/len(customer_features)*100:.1f}%)"
ax.text(0.02, 0.98, stats_text, transform=ax.transAxes,
        fontsize=10, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig(VIZ_DIR / '05_scatter_clv_frecuencia_outliers.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ Guardado: 05_scatter_clv_frecuencia_outliers.png")

# =============================================================================
# VISUALIZACIÓN 6: Heatmap de Correlación de Métricas
# =============================================================================

print("\n📊 [6/6] Generando: Heatmap de correlación...")

fig, ax = plt.subplots(figsize=(12, 10))

# Seleccionar métricas numéricas
numeric_cols = ['CLV', 'Frequency', 'Recency', 'AOV', 'Tenure', 'MonetaryValue', 'TotalQuantity']
correlation_matrix = customer_features[numeric_cols].corr()

# Heatmap
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm',
            center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
            annot_kws={'size': 10}, ax=ax)

ax.set_title('Matriz de Correlación de Características de Clientes',
             fontsize=16, fontweight='bold', pad=20)
ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
ax.set_yticklabels(ax.get_yticklabels(), rotation=0)

plt.tight_layout()
plt.savefig(VIZ_DIR / '06_heatmap_correlacion.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ Guardado: 06_heatmap_correlacion.png")

# =============================================================================
# RESUMEN
# =============================================================================

print("\n" + "="*70)
print("✅ VISUALIZACIONES COMPLETADAS CON ÉXITO")
print("="*70)
print(f"\n📁 Ubicación: {VIZ_DIR.absolute()}/")
print("\n📊 Visualizaciones generadas:")
print("   1. 01_distribucion_y_valor_clusters.png")
print("   2. 02_perfiles_rfm_radar.png")
print("   3. 03_comparativa_metricas_boxplot.png")
print("   4. 04_tabla_resumen_segmentos.png")
print("   5. 05_scatter_clv_frecuencia_outliers.png")
print("   6. 06_heatmap_correlacion.png")
print("\n🎉 ¡Listo para incluir en el informe!")
