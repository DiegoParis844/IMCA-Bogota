# Diseño multivariado de un índice de calidad del aire para la ciudad de Bogotá

Este repositorio contiene el código fuente, la base de datos preprocesada y las visualizaciones generadas para el análisis de la calidad del aire en la Red de Monitoreo de Calidad del Aire de Bogotá (RMCAB).

**Autor:** Diego Mauricio Moreno París  
**Año:** 2026  

## Descripción
El proyecto propone un índice sintético de calidad del aire (IMCA) utilizando técnicas de estadística multivariada para superar las limitaciones de los indicadores normativos tradicionales, aislando la señal de emisión antropogénica de la dispersión meteorológica.

## Metodología General
El procesamiento de las señales temporales y la extracción de componentes se realizó integrando R y Python bajo la siguientes estructura:
1. **Preprocesamiento y Limpieza:** Limpieza de la base de datos de la RMCAB del periodo Enero de 2023 a Mayo de 2024 y análisis descriptivo horario de las variables.
2. **Limpieza Espectral:** Aplicación de transformada de Fourier con ventana de Hanning para el suavizado de la señal, reducción de ruido y determinación de periodo.
3. **Imputación de Datos:** Reemplazo basado en similitud de motivos utilizando el algoritmo STUMPY (Python), preservando la estructura de la serie temporal.
4. **Análisis Multivariado:** Implementación de Análisis Factorial Múltiple (AFM) mediante `FactoMineR` (R), aislando la carga de fuentes móviles en la primera dimensión y proyectando la meteorología de forma ortogonal.
5. **Zonificación Espacial:** Agrupamiento jerárquico de Ward para clasificar las estaciones de monitoreo en macro-zonas de comportamiento (emisión, transición y acumulación).

## Estructura del Repositorio
* `src/`: Scripts de R y Python con el preprocesamiento, imputación, análisis multivariado y cálculo del índice.
* `data/`: Conjuntos de datos limpios (la columna de fechas se encuentra estandarizada bajo el nombre `date`).
* `plots/`: Salidas gráficas del proyecto (Heatmaps, círculos de correlaciones, boxplots).
* `docs/`: Tablas resumen y anexos del documento principal.

## Requisitos Base
* R (versión 4.x o superior) con librerías: `FactoMineR`, `ggplot2`, `dplyr`, `lubridate`, `tidyr`.
* Python (versión 3.x) con librerías: `stumpy`, `pandas`, `numpy`.