# Netflix Analysis

Proyecto de análisis exploratorio de datos (EDA) utilizando el catálogo de Netflix para descubrir tendencias del contenido disponible.

---

# Objetivo

Analizar el catálogo de Netflix para responder preguntas de negocio mediante técnicas de limpieza, exploración y visualización de datos.

Preguntas analizadas:

- ¿Qué tipo de contenido domina Netflix?
- ¿Qué países generan más contenido?
- ¿Qué géneros aparecen con mayor frecuencia?
- ¿Cómo ha evolucionado el catálogo con el tiempo?

---

# Dataset

Fuente:

Netflix Titles Dataset

Archivo utilizado:

data/raw/netflix_titles.csv

---

# Tecnologías

- Python
- Pandas
- Numpy
- Matplotlib
- Seaborn
- Jupyter Notebook

---

# Estructura del proyecto

```text
Proyecto_02_Netflix_Analysis/
│
├── data/
├── notebooks/
├── reports/
├── src/
├── requirements.txt
└── README.md
```

---

# Proceso realizado

## 1. Carga de datos

Lectura del archivo CSV.

## 2. Limpieza

- Eliminación de duplicados
- Conversión de fechas
- Tratamiento de valores nulos

## 3. Exploración

Análisis por:

- País
- Género
- Año
- Tipo de contenido

## 4. Visualización

Generación automática de gráficas.

---

# Resultados principales

## Películas vs Series

![Contenido](reports/images/content_type.png)

---

## Top Países

![Países](reports/images/countries.png)

---

## Géneros más comunes

![Generos](reports/images/genres.png)

---

## Evolución por año

![Años](reports/images/years.png)

---

# Cómo ejecutar

Clonar:

```bash
git clone URL
```

Instalar:

```bash
pip install -r requirements.txt
```

Ejecutar:

```bash
python -m src.main
```

---

# Autor

Edgar Lechuga