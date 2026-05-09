import pandas as pd
import tkinter as tk                          
from tkinter import filedialog, messagebox

root = tk.Tk()
root.withdraw()

archivo = filedialog.askopenfilename(filetypes=[("Archivos CSV", "*.csv")])

if not archivo:
    messagebox.showwarning("Aviso", "No se seleccionó ningún archivo.")
else:
    dataframe = pd.read_csv(archivo, index_col=None)

    newdf = dataframe.iloc[:, [0, 1, 2, 3, 4]]

    print("Columnas disponibles:")
    print(newdf.columns.tolist())

    
    newdf = newdf.rename(columns={
        "year":      "Año",
        "song_id":   "ID",
        "title":     "Cancion",
        "top_genre": "Genero",
        "artist":    "Artista"
    })
  
    cancionEspecifica = newdf[
        (newdf["Artista"].str.contains("Bruno", na=False)) &
        (newdf["Año"] == 2018)
    ]
    
    if not cancionEspecifica.empty:
        cancionEspecifica.to_csv("cancionesAño2018.csv", index=False)
        print(f"Exportadas {len(cancionEspecifica)} canciones a 'cancionesAño2018.csv'")
    else:
        print("No se encontraron canciones con ese filtro.")

    agruparAño = newdf.groupby("Año").count()
    agruparAño.to_csv("groupbyaño.csv")
    print("Exportado resumen por año a 'groupbyaño.csv'")

root.destroy()