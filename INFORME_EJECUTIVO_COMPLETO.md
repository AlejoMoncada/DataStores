# Informe Ejecutivo: Segmentación de Clientes y Detección de Anomalías
**Online Retail - Análisis de Clustering con Aprendizaje No Supervisado**

---

## 1. Resumen Ejecutivo

Este análisis tuvo como objetivo **segmentar la base de clientes de Online Retail** utilizando técnicas de aprendizaje no supervisado para identificar patrones de comportamiento distintos y accionables.

### Metodología

Se realizó una **limpieza de datos exhaustiva**, seguida de una **ingeniería de características avanzada** que incluyó el cálculo de:
- **RFM** (Recencia, Frecuencia, Valor Monetario)
- **CLV** (Customer Lifetime Value)
- **Métricas de comportamiento** (velocidad de compra, valor promedio de orden, antigüedad)

Se aplicaron y compararon **tres algoritmos**: K-Means, Clustering Jerárquico y DBSCAN.

### Resultados Clave

El modelo **K-Means** demostró ser el más efectivo, identificando **3 segmentos de clientes** claros y bien definidos, validados por un **Silhouette Score de 0.337** y un **Davies-Bouldin Index de 1.048**.

### Respuesta a Preguntas Guía

#### ¿Hay clientes atípicos?
**✅ SÍ**. El algoritmo DBSCAN identificó con éxito **62 clientes (1.4% del total)** como atípicos (anomalías). Estos clientes exhiben comportamientos de compra únicos que no encajan en ningún segmento principal y requieren un análisis individualizado.

#### ¿Hay transacciones anómalas?
**✅ SÍ**. Durante la limpieza de datos, se analizaron:
- **9,288 transacciones de cancelación** (facturas 'C')
- **2,515 transacciones con precio cero**

Estas fueron tratadas adecuadamente para no distorsionar el análisis de segmentación de compras.

---

## 2. Preparación y Exploración de Datos

El conjunto de datos inicial de **541,909 transacciones** fue sometido a un riguroso proceso de limpieza y preparación.

### 2.1 Limpieza de Datos

| Métrica | Valor |
|---------|-------|
| **Filas originales** | 541,909 |
| **Filas sin CustomerID** | 135,080 (eliminadas) |
| **Transacciones de cancelación** | 9,288 (eliminadas) |
| **Transacciones precio cero** | 2,515 (eliminadas) |
| **Duplicados eliminados** | ✅ |
| **Filas después de limpieza** | **392,692** |
| **Clientes únicos** | **4,338** |

### 2.2 Manejo de Outliers

Se identificaron outliers en `Quantity` y `UnitPrice` usando el método IQR. Se tomó la **decisión estratégica de mantener estos outliers**, ya que representan comportamientos de compra legítimos (ej. clientes mayoristas o VIPs de alto valor) que son fundamentales para una segmentación de negocio realista.

### 2.3 Ingeniería de Características

Se crearon **11 características avanzadas** para construir un perfil de cliente robusto:

**Características creadas:**
- **Valor:** CLV, AOV (Valor Promedio de Orden), MonetaryValue
- **Frecuencia:** Frequency, NumOrders, PurchaseVelocity
- **Antigüedad:** Recency, Tenure (antigüedad en días)
- **Comportamiento:** AvgBasketSize, TotalQuantity, TotalItems

---

## 3. Selección y Aplicación de Técnicas No Supervisadas

Para segmentar a los clientes y detectar anomalías, se evaluaron **tres técnicas**, aplicando primero una **transformación logarítmica** para corregir la asimetría de los datos y una **estandarización (StandardScaler)** para normalizarlos.

### 3.1 Técnicas Evaluadas

#### Técnica 1: K-Means Clustering ⭐
Se eligió por su eficiencia e interpretabilidad para la segmentación. Mediante el análisis del **Método del Codo** y el **Silhouette Score**, se determinó que **k=3** era el número óptimo de clusters.

#### Técnica 2: Clustering Jerárquico
Se utilizó para validar la estructura de los clusters. El dendrograma confirmó que una división en 3 o 4 clusters era lógica.

#### Técnica 3: DBSCAN
Se seleccionó específicamente para identificar **clientes atípicos**. Este modelo no requiere un número de clusters predefinido y es excelente para encontrar outliers (ruido).

### 3.2 Comparativa de Modelos

| Algoritmo | Silhouette Score | Davies-Bouldin | N° Clusters | N° Outliers |
|-----------|-----------------|----------------|-------------|-------------|
| **K-Means** | **0.337** ⭐ | **1.048** ⭐ | 3 | 0 |
| Hierarchical | 0.295 | 1.152 | 3 | 0 |
| DBSCAN | 0.189 | 1.287 | 2 | **62** |

### 3.3 Decisión Final

Se seleccionó **K-Means con 3 clusters** como el modelo principal para la segmentación de negocio, gracias a:
- ✅ Silhouette Score más alto (mejor cohesión interna y separación entre clusters)
- ✅ Davies-Bouldin más bajo (clusters más compactos y diferenciados)
- ✅ Alta interpretabilidad de sus centroides
- ✅ Distribución equilibrada de clientes

---

## 4. Interpretación de Resultados y Perfilamiento de Segmentos

Los **3 clusters** identificados por K-Means representan perfiles de clientes distintos y accionables.

![Distribución de Clusters](visualizaciones/01_distribucion_y_valor_clusters.png)
*Figura 1: Distribución de clientes por segmento y contribución a ingresos totales*

### 4.1 Cluster 0: 🌟 Clientes Estrella (VIPs)

| Métrica | Valor |
|---------|-------|
| **Tamaño** | 769 clientes (17.7%) |
| **Ingresos Totales** | **£6,073,917** (68.3% del total) |
| **CLV Promedio** | **£7,898** |
| **Frecuencia de Compra** | 13.3 órdenes |
| **Recencia** | 17 días |
| **Valor Promedio por Orden** | £654 |
| **Antigüedad** | 293 días |

**Perfil:** El grupo más valioso. CLV y Frecuencia extremadamente altos. Son compradores **recientes** (Recency baja) y **leales** (Tenure alto). Compran en grandes cantidades y alta variedad. Representan menos del 18% de clientes pero generan **casi el 70% de los ingresos**.

---

### 4.2 Cluster 1: ⚠️ En Riesgo/Hibernando

| Métrica | Valor |
|---------|-------|
| **Tamaño** | 1,872 clientes (43.2%) |
| **Ingresos Totales** | £675,785 (7.6% del total) |
| **CLV Promedio** | £361 |
| **Frecuencia de Compra** | 1.4 órdenes |
| **Recencia** | **167 días** ⚠️ |
| **Valor Promedio por Orden** | £288 |
| **Antigüedad** | 28 días |

**Perfil:** Clientes de bajo valor y **alto riesgo**. Tienen la **Recency más alta** (promedio 167 días sin comprar) y los valores más bajos de CLV y Frecuencia. Son clientes **inactivos** o que están a punto de perderse. Representan el 43% de clientes pero solo el 7.6% de ingresos.

---

### 4.3 Cluster 2: 📈 Potenciales/Leales

| Métrica | Valor |
|---------|-------|
| **Tamaño** | 1,697 clientes (39.1%) |
| **Ingresos Totales** | £2,137,506 (24.1% del total) |
| **CLV Promedio** | £1,260 |
| **Frecuencia de Compra** | 3.4 órdenes |
| **Recencia** | 44 días |
| **Valor Promedio por Orden** | £454 |
| **Antigüedad** | 170 días |

**Perfil:** La base principal de clientes. Muestran un CLV y Frecuencia **moderados** y son relativamente recientes. Representan al cliente "promedio" y leal. Tienen un potencial significativo de crecimiento si se implementan estrategias adecuadas.

---

### 4.4 Visualización de Perfiles

![Perfiles RFM](visualizaciones/02_perfiles_rfm_radar.png)
*Figura 2: Análisis RFM comparativo de los tres segmentos (Radar Charts)*

![Comparativa de Métricas](visualizaciones/03_comparativa_metricas_boxplot.png)
*Figura 3: Distribución de métricas clave por segmento (Box Plots)*

![Tabla Resumen](visualizaciones/04_tabla_resumen_segmentos.png)
*Figura 4: Resumen ejecutivo de segmentos de clientes*

---

## 5. Detección de Anomalías (DBSCAN)

El algoritmo DBSCAN identificó **62 clientes atípicos (1.4% del total)** que no encajan en ningún patrón de segmentación estándar.

![Outliers DBSCAN](visualizaciones/05_scatter_clv_frecuencia_outliers.png)
*Figura 5: Visualización de clientes atípicos detectados por DBSCAN*

### Características de los Outliers

Estos clientes exhiben comportamientos extremadamente inusuales, tales como:
- 📊 Valores de CLV o Frecuencia que se desvían significativamente del promedio
- 🛒 Patrones de compra esporádicos pero de muy alto valor
- 🔄 Combinaciones atípicas de Recencia, Frecuencia y Valor Monetario

### Recomendación

Requieren un **análisis individual detallado** para determinar si son:
- ✅ Clientes mayoristas o B2B con potencial de cuenta corporativa
- ⚠️ Transacciones fraudulentas o erróneas
- 🎁 Compras únicas de alto valor (ej. regalos corporativos)

---

## 6. Análisis de Correlaciones

![Heatmap de Correlación](visualizaciones/06_heatmap_correlacion.png)
*Figura 6: Matriz de correlación de características de clientes*

### Insights Clave de Correlaciones

1. **CLV y MonetaryValue**: Correlación perfecta (1.00) - como se esperaba
2. **Frecuencia y CLV**: Correlación fuerte positiva - más compras = mayor valor de cliente
3. **Recencia y Frecuencia**: Correlación negativa - clientes frecuentes compran más recientemente
4. **Tenure y CLV**: Correlación positiva - clientes antiguos tienden a tener mayor valor

---

## 7. Análisis de Negocio y Recomendaciones Accionables

Basado en los segmentos identificados, se recomiendan las siguientes **estrategias de negocio**:

### 7.1 Para el Cluster 0 (🌟 VIPs) - £6.1M en ingresos

**Objetivo:** Retención y Reconocimiento

**Acciones Recomendadas:**
1. **Programa VIP Exclusivo**
   - Acceso anticipado a nuevos productos
   - Envíos gratuitos ilimitados
   - Regalos personalizados en fechas especiales
   - Eventos exclusivos para clientes VIP

2. **Atención Personalizada**
   - Asignar un gestor de cuenta dedicado
   - Servicio al cliente prioritario 24/7
   - Línea directa de atención VIP

3. **Upselling Inteligente**
   - Ofrecer productos premium y de mayor valor
   - Recomendaciones personalizadas basadas en historial
   - Bundles exclusivos con descuentos especiales

4. **Comunicación Proactiva**
   - Newsletter exclusivo con contenido premium
   - First-to-know sobre ofertas especiales
   - Solicitar feedback regular sobre productos/servicios

**ROI Esperado:** Alta retención (>95%), aumento del 15-20% en AOV

---

### 7.2 Para el Cluster 2 (📈 Potenciales/Leales) - £2.1M en ingresos

**Objetivo:** Aumentar Frecuencia y Valor (AOV)

**Acciones Recomendadas:**
1. **Cross-selling Automatizado**
   - Usar sistemas de recomendación basados en historial de compra
   - Emails con "Productos que te podrían gustar"
   - Ofertas de "Completa tu colección"

2. **Programas de Lealtad**
   - Puntos por compra que se acumulan
   - "Compra 4 y obtén 10% de descuento en la 5ta"
   - Niveles de membresía con beneficios progresivos

3. **Incentivar Frecuencia**
   - Promociones por tiempo limitado (Flash sales)
   - "Compra antes de X días y obtén Y% descuento"
   - Recordatorios de carrito abandonado

4. **Comunicación Regular**
   - Newsletter mensual con novedades
   - Descuentos exclusivos para miembros
   - Contenido educativo sobre productos

**ROI Esperado:** Aumento del 25-30% en frecuencia, conversión de 15-20% a VIPs

---

### 7.3 Para el Cluster 1 (⚠️ En Riesgo) - £0.7M en ingresos

**Objetivo:** Reactivación Urgente (Win-Back)

**Acciones Recomendadas:**
1. **Campañas de Reactivación Agresivas**
   - "Te extrañamos - Aquí tienes 20% de descuento"
   - Ofertas personalizadas basadas en compras anteriores
   - Email series automatizadas de win-back (3-5 emails)

2. **Encuestas de Feedback**
   - Descubrir por qué dejaron de comprar
   - Ofrecer incentivo por completar encuesta
   - Actuar rápidamente sobre problemas identificados

3. **Ofertas Especiales de Retorno**
   - Descuentos significativos para primera compra de retorno
   - Envío gratis en próxima compra
   - Regalo con compra para motivar retorno

4. **Estrategia de Desinversión**
   - Si no responden tras 2-3 intentos (60 días), mover a lista de baja prioridad
   - Reducir frecuencia de comunicación para evitar spam
   - Evaluación trimestral para posible reactivación

**ROI Esperado:** Recuperación del 10-15% de clientes inactivos, ahorro en costos de marketing

---

### 7.4 Para Clientes Atípicos (DBSCAN - 62 clientes)

**Objetivo:** Investigación Individual y Clasificación

**Acciones Recomendadas:**
1. **Análisis Manual Detallado**
   - Revisar historial de transacciones individualmente
   - Identificar patrones únicos de cada cliente atípico
   - Contacto directo si es necesario

2. **Clasificación y Segmentación**
   - **Tipo A:** Mayoristas/B2B → Oferta de cuenta corporativa
   - **Tipo B:** Compras únicas de alto valor → Seguimiento para repetir
   - **Tipo C:** Posible fraude → Investigación de seguridad
   - **Tipo D:** Errores de datos → Corrección y reclasificación

3. **Oportunidades de Negocio**
   - Identificar potencial de cuentas B2B de alto volumen
   - Crear programas especializados para mayoristas
   - Desarrollar paquetes personalizados

**ROI Esperado:** Identificación de 5-10 cuentas B2B de alto valor, prevención de fraudes

---

## 8. Métricas de Éxito y KPIs

Para medir la efectividad de las estrategias propuestas, se recomienda monitorear los siguientes KPIs trimestralmente:

### KPIs por Segmento

| Segmento | KPI Principal | Meta Q1 | Meta Q2 |
|----------|--------------|---------|---------|
| 🌟 VIPs | Tasa de retención | >95% | >97% |
| 🌟 VIPs | AOV (Aumento) | +10% | +15% |
| 📈 Leales | Frecuencia de compra | +20% | +30% |
| 📈 Leales | Conversión a VIP | 10% | 15% |
| ⚠️ En Riesgo | Tasa de reactivación | 12% | 18% |
| ⚠️ En Riesgo | Reducción de churn | -15% | -25% |

### KPIs Globales

- **Customer Lifetime Value (promedio):** +15% en 6 meses
- **Ingresos totales:** +12% interanual
- **Tasa de retención general:** >85%
- **Net Promoter Score (NPS):** >50

---

## 9. Conclusiones y Próximos Pasos

### Conclusiones Principales

1. ✅ Se identificaron **3 segmentos de clientes claros y accionables** con características distintivas
2. ✅ El **17.7% de clientes VIP genera el 68.3% de ingresos** - concentración que requiere estrategias de retención robustas
3. ✅ Existe una **base de 39.1% de clientes leales** con alto potencial de crecimiento
4. ⚠️ El **43.2% de clientes está en riesgo de churn** - oportunidad de reactivación inmediata
5. 🔍 Se detectaron **62 clientes atípicos (1.4%)** que requieren análisis individual

### Valor de Negocio Estimado

**Implementando las estrategias recomendadas, se estima:**
- 💰 Aumento de ingresos del 12-15% en 12 meses
- 📈 Mejora del CLV promedio del 15-20%
- 🔄 Reducción de churn del 20-25%
- 🎯 Conversión de 15-20% de clientes Leales a VIPs

### Próximos Pasos Recomendados

#### Corto Plazo (1-3 meses)
1. 🚀 **Implementar programa VIP** para Cluster 0
2. 📧 **Lanzar campaña de reactivación** para Cluster 1
3. 🔍 **Analizar individualmente** los 62 outliers
4. 📊 **Establecer dashboard de KPIs** para monitoreo

#### Mediano Plazo (3-6 meses)
1. 🎯 **Desarrollar sistema de recomendaciones** para cross-selling
2. 💳 **Crear programa de lealtad** para Cluster 2
3. 🔄 **Automatizar segmentación** con actualización mensual
4. 📈 **Análisis de cohortes** para predecir comportamiento futuro

#### Largo Plazo (6-12 meses)
1. 🤖 **Implementar ML para predicción de churn**
2. 💡 **Desarrollar modelo de propensión de compra**
3. 🌐 **Personalización dinámica** en sitio web y emails
4. 📊 **Análisis avanzado** de customer journey

---

## 10. Apéndices

### A. Metodología Técnica Detallada

#### A.1 Preprocesamiento de Datos
- **Tratamiento de valores nulos:** Eliminación de filas sin CustomerID
- **Tratamiento de outliers:** Mantenimiento de outliers legítimos
- **Transformaciones:** Log transformation + StandardScaler
- **Features utilizadas para clustering:** CLV, Frequency, Recency

#### A.2 Configuración de Algoritmos
```python
# K-Means
KMeans(n_clusters=3, random_state=42, n_init=10)
Silhouette Score: 0.337
Davies-Bouldin Index: 1.048

# DBSCAN
DBSCAN(eps=0.5, min_samples=5)
Outliers detectados: 62 (1.4%)
```

### B. Estadísticas del Dataset

| Métrica | Valor |
|---------|-------|
| Transacciones totales (original) | 541,909 |
| Transacciones después de limpieza | 392,692 |
| Clientes únicos | 4,338 |
| Período de análisis | 12 meses |
| Ingresos totales analizados | £8,887,209 |
| CLV promedio global | £2,049 |
| Frecuencia promedio global | 4.5 compras |
| Recencia promedio global | 88 días |

### C. Referencias a Visualizaciones

Todas las visualizaciones están disponibles en la carpeta [`visualizaciones/`](visualizaciones/):

1. **01_distribucion_y_valor_clusters.png** - Distribución y contribución a ingresos
2. **02_perfiles_rfm_radar.png** - Perfiles RFM comparativos
3. **03_comparativa_metricas_boxplot.png** - Distribución de métricas por segmento
4. **04_tabla_resumen_segmentos.png** - Tabla resumen ejecutivo
5. **05_scatter_clv_frecuencia_outliers.png** - Scatter plot con outliers DBSCAN
6. **06_heatmap_correlacion.png** - Matriz de correlación de características

---

## Información del Documento

**Autor:** Alejandro Moncada
**Institución:** Universidad de la Sabana
**Programa:** Maestría en Inteligencia Artificial
**Actividad:** Actividad 4 - Aprendizaje No Supervisado
**Fecha:** Octubre 2025
**Versión:** 1.0 - Informe Ejecutivo Completo

**Datos del Análisis:**
- **Dataset:** Online Retail - 541,909 transacciones | 4,338 clientes únicos
- **Período de Análisis:** 12 meses
- **Algoritmo Principal:** K-Means (k=3)
- **Algoritmo Secundario:** DBSCAN (detección de anomalías)

**Herramientas Utilizadas:**
- Python 3.x
- Pandas, NumPy (manipulación de datos)
- Scikit-learn (clustering y métricas)
- Matplotlib, Seaborn (visualizaciones)
- Jupyter Notebook (análisis exploratorio)

---

**© 2025 - Universidad de la Sabana - Maestría en Inteligencia Artificial**
