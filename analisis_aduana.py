# Paso 1: Importar la librería pandas
import pandas as pd

# Paso 2: Leer el archivo CSV en un "DataFrame"
df = pd.read_csv('datos_aduana.csv')

# Paso 3: Imprimir el DataFrame para ver los datos
print("Datos originales:")
print(df)

# Paso 4: Calcular el valor total de las importaciones
valor_total = df['valor_dolares'].sum()
print("\n" + f"Valor total de las importaciones: ${valor_total}")

# Paso 5: Calcular el peso promedio de los productos
peso_promedio = df['peso_kg'].mean()
print(f"Peso promedio de los productos: {peso_promedio:.2f} kg")

# Paso 6: Contar el número de productos
numero_productos = df['descripcion_producto'].count()
print(f"Número de productos importados: {numero_productos}")
