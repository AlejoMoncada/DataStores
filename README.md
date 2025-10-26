# 📊 Proyecto de Segmentación de Clientes - Online Retail

Análisis completo de segmentación de clientes utilizando técnicas de **Machine Learning No Supervisado** (K-Means, Clustering Jerárquico, DBSCAN).

---

## 📁 Estructura del Proyecto

```
Semana 4/
├── 📄 INFORME_EJECUTIVO_COMPLETO.md    # Informe detallado (15+ páginas)
├── 📄 RESUMEN_EJECUTIVO_1_PAGINA.md    # Resumen ejecutivo (1 página)
├── 📓 LL.ipynb                         # Notebook con análisis completo
├── 📊 metricas_informe.json            # Métricas extraídas del análisis
├── 🔢 customer_features_temp.csv       # Características de clientes generadas
├── 🐍 extraer_metricas_notebook.py     # Script de extracción de métricas
├── 🐍 generar_visualizaciones.py       # Script de generación de gráficos
├── 📂 visualizaciones/                 # Carpeta con 6 visualizaciones PNG
│   ├── 01_distribucion_y_valor_clusters.png
│   ├── 02_perfiles_rfm_radar.png
│   ├── 03_comparativa_metricas_boxplot.png
│   ├── 04_tabla_resumen_segmentos.png
│   ├── 05_scatter_clv_frecuencia_outliers.png
│   └── 06_heatmap_correlacion.png
└── 📂 data/
    └── Online Retail.xlsx              # Dataset original
```

---

## 🎯 Resultados Clave

### Dataset
- **541,909** transacciones originales
- **392,692** transacciones después de limpieza
- **4,338** clientes únicos
- **£8.9M** en ingresos totales

### Segmentación (K-Means)
- **3 clusters** identificados
- **Silhouette Score:** 0.337
- **Davies-Bouldin Index:** 1.048

### Segmentos Identificados

| Segmento | Clientes | Ingresos | CLV Promedio |
|----------|----------|----------|--------------|
| 🌟 **VIPs** | 769 (17.7%) | £6.1M (68.3%) | £7,898 |
| 📈 **Leales** | 1,697 (39.1%) | £2.1M (24.1%) | £1,260 |
| ⚠️ **En Riesgo** | 1,872 (43.2%) | £0.7M (7.6%) | £361 |

### Anomalías (DBSCAN)
- **62 clientes atípicos** detectados (1.4%)

---

## 📖 Cómo Usar este Proyecto

### 1. Leer el Informe

**Para ejecutivos/stakeholders:**
- 📄 Comienza con [RESUMEN_EJECUTIVO_1_PAGINA.md](RESUMEN_EJECUTIVO_1_PAGINA.md)
- 📄 Para detalles completos: [INFORME_EJECUTIVO_COMPLETO.md](INFORME_EJECUTIVO_COMPLETO.md)

**Para análisis técnico:**
- 📓 Revisa el notebook [LL.ipynb](LL.ipynb)
- 📊 Examina las métricas en [metricas_informe.json](metricas_informe.json)

### 2. Visualizaciones

Todas las visualizaciones están en la carpeta [`visualizaciones/`](visualizaciones/):

1. **Distribución de clusters** - Tamaño e ingresos por segmento
2. **Perfiles RFM** - Radar charts comparativos
3. **Comparativa de métricas** - Box plots de CLV, Frecuencia, etc.
4. **Tabla resumen** - Resumen ejecutivo visual
5. **Scatter plot con outliers** - Detección de anomalías
6. **Heatmap de correlación** - Relaciones entre características

### 3. Reproducir el Análisis

#### Requisitos
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
```

#### Ejecutar Scripts

**1. Extraer métricas del análisis:**
```bash
python3 extraer_metricas_notebook.py
```

**2. Generar visualizaciones:**
```bash
python3 generar_visualizaciones.py
```

**3. Ejecutar el notebook:**
```bash
jupyter notebook LL.ipynb
```

---

## 🔍 Metodología

### Limpieza de Datos
1. Eliminación de filas sin CustomerID (135,080 filas)
2. Eliminación de transacciones de cancelación (9,288 transacciones)
3. Eliminación de transacciones con precio cero (2,515 transacciones)
4. Eliminación de duplicados

### Ingeniería de Características
- **RFM:** Recency, Frequency, MonetaryValue
- **CLV:** Customer Lifetime Value
- **AOV:** Average Order Value
- **Tenure:** Antigüedad del cliente
- **TotalQuantity, TotalItems:** Métricas de volumen

### Algoritmos Aplicados
1. **K-Means** (seleccionado) - k=3 clusters
2. **Clustering Jerárquico** - validación
3. **DBSCAN** - detección de anomalías

### Transformaciones
- Log transformation (para corregir asimetría)
- StandardScaler (normalización)

---

## 💡 Insights y Recomendaciones

### Insight Principal
El **17.7% de clientes VIP genera el 68.3% de ingresos** → Estrategia de retención crítica

### Acciones Recomendadas

**🌟 VIPs (Prioridad: Retención)**
- Programa VIP exclusivo
- Gestor de cuenta dedicado
- Upselling de productos premium

**📈 Leales (Prioridad: Crecimiento)**
- Programa de lealtad
- Cross-selling automatizado
- Promociones frecuentes

**⚠️ En Riesgo (Prioridad: Reactivación)**
- Campañas win-back con 20% descuento
- Encuestas de feedback
- Ofertas especiales de retorno

### ROI Proyectado (12 meses)
- Aumento de ingresos: **+12-15%**
- Mejora del CLV: **+15-20%**
- Reducción de churn: **-20-25%**

---

## 📊 Visualizaciones de Ejemplo

### Distribución de Clusters
![Distribución](visualizaciones/01_distribucion_y_valor_clusters.png)

### Perfiles RFM
![Perfiles RFM](visualizaciones/02_perfiles_rfm_radar.png)

### Detección de Anomalías
![Outliers](visualizaciones/05_scatter_clv_frecuencia_outliers.png)

---

## 🛠️ Herramientas Utilizadas

- **Python 3.x**
- **Pandas, NumPy** - Manipulación de datos
- **Scikit-learn** - Algoritmos de clustering y métricas
- **Matplotlib, Seaborn** - Visualizaciones
- **Jupyter Notebook** - Análisis exploratorio

---

## 📞 Contacto y Próximos Pasos

### Próximos Pasos Recomendados

#### Corto Plazo (1-3 meses)
1. Implementar programa VIP
2. Lanzar campaña de reactivación
3. Analizar outliers individualmente
4. Establecer dashboard de KPIs

#### Mediano Plazo (3-6 meses)
1. Sistema de recomendaciones
2. Programa de lealtad automático
3. Actualización mensual de segmentación
4. Análisis de cohortes

#### Largo Plazo (6-12 meses)
1. ML para predicción de churn
2. Modelo de propensión de compra
3. Personalización dinámica
4. Customer journey mapping

---

## 📄 Licencia

Este proyecto es un análisis académico/profesional con fines educativos y de demostración de técnicas de Machine Learning aplicadas a segmentación de clientes.

---

**Fecha de Creación:** Octubre 2025
**Versión:** 1.0
**Dataset:** Online Retail (541,909 transacciones)
**Clientes Analizados:** 4,338 únicos
