import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
 
# Configuración visual para los gráficos
sns.set_theme(style="whitegrid")

# ---------------------------------------------------------
# 1. Facturación total de cada tienda (¿Cuál vende más?)
# ---------------------------------------------------------
facturacion = df.groupby('tienda')['precio'].sum().sort_values(ascending=False).reset_index()
print("--- FACTURACIÓN TOTAL ---")
print(facturacion)

plt.figure(figsize=(10, 5))
sns.barplot(data=facturacion, x='tienda', y='precio', palette='viridis')
plt.title('Facturación Total por Tienda')
plt.ylabel('Ingresos Totales')
plt.show()

# ---------------------------------------------------------
# 2. Categorías más populares (¿Qué se vende más?)
# ---------------------------------------------------------
cat_populares = df.groupby(['tienda', 'categoria']).size().reset_index(name='cantidad')
# Obtenemos la categoría principal de cada tienda
cat_top = cat_populares.sort_values(['tienda', 'cantidad'], ascending=[True, False]).groupby('tienda').head(1)

print("\n--- CATEGORÍA LÍDER POR TIENDA ---")
print(cat_top)

# ---------------------------------------------------------
# 3. Promedio de evaluación de los clientes
# ---------------------------------------------------------
promedio_eval = df.groupby('tienda')['evaluacion'].mean().sort_values(ascending=False).reset_index()
print("\n--- PROMEDIO DE EVALUACIÓN ---")
print(promedio_eval)

plt.figure(figsize=(10, 5))
sns.barplot(data=promedio_eval, x='tienda', y='evaluacion', palette='magma')
plt.axhline(df['evaluacion'].mean(), color='red', linestyle='--', label='Promedio Global')
plt.title('Calificación Media por Tienda')
plt.ylim(0, 5)
plt.legend()
plt.show()

# ---------------------------------------------------------
# 4. Productos más y menos vendidos en cada tienda
# ---------------------------------------------------------
conteo_productos = df.groupby(['tienda', 'producto']).size().reset_index(name='ventas')

mas_vendidos = conteo_productos.sort_values(['tienda', 'ventas'], ascending=[True, False]).groupby('tienda').head(1)
menos_vendidos = conteo_productos.sort_values(['tienda', 'ventas'], ascending=[True, True]).groupby('tienda').head(1)

print("\n--- PRODUCTO ESTRELLA (MÁS VENDIDO) ---")
print(mas_vendidos)
print("\n--- PRODUCTO CON MENOR ROTACIÓN (MENOS VENDIDO) ---")
print(menos_vendidos)

# ---------------------------------------------------------
# 5. Costo promedio de envío por tienda
# ---------------------------------------------------------
costo_envio = df.groupby('tienda')['costo_envio'].mean().sort_values().reset_index()
print("\n--- COSTO PROMEDIO DE ENVÍO ---")
print(costo_envio)

plt.figure(figsize=(10, 5))
sns.barplot(data=costo_envio, x='tienda', y='costo_envio', palette='coolwarm')
plt.title('Costo de Envío Promedio')
plt.ylabel('Costo ($)')
plt.show()