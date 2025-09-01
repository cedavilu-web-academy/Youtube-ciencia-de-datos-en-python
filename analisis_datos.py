# Paso 1: obtener los datos y efectuar la carga de los mismos
import pandas as pd
import matplotlib.pyplot as plt

df_peliculas = pd.read_csv('movies_metadata.csv')
print('Primeras líneas de nuestra DataFrame')
print(df_peliculas.head(5))
print(df_peliculas.info())

# Paso 2: Limpieza y preparación de los datos
# Verificar si hay valores nulos
print('\nValores nulos antes de la limpieza')
print(df_peliculas.isnull().sum())

# Eliminar las filas con valores nulos
df_peliculas.dropna(subset=['vote_average'], inplace=True)

# Verificar si se eliminaron correctamente
print('\nVerificar si se eliminaron los valores nulos correctamente')
print('\nValores nulos después de la limpieza')
print(df_peliculas.isnull().sum())

# Eliminar los datos duplicados
# Contar los datos duplicados
print('\nNúmero de filas duplicadas')
print(f"Cantidad de filas duplicadas: {df_peliculas.duplicated().sum()}")

# Eliminar las filas duplicadas
df_peliculas.drop_duplicates(inplace=True)
# Verificar de nuevo
print(f"Número de filas duplicadas, después de la limpieza: {df_peliculas.duplicated().sum()}")

# Paso 3: Análisis y agregación de datos
# Como los datos ya estan limpios - Debemos realizar preguntas para agrupar los datos
# ¿Cuales son las películas con los mejores votos promedios?

votos_promedio = df_peliculas.groupby('title')['vote_average'].mean()

# Ordenar los resultados para ver las películas con mejores votos
mejores_votos = votos_promedio.sort_values(ascending=False).head(10)
print('\nTop 10 de películas por votos promedio')
print(mejores_votos)

# ¿Cuales son las películas con mayor cantidad de votos?
# Agrupar por titulo de película y por cantidad de votos
conteo_votos = df_peliculas.groupby('title')['vote_count'].count()

# Ordenar y mostramos las 10 películas con mas votos
mas_votos = conteo_votos.sort_values(ascending=False).head(10)
print('\nTop de 10 películas con más votos')
print(mas_votos)

# Paso 4: Visualización de los resultados
# Visualizar las 10 películas con mejores calificaciones
# Crear un gráfico de barras
plt.figure(figsize=(10,6)) 
mejores_votos.plot(kind='barh', color='tomato')
plt.title('Top 10 películas por votos promedio')
plt.xlabel('Votos promedio')
plt.ylabel('Película')
plt.show()

# Visualizar ls 10 películas con más votos
# Crear un gráfico de barra
plt.figure(figsize=(10,6))
mas_votos.plot(kind='barh', color='blue')
plt.title('Top 10 películas por cantidad de votos')
plt.xlabel('Cantidad de votos')
plt.ylabel('Película')
plt.show()