# U3-P8 - MACHINE LEARNING
## Perfiles de compradores en supermercado

**Alumno:** Arevalo Rafael  **NC:** 0031
**Número de lista:** 3
**Especialidad:** Inteligencia Artificial  
**Lenguaje:** Python  
**IDE:** Visual Studio Code  
**Algoritmo:** K-Means  
**Tema:** Aprendizaje No Supervisado

### Objetivo de la práctica
Desarrollar un sistema de Machine Learning que permita agrupar compradores de un supermercado según el total de su compra y la cantidad de artículos adquiridos.
El programa utiliza el algoritmo K-Means para identificar cuatro perfiles y generar recomendaciones automáticas.
### Instalación de librerías

Se instalaron las siguientes librerías:

```powershell
pip install pandas numpy scikit-learn matplotlib seaborn
```

Funciones de las librerías:

- Pandas: manipulación de datos.
- NumPy: operaciones numéricas.
- Scikit-learn: algoritmo K-Means.
- Matplotlib: creación de gráficas.
- Seaborn: visualización de datos.

# 5. Creación del conjunto de datos

Se creó un conjunto de datos de 18 compras de supermercado.

Las columnas utilizadas son:

- Ticket_ID: identificador de cada compra.
- Total_Compra: dinero gastado.
- Articulos_Carrito: cantidad de artículos.
- Seccion_Principal: sección principal de compra.

Los datos se guardan automáticamente en:

```text
datos/compras_clientes.csv
```

### Preprocesamiento de datos

Se seleccionaron las variables numéricas:

- Total_Compra.
- Articulos_Carrito.

Después se utilizó StandardScaler para estandarizar los datos y evitar que una variable tenga mayor influencia por su escala.

### Segmentación de compradores

El programa identifica cuatro perfiles:

1. Comprador ahorrador.
2. Comprador ocasional.
3. Comprador frecuente.
4. Comprador de alto consumo.

Cada perfil recibe una recomendación comercial diferente.

### Sistema de recomendaciones

El programa genera recomendaciones automáticas, por ejemplo:

- Cupones y descuentos en productos básicos.
- Ofertas combinadas.
- Promociones por volumen.
- Paquetes familiares y puntos de recompensa.

### Visualización de resultados
Se utiliza Matplotlib y Seaborn para crear una gráfica de dispersión.
La gráfica muestra:
- Los cuatro grupos de compradores.
- Los artículos en el carrito.
- El total de compra.
- Los centros de los grupos.
La imagen se guarda en:

```text
datos/grafica_segmentos.png
```

### Resultados obtenidos

Se logró desarrollar un sistema que:

1. Procesa 18 compras de supermercado.
2. Agrupa las compras en cuatro segmentos.
3. Identifica diferentes perfiles de compradores.
4. Genera recomendaciones comerciales.
5. Clasifica nuevos compradores.
6. Guarda los resultados en archivos CSV.

### Conclusión

En esta práctica aprendí a utilizar el algoritmo K-Means de Machine Learning para agrupar compradores de supermercado mediante el aprendizaje no supervisado.
También aprendí a utilizar Python, Pandas y Scikit-learn para procesar datos, crear modelos y generar recomendaciones automáticas.
El proyecto demuestra cómo la inteligencia artificial puede ayudar a conocer el comportamiento de los compradores y mejorar las estrategias de venta.

## Grafica segmentos 0031
![alt text](image.png)
## Resultado del codigo 0031
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)
