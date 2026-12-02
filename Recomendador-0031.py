# =====================================================
# PRACTICA U3-P8 - MACHINE LEARNING
# Ejercicio No. 3: Perfiles de compradores en supermercado
# Alumno: Arevalo Rafael NC:0031
# Numero de lista: 3
# Algoritmo: K-Means
# =====================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# PASO 1: Crear carpeta de datos
os.makedirs("datos", exist_ok=True)


# PASO 2: Crear dataset del supermercado
datos_supermercado = {
    "Ticket_ID": [f"T-{i:03d}" for i in range(1, 19)],

    "Total_Compra": [
        25, 30, 22, 28, 180, 210, 195, 220,
        85, 90, 80, 95, 35, 45, 160, 240, 110, 130
    ],

    "Articulos_Carrito": [
        3, 4, 2, 4, 35, 40, 38, 42,
        14, 15, 13, 16, 5, 7, 30, 45, 20, 24
    ],

    "Seccion_Principal": [
        "Panadería", "Bebidas", "Snacks", "Lácteos",
        "Despensa", "Carnes", "Despensa", "Frutas",
        "Limpieza", "Higiene", "Limpieza", "Congelados",
        "Bebidas", "Panadería", "Carnes", "Despensa",
        "Lácteos", "Frutas"
    ]
}

df = pd.DataFrame(datos_supermercado)

df.to_csv(
    "datos/compras_clientes.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n===== DATOS DEL SUPERMERCADO =====")
print(df)


# PASO 3: Seleccionar variables numéricas
X = df[["Total_Compra", "Articulos_Carrito"]]


# PASO 4: Escalar los datos
scaler = StandardScaler()
X_escalado = scaler.fit_transform(X)


# PASO 5: Entrenar modelo K-Means
modelo_kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

df["Segmento"] = modelo_kmeans.fit_predict(X_escalado)


# PASO 6: Crear perfiles de compradores
resumen = (
    df.groupby("Segmento")
    .agg(
        Gasto_Promedio=("Total_Compra", "mean"),
        Articulos_Promedio=("Articulos_Carrito", "mean")
    )
    .sort_values("Gasto_Promedio")
)

nombres_perfil = [
    "Comprador ahorrador",
    "Comprador ocasional",
    "Comprador frecuente",
    "Comprador de alto consumo"
]

recomendaciones = [
    "Cupones y descuentos en productos básicos.",
    "Ofertas combinadas en diferentes secciones.",
    "Promociones por volumen y productos frecuentes.",
    "Paquetes familiares y puntos de recompensa."
]

perfil_por_segmento = {}

for posicion, segmento in enumerate(resumen.index):
    perfil_por_segmento[segmento] = {
        "perfil": nombres_perfil[posicion],
        "recomendacion": recomendaciones[posicion]
    }


df["Perfil"] = df["Segmento"].map(
    {k: v["perfil"] for k, v in perfil_por_segmento.items()}
)

df["Recomendacion"] = df["Segmento"].map(
    {k: v["recomendacion"] for k, v in perfil_por_segmento.items()}
)


# PASO 7: Mostrar resultados
print("\n===== CLIENTES AGRUPADOS =====")

print(df[[
    "Ticket_ID",
    "Total_Compra",
    "Articulos_Carrito",
    "Segmento",
    "Perfil"
]])


print("\n===== RECOMENDACIONES =====")

for _, fila in df.iterrows():
    print(
        f"Ticket {fila['Ticket_ID']} "
        f"-> {fila['Perfil']} "
        f"-> {fila['Recomendacion']}"
    )


# PASO 8: Guardar resultados
df.to_csv(
    "datos/compras_segmentadas.csv",
    index=False,
    encoding="utf-8-sig"
)


# PASO 9: Crear gráfica de segmentos
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Articulos_Carrito",
    y="Total_Compra",
    hue="Perfil",
    palette="viridis",
    s=130
)

centros = scaler.inverse_transform(
    modelo_kmeans.cluster_centers_
)

plt.scatter(
    centros[:, 1],
    centros[:, 0],
    marker="X",
    s=250,
    color="red",
    edgecolor="black",
    label="Centros de grupos"
)

plt.title("Perfiles de compradores en supermercado")
plt.xlabel("Artículos en el carrito")
plt.ylabel("Total de compra ($)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("datos/grafica_segmentos.png")
plt.show()


# PASO 10: Recomendar productos a un cliente nuevo
def recomendar_cliente_nuevo():

    print("\n===== NUEVO COMPRADOR =====")

    try:
        gasto = float(input("Ingresa el total de compra: "))
        articulos = int(input("Ingresa la cantidad de artículos: "))

        if gasto < 0 or articulos < 0:
            print("Los valores no pueden ser negativos.")
            return

        nuevo_cliente = [[gasto, articulos]]

        nuevo_escalado = scaler.transform(nuevo_cliente)

        segmento = int(
            modelo_kmeans.predict(nuevo_escalado)[0]
        )

        info = perfil_por_segmento[segmento]

        print("\n===== RESULTADO =====")
        print("Grupo:", segmento)
        print("Perfil:", info["perfil"])
        print("Recomendación:", info["recomendacion"])

    except ValueError:
        print("Error: debes ingresar valores numéricos.")


# PASO 11: Ejecutar recomendación
recomendar_cliente_nuevo()

print("\n===== PRACTICA TERMINADA =====")
print("\n===== Arevalo Rafael NC:0031 =====")