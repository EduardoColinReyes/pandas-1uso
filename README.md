# Análisis de Canciones con Pandas

Script en Python con Pandas para explorar y filtrar un dataset CSV
de canciones populares, con exportación de resultados.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-FF6F00?style=for-the-badge&logo=python&logoColor=white)
---

## Funcionalidades

- Carga de archivos CSV mediante un diálogo visual (sin escribir rutas)
- Filtrado de canciones por artista y año
- Agrupación estadística por año
- Exportación de resultados a nuevos archivos CSV

---

## Estructura del proyecto

```
analisis-pandas/
├── pandas1.py       # Script principal de análisis
├── .gitignore
└── README.md
```
---

## Cómo ejecutar

```bash
python pandas1.py
```

1. Se abrirá un diálogo para seleccionar tu archivo `.csv`
2. El script filtrará canciones de **Bruno Mars en 2018** como ejemplo
3. Se exportarán dos archivos:
   - `cancionesAño2018.csv` — canciones filtradas
   - `groupbyaño.csv` — conteo de canciones por año

Puedes modificar el filtro en el código para buscar cualquier artista o año.

---

## Formato esperado del CSV

El archivo debe contener al menos estas columnas:

| Columna    | Descripción              |
|------------|--------------------------|
| `year`     | Año de la canción        |
| `song_id`  | Identificador único      |
| `title`    | Título de la canción     |
| `top_genre`| Género musical           |
| `artist`   | Nombre del artista       |

