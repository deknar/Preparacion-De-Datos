**Proyecto: Preparación de Datos para E-commerce**

Este proyecto implementa flujo de trabajo integral para la obtención, limpieza, transformación y estructuración de datos utilizando **Python**, **NumPy** y **Pandas**. El objetivo final es generar un dataset limpio y confiable, listo para ser utilizado en modelos predictivos y análisis de negocio.

## Situación Inicial

El equipo de analítica de datos de una empresa de e-commerce ha solicitado preparar un conjunto de datos proveniente de múltiples fuentes (archivos CSV, Excel y Web). Los datos originales presentan inconsistencias como valores nulos, duplicados, registros atípicos (outliers) y formatos dispares.

## Objetivos

- **Automatizar** el flujo de trabajo de datos (ETL).
- **Unificar** fuentes de información heterogéneas.
- **Limpiar** y garantizar la calidad de los datos.
- **Estructurar** el dataset final para facilitar el análisis.
- **Documentar** cada paso del proceso técnico.

## Requerimientos Técnicos

Para ejecutar este proyecto, se requiere **Python** y las siguientes librerías:

- **NumPy**: Para generación de datos numéricos y operaciones vectorizadas.
- **Pandas**: Para manipulación, limpieza y estructuración de DataFrames.
- **OpenPyXL**: Para lectura y escritura de archivos Excel.
- **Lxml** o **Html5lib**: Para la extracción de tablas desde páginas web (`read_html`).

Instalación de dependencias:
```bash
pip install numpy pandas openpyxl lxml
```

## Estructura del Proyecto

El código principal se encuentra en `Preparación de datos.py` y sigue la estructura de 6 lecciones progresivas:

### 1. Lección 1: Generación con NumPy
- Se crean datos ficticios de 500 clientes (IDs, edades, montos, categorías).
- Se introducen valores nulos intencionalmente para posterior limpieza.
- Se guardan los datos crudos en formato `.npy`.

### 2. Lección 2: Exploración con Pandas
- Carga de datos desde NumPy a un DataFrame.
- Análisis exploratorio inicial (estadísticas descriptivas, tipos de datos).
- Exportación a CSV preliminar.

### 3. Lección 3: Obtención de Datos
- **Integración de fuentes:**
  - CSV generado en la etapa anterior.
  - Archivo Excel (`clientes_ecommerce.xlsx`) con datos complementarios.
  - Datos Web (Wikipedia) para enriquecer información geográfica (Regiones de Chile).
- Unificación en un solo DataFrame consolidado.

### 4. Lección 4: Limpieza de Datos
- **Manejo de Nulos:** Imputación de edades faltantes utilizando la mediana.
- **Outliers:** Detección de montos atípicos usando el Rango Intercuartil (IQR) y etiquetado (sin eliminar registros valiosos).
- Eliminación de columnas redundantes o innecesarias.

### 5. Lección 5: Data Wrangling
- Eliminación de registros duplicados.
- Conversión de tipos de datos (optimizando memoria).
- **Ingeniería de Características:**
  - Creación de `ticket_promedio`, `segmento_edad`, `nivel_actividad`.
  - Clasificación de clientes (Bronce, Plata, Oro, Diamante).
  - Normalización de montos.

### 6. Lección 6: Agrupamiento y Exportación
- **Agregaciones:** Métricas resúmes por ciudad y categoría.
- **Pivot Tables:** Análisis cruzado de montos por zona.
- **Melt:** Reestructuración de datos para formatos largos.
- **Exportación Final:**
  - `dataset_final_ecommerce.csv`: Dataset completo procesado.
  - `resumen_analisis.xlsx`: Reporte con múltiples hojas (Métricas, Pivotes).

## Ejecución

1. Asegúrate de que la carpeta `archivos csv/` exista en el directorio del script y contenga el archivo de entrada `clientes_ecommerce.xlsx` (si aplica).
2. Ejecuta el script:
   ```bash
   python "Preparación de datos.py"
   ```
3. Revisa la consola para ver el reporte de ejecución paso a paso.
4. Los archivos resultantes se guardarán en la carpeta `archivos csv/`.

---
