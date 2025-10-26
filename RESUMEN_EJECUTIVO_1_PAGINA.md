# Resumen Ejecutivo - Segmentación de Clientes Online Retail

## 🎯 Objetivo y Resultados

Segmentar **4,338 clientes únicos** utilizando técnicas de Machine Learning no supervisado para identificar patrones de comportamiento accionables.

**Resultado:** Identificación de **3 segmentos claros** validados por Silhouette Score de 0.337 y detección de **62 clientes atípicos** (1.4%).

---

## 📊 Los 3 Segmentos Identificados

| Segmento | Clientes | % Total | Ingresos | % Ingresos | CLV Promedio | Frecuencia | Recencia |
|----------|----------|---------|----------|------------|--------------|------------|----------|
| 🌟 **VIPs** | 769 | 17.7% | **£6.1M** | **68.3%** | £7,898 | 13.3 | 17 días |
| 📈 **Leales** | 1,697 | 39.1% | £2.1M | 24.1% | £1,260 | 3.4 | 44 días |
| ⚠️ **En Riesgo** | 1,872 | 43.2% | £0.7M | 7.6% | £361 | 1.4 | **167 días** |

---

## 💡 Insights Clave

1. **Concentración de Valor:** El 17.7% de clientes VIP genera el 68.3% de ingresos
2. **Oportunidad de Crecimiento:** 39.1% de clientes leales con alto potencial de conversión a VIP
3. **Riesgo de Churn:** 43.2% de clientes inactivos (167 días promedio sin comprar)
4. **Anomalías Detectadas:** 62 clientes atípicos requieren análisis individual (posibles mayoristas/B2B)

---

## 🎬 Acciones Recomendadas por Segmento

### 🌟 VIPs (£6.1M - Prioridad: RETENCIÓN)
- ✅ Programa VIP exclusivo con beneficios premium
- ✅ Gestor de cuenta dedicado
- ✅ Upselling de productos premium
- **Meta:** Retención >95%, +15% AOV

### 📈 Leales (£2.1M - Prioridad: CRECIMIENTO)
- ✅ Programa de lealtad con puntos acumulables
- ✅ Cross-selling automatizado
- ✅ Promociones por tiempo limitado
- **Meta:** +25% frecuencia, 15% conversión a VIP

### ⚠️ En Riesgo (£0.7M - Prioridad: REACTIVACIÓN)
- ✅ Campañas win-back con descuentos del 20%
- ✅ Encuestas de feedback
- ✅ Ofertas especiales de retorno
- **Meta:** 15% reactivación, -20% churn

---

## 💰 Valor de Negocio Estimado

**Implementando las estrategias recomendadas en 12 meses:**

- 📈 Aumento de ingresos: **+12-15%**
- 💎 Mejora del CLV promedio: **+15-20%**
- 🔄 Reducción de churn: **-20-25%**
- 🎯 Conversión Leales → VIPs: **15-20%**

**ROI Proyectado:** £1.2M - £1.5M en ingresos adicionales anuales

---

## 📋 Próximos Pasos (90 días)

1. **Semana 1-2:** Lanzar programa VIP para los 769 clientes estrella
2. **Semana 3-4:** Iniciar campaña de reactivación para 1,872 clientes en riesgo
3. **Semana 5-6:** Analizar individualmente los 62 outliers (oportunidades B2B)
4. **Semana 7-8:** Implementar sistema de recomendaciones para cross-selling
5. **Mes 3:** Establecer dashboard de KPIs con actualización mensual

---

## 🛠️ Metodología

**Técnicas Aplicadas:**
- K-Means Clustering (seleccionado: k=3, Silhouette=0.337)
- DBSCAN (detección de anomalías: 62 outliers)
- Análisis RFM (Recencia, Frecuencia, Valor Monetario)

**Dataset:**
- 541,909 transacciones → 392,692 después de limpieza
- 4,338 clientes únicos
- Período: 12 meses
- Ingresos totales: £8.9M

---

**Autor:** Alejandro Moncada | **Universidad de la Sabana** | **Maestría en Inteligencia Artificial**

**Actividad:** Actividad 4 - Aprendizaje No Supervisado | **Fecha:** Octubre 2025

**Documento Completo:** [INFORME_EJECUTIVO_COMPLETO.md](INFORME_EJECUTIVO_COMPLETO.md)
