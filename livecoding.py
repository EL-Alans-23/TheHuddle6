# Mini LiveCoding — Análisis de Logs
# Objetivo:

# Explorar el dataset.
# Detectar qué endpoint tiene el mayor tiempo promedio de respuesta
# Reglas:

# No modificar el CSV.
# No inventar columnas.
# Usar solo pandas.

#Ejecutar solo este bloque para ver el contenido del archivo csv
import pandas as pd

CSV_PATH = "logs_livecoding.csv"

df = pd.read_csv(CSV_PATH)


# TODO 1:
# Filtrar solo registros exitosos (status_code < 500)
exitosos = df[df['status_code'] < 500]
# TODO 2:
# Agrupar por endpoint(service_name si no hay endpoint)y calcular promedio de response_time_ms
agrupar = exitosos.groupby('service_name')['response_time_ms'].mean()
# TODO 3:
# Ordenar de mayor a menor
agrupar = agrupar.sort_values(ascending=False)
# TODO 4:
# Mostrar ranking completo
print(agrupar)
# TODO 5:
# Mostrar el endpoint(service_name si no hay endpoint) más lento
endpoint_lento = agrupar.index[0]
time_ms = agrupar.iloc[0]
print(endpoint_lento , time_ms)