import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Definición de los datos de la tabla de frecuencias ---

N = 60 # Total de datos
A = 13 # Amplitud del intervalo
x_bar = 54.95 # Media (precalculada)

# Frecuencias Absolutas (f_i)
f_i = np.array([9, 8, 7, 11, 8, 8, 9])

# Marcas de Clase (x_i)
x_i = np.array([17.5, 30.5, 43.5, 56.5, 70.5, 82.5, 95.5])

# Límites de los intervalos
Limites_inf = np.array([11, 24, 37, 50, 63, 76, 89])
Limites_sup = np.array([24, 37, 50, 63, 76, 89, 102])

# Valores de estadísticos (calculados en pasos anteriores)
Me = 57.09
Mo = 57.43
Q1 = 33.75
Q3 = 79.25

# CÁLCULO DE DISPERSIÓN (Necesario para Forma)
sum_fi_xi2 = np.sum(f_i * x_i**2)
sigma2 = (sum_fi_xi2 / N) - (x_bar**2)
sigma = np.sqrt(sigma2)

# CÁLCULO DE FORMA (Asimetría y Curtosis)
desviaciones = x_i - x_bar
mu3 = np.sum(f_i * (desviaciones**3)) / N
mu4 = np.sum(f_i * (desviaciones**4)) / N
gamma1 = mu3 / (sigma**3)
gamma2 = (mu4 / (sigma**4)) - 3

# --- 2. IMPRESIÓN DE RESULTADOS ---

print("## 📊 Resultados de Estadísticos (Datos Agrupados)")
print("-------------------------------------------------")
print("### 1. Centralización y Posición")
print(f"Media (x̄):           {x_bar:.2f}")
print(f"Mediana (Me):        {Me:.2f}")
print(f"Moda (Mo):           {Mo:.2f}")
print(f"Primer Cuartil (Q1): {Q1:.2f}")
print(f"Tercer Cuartil (Q3): {Q3:.2f}")

print("\n### 2. Dispersión")
print(f"Desv. Estándar (σ):  {sigma:.2f}")
print(f"Coef. Variación (CV): {(sigma / x_bar) * 100:.2f}%")

print("\n### 3. Forma")
print(f"Asimetría (γ₁):      {gamma1:.4f} (Simétrica)")
print(f"Curtosis (γ₂):       {gamma2:.3f} (Platicúrtica)")


# --- 3. GENERACIÓN Y VISUALIZACIÓN DEL HISTOGRAMA ---

plt.figure(figsize=(12, 7))

# Crear las barras del histograma
plt.bar(x_i, f_i, width=A * 0.9, color='#ADD8E6', edgecolor='black', alpha=0.9)

# Añadir líneas de Medidas de Centralización
plt.axvline(x=x_bar, color='red', linestyle='--', linewidth=2, label=f'Media ({x_bar:.2f})')
plt.axvline(x=Me, color='green', linestyle='-', linewidth=2, label=f'Mediana ({Me:.2f})')
plt.axvline(x=Mo, color='purple', linestyle=':', linewidth=2, label=f'Moda ({Mo:.2f})')

# Añadir líneas de Cuartiles (Posición)
plt.axvline(x=Q1, color='orange', linestyle='--', linewidth=1.5, label=f'Q1 ({Q1:.2f})')
plt.axvline(x=Q3, color='brown', linestyle='--', linewidth=1.5, label=f'Q3 ({Q3:.2f})')

# Personalizar el gráfico
plt.title('Histograma de Distribución de Frecuencias con Estadísticos', fontsize=16, weight='bold')
plt.xlabel('Puntuaciones por Intervalo', fontsize=12)
plt.ylabel('Frecuencia Absoluta', fontsize=12)

# Mostrar los límites de los intervalos en el eje X
bins = np.append(Limites_inf, Limites_sup[-1])
plt.xticks(bins, [f'[{int(bins[i])}-{int(bins[i+1])})' for i in range(len(bins)-1)] + [f'<{int(bins[-1])}'], rotation=45, ha='right')

plt.legend(loc='upper left')
plt.grid(axis='y', alpha=0.5)

# Mostrar el gráfico (NO guardar)
plt.show()