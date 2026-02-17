
# Módulo 3: Obtención y Preparación de Datos

import numpy as np
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)


# LECCIÓN 1: NUMPY

print("\nLECCIÓN 1: NUMPY")

# Semilla para reproducibilidad
np.random.seed(42)
n_clientes = 500

# Generamos los arrays de datos
cliente_ids = np.arange(1, n_clientes + 1)
edades = np.random.randint(18, 70, n_clientes)
total_compras = np.random.randint(0, 50, n_clientes)
montos = np.random.uniform(0, 10000, n_clientes).round(2)

# Categorías y ciudades aleatorias
categorias_opciones = np.array(['Básico', 'Premium', 'VIP'])
categorias = np.random.choice(categorias_opciones, n_clientes, p=[0.6, 0.3, 0.1])

ciudades_opciones = np.array(['Santiago', 'Valparaíso', 'Concepción', 'La Serena', 
                              'Antofagasta', 'Temuco', 'Rancagua', 'Puerto Montt'])
ciudades = np.random.choice(ciudades_opciones, n_clientes)

# Metemos algunos nulos para practicar imputación después
edades_con_nulos = edades.astype(float)
indices_nulos = np.random.choice(n_clientes, size=25, replace=False)
edades_con_nulos[indices_nulos] = np.nan

print(f"Generados {n_clientes} clientes")

# Estadísticas básicas
print(f"\nEstadísticas de montos:")
print(f"  Suma total: ${np.sum(montos):,.2f}")
print(f"  Promedio: ${np.mean(montos):,.2f}")
print(f"  Máximo: ${np.max(montos):,.2f}")
print(f"  Mínimo: ${np.min(montos):,.2f}")

print(f"\nClientes por categoría:")
for cat in categorias_opciones:
    count = np.sum(categorias == cat)
    print(f"  {cat}: {count} ({count/n_clientes*100:.1f}%)")

# Guardamos en .npy
datos_numpy = {
    'cliente_id': cliente_ids,
    'edad': edades_con_nulos,
    'ciudad': ciudades,
    'categoria': categorias,
    'total_compras': total_compras,
    'monto_total': montos
}
np.save('archivos csv/clientes_numpy.npy', datos_numpy)
print("Guardado: clientes_numpy.npy")


# LECCIÓN 2: PANDAS
# Convertimos los datos de NumPy a DataFrame y exploramos

print("\n\nLECCIÓN 2: PANDAS")

# Cargamos y convertimos a DataFrame
datos_cargados = np.load('archivos csv/clientes_numpy.npy', allow_pickle=True).item()
df = pd.DataFrame(datos_cargados)

print(f"DataFrame creado: {df.shape[0]} filas × {df.shape[1]} columnas")

print("\nPrimeras 5 filas:")
print(df.head())

print("\nEstadísticas:")
print(df.describe())

print(f"\nNulos por columna:")
print(df.isnull().sum())

# Algunos filtros de ejemplo
clientes_vip = df[df['categoria'] == 'VIP']
print(f"\nClientes VIP: {len(clientes_vip)}")

clientes_alto_monto = df[df['monto_total'] > 5000]
print(f"Clientes con monto > $5000: {len(clientes_alto_monto)}")

# Guardamos el CSV preliminar
df.to_csv('archivos csv/clientes_preliminar.csv', index=False, encoding='utf-8-sig')
print("\nGuardado: clientes_preliminar.csv")

# LECCIÓN 3: OBTENCIÓN DE DATOS
# Integramos datos de CSV, Excel y web

print("\n\nLECCIÓN 3: OBTENCIÓN DE DATOS")

# CSV de la lección anterior
df_clientes = pd.read_csv('archivos csv/clientes_preliminar.csv')
print(f"CSV cargado: {df_clientes.shape[0]} filas")

# Excel del proyecto
df_excel = pd.read_excel('archivos csv/clientes_ecommerce.xlsx')
print(f"Excel cargado: {df_excel.shape[0]} filas")

# Tabla de Wikipedia
url = "https://es.wikipedia.org/wiki/Comunas_de_Chile"
try:
    tablas = pd.read_html(url, storage_options={'User-Agent': 'Mozilla/5.0'})
    df_web = tablas[1]
    print(f"Web cargada: {df_web.shape[0]} filas")
except Exception as e:
    print(f"Error web: {e}")
    df_web = pd.DataFrame({'Region': ['Metropolitana', 'Valparaíso'], 'Poblacion': [7000000, 1800000]})

# Mapeamos ciudades a regiones
regiones_por_ciudad = {
    'Santiago': 'Metropolitana', 'Valparaíso': 'Valparaíso',
    'Concepción': 'Biobío', 'La Serena': 'Coquimbo',
    'Antofagasta': 'Antofagasta', 'Temuco': 'La Araucanía',
    'Rancagua': "O'Higgins", 'Puerto Montt': 'Los Lagos'
}
df_clientes['region'] = df_clientes['ciudad'].map(regiones_por_ciudad)

# Renombramos columnas del Excel para evitar conflictos
df_excel_renamed = df_excel.rename(columns={
    'ID': 'cliente_id', 'Nombre': 'nombre_original',
    'Edad': 'edad', 'Ciudad': 'ciudad',
    'Total_Compras': 'total_compras', 'Monto_Total': 'monto_total'
})

# Unificamos
df_unificado = pd.concat([df_clientes, df_excel_renamed], axis=0, ignore_index=True)
print(f"\nDataFrame unificado: {df_unificado.shape[0]} filas × {df_unificado.shape[1]} columnas")

df_unificado.to_csv('archivos csv/datos_unificados.csv', index=False, encoding='utf-8-sig')
print("Guardado: datos_unificados.csv")

# Limpiamos nulos y detectamos valores atípicos

print("\n\nLECCIÓN 4: VALORES PERDIDOS Y OUTLIERS")

print("Nulos antes de limpiar:")
nulos = df_unificado.isnull().sum()
print(nulos[nulos > 0])

df_limpio = df_unificado.copy()

# Imputamos edad con la mediana
mediana_edad = df_limpio['edad'].median()
df_limpio['edad'] = df_limpio['edad'].fillna(mediana_edad)
print(f"\nEdad imputada con mediana: {mediana_edad}")

# Eliminamos columnas redundantes del Excel
columnas_a_eliminar = ['id_original', 'nombre_original', 'edad_original', 
                       'ciudad_original', 'compras_original', 'monto_original']
columnas_existentes = [col for col in columnas_a_eliminar if col in df_limpio.columns]
df_limpio = df_limpio.drop(columns=columnas_existentes)

df_limpio['region'] = df_limpio['region'].fillna('Sin región')

print(f"Nulos después de limpiar: {df_limpio.isnull().sum().sum()}")

# Detección de outliers con IQR
def detectar_outliers_iqr(df, columna):
    Q1 = df[columna].quantile(0.25)
    Q3 = df[columna].quantile(0.75)
    IQR = Q3 - Q1
    lim_inf = Q1 - 1.5 * IQR
    lim_sup = Q3 + 1.5 * IQR
    outliers = df[(df[columna] < lim_inf) | (df[columna] > lim_sup)]
    return outliers, lim_inf, lim_sup

outliers_monto, lim_inf, lim_sup = detectar_outliers_iqr(df_limpio, 'monto_total')
print(f"\nOutliers en monto (IQR): {len(outliers_monto)}")
print(f"  Límites: ${lim_inf:,.2f} - ${lim_sup:,.2f}")

# Marcamos outliers en vez de eliminarlos
df_limpio['es_outlier_monto'] = df_limpio['monto_total'].apply(
    lambda x: 1 if x < lim_inf or x > lim_sup else 0
)

df_limpio.to_csv('archivos csv/datos_limpios.csv', index=False, encoding='utf-8-sig')
print("\nGuardado: datos_limpios.csv")

# LECCIÓN 5: DATA WRANGLING
# Transformamos y enriquecemos los datos

print("\n\nLECCIÓN 5: DATA WRANGLING")

# Duplicados
registros_antes = len(df_limpio)
df_wrangled = df_limpio.drop_duplicates()
print(f"Duplicados eliminados: {registros_antes - len(df_wrangled)}")

# Tipos de datos
df_wrangled['cliente_id'] = df_wrangled['cliente_id'].astype(int)
df_wrangled['total_compras'] = df_wrangled['total_compras'].astype(int)
df_wrangled['edad'] = df_wrangled['edad'].astype(int)

df_wrangled['categoria'] = df_wrangled['categoria'].astype('category')

# Columnas calculadas
df_wrangled['ticket_promedio'] = df_wrangled.apply(
    lambda row: row['monto_total'] / row['total_compras'] if row['total_compras'] > 0 else 0,
    axis=1
).round(2)

def segmentar_edad(edad):
    if edad < 25: return 'Joven'
    elif edad < 40: return 'Adulto'
    elif edad < 60: return 'Adulto Mayor'
    else: return 'Senior'

df_wrangled['segmento_edad'] = df_wrangled['edad'].apply(segmentar_edad)

df_wrangled['nivel_actividad'] = df_wrangled['total_compras'].map(
    lambda x: 'Inactivo' if x == 0 else ('Bajo' if x < 10 else ('Medio' if x < 30 else 'Alto'))
)

df_wrangled['valor_cliente'] = (
    df_wrangled['monto_total'] * 0.5 + 
    df_wrangled['total_compras'] * 50 + 
    df_wrangled['ticket_promedio'] * 0.3
).round(2)

# Clasificación por monto
def clasificar_cliente(monto):
    if monto < 1000: return 'Bronce'
    elif monto < 5000: return 'Plata'
    elif monto < 8000: return 'Oro'
    else: return 'Diamante'

df_wrangled['clasificacion_monto'] = df_wrangled['monto_total'].apply(clasificar_cliente)

# Normalización
df_wrangled['monto_normalizado'] = (
    (df_wrangled['monto_total'] - df_wrangled['monto_total'].min()) /
    (df_wrangled['monto_total'].max() - df_wrangled['monto_total'].min())
).round(4)

df_wrangled['grupo_edad'] = pd.cut(
    df_wrangled['edad'],
    bins=[0, 25, 35, 45, 55, 100],
    labels=['18-25', '26-35', '36-45', '46-55', '56+']
)

print(f"Columnas nuevas: ticket_promedio, segmento_edad, nivel_actividad, valor_cliente, clasificacion_monto")
print(f"Dataset: {df_wrangled.shape[0]} filas × {df_wrangled.shape[1]} columnas")

df_wrangled.to_csv('archivos csv/datos_wrangled.csv', index=False, encoding='utf-8-sig')
print("Guardado: datos_wrangled.csv")

# LECCIÓN 6: AGRUPAMIENTO Y PIVOTEO
# Organizamos los datos para análisis

print("\n\nLECCIÓN 6: AGRUPAMIENTO Y PIVOTEO")

# Métricas por ciudad
print("\nMétricas por ciudad:")
resumen_ciudad = df_wrangled.groupby('ciudad').agg({
    'cliente_id': 'count',
    'monto_total': ['sum', 'mean'],
    'total_compras': 'sum'
}).round(2)
resumen_ciudad.columns = ['clientes', 'monto_total', 'monto_promedio', 'compras']
print(resumen_ciudad)

# Métricas por categoría
print("\nMétricas por categoría:")
resumen_categoria = df_wrangled.groupby('categoria').agg({
    'cliente_id': 'count',
    'monto_total': 'mean',
    'valor_cliente': 'mean'
}).round(2)
print(resumen_categoria)

# Tabla pivote
print("\nPivot: monto por ciudad y categoría:")
pivot_monto = pd.pivot_table(
    df_wrangled, values='monto_total',
    index='ciudad', columns='categoria',
    aggfunc='sum', fill_value=0
).round(2)
print(pivot_monto)

# Ejemplo de melt
df_para_melt = df_wrangled[['cliente_id', 'monto_total', 'total_compras']].head(5)
df_melted = pd.melt(df_para_melt, id_vars=['cliente_id'],
                    value_vars=['monto_total', 'total_compras'],
                    var_name='metrica', value_name='valor')
print("\nEjemplo de melt:")
print(df_melted)

# Merge con datos de región
df_regiones = pd.DataFrame({
    'region': ['Metropolitana', 'Valparaíso', 'Biobío', 'Coquimbo', 
               'Antofagasta', 'La Araucanía', "O'Higgins", 'Los Lagos'],
    'poblacion_miles': [7000, 1800, 2000, 700, 600, 900, 900, 800],
    'zona': ['Centro', 'Centro', 'Sur', 'Norte', 'Norte', 'Sur', 'Centro', 'Sur']
})

df_final = pd.merge(df_wrangled, df_regiones, on='region', how='left')
print(f"\nDataFrame final después de merge: {df_final.shape[0]} × {df_final.shape[1]}")

# Exportamos
df_final.to_csv('archivos csv/dataset_final_ecommerce.csv', index=False, encoding='utf-8-sig')
df_final.to_excel('archivos csv/dataset_final_ecommerce.xlsx', index=False, engine='openpyxl')

with pd.ExcelWriter('archivos csv/resumen_analisis.xlsx', engine='openpyxl') as writer:
    resumen_ciudad.to_excel(writer, sheet_name='Por_Ciudad')
    resumen_categoria.to_excel(writer, sheet_name='Por_Categoria')
    pivot_monto.to_excel(writer, sheet_name='Pivot_Monto')

print("\nArchivos exportados:")
print("  - dataset_final_ecommerce.csv")
print("  - dataset_final_ecommerce.xlsx")
print("  - resumen_analisis.xlsx")



# DOCUMENTACION DEL PROYECTO

"""
LECCION 1 - Por que NumPy?

NumPy es rapido porque guarda los datos en bloques de memoria continuos y hace
calculos sin usar loops de Python. En este proyecto lo usamos para generar 
500 clientes al instante con np.random y calcular estadisticas como suma, 
promedio, maximo y minimo de forma eficiente.


LECCION 2 - Que encontramos con Pandas?

Al explorar los datos vimos que tenemos 500 clientes, hay 25 edades faltantes,
la mayoria son clientes Basicos (60%) y los montos van de $0 a $10,000.
Pandas nos dejo filtrar facilmente (ej: clientes VIP, montos altos) y ver
estadisticas con describe().


LECCION 3 - Problemas al juntar datos

- El CSV necesito encoding especial para las tildes
- Wikipedia a veces bloquea, asi que pusimos un try/except
- El Excel tenia columnas con nombres parecidos, las renombramos antes de unir
- Usamos concat() para juntar todo en un solo DataFrame


LECCION 4 - Como limpiamos los datos

- Las edades faltantes las rellenamos con la mediana (es mas robusta que el promedio)
- Los outliers de monto no los eliminamos, solo los marcamos con una columna
  porque un cliente con monto alto no es un error, es un buen cliente
- Eliminamos columnas duplicadas que quedaron del Excel


LECCION 5 - Transformaciones

Creamos columnas nuevas como ticket_promedio, segmento de edad, nivel de 
actividad y una clasificacion por monto (Bronce/Plata/Oro/Diamante).
Tambien normalizamos los montos y discretizamos las edades en rangos.


LECCION 6 - Resumen del flujo completo

1. NumPy: Generamos datos ficticios y los guardamos en .npy
2. Pandas: Convertimos a DataFrame, exploramos y guardamos CSV
3. Fuentes: Agregamos Excel y datos web, unificamos todo
4. Limpieza: Imputamos nulos, detectamos outliers con IQR
5. Wrangling: Quitamos duplicados, creamos columnas calculadas
6. Analisis: Agrupamos con groupby, pivoteamos, hicimos merge y exportamos

Resultado: Un dataset limpio de 500+ clientes listo para analisis.

Nota: Para este desarrollo se realizó reciclado de código de los previos casos de análisis, adaptando funciones y lógicas de limpieza a este nuevo contexto.
"""
