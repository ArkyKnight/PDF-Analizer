import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from tkinter import *
import re  # para limpiar texto con expresiones regulares

def ingresar():
    # Leer el archivo
    df = pd.read_csv('words.csv', header=None, sep=' ')

    # 🔹 Limpiar caracteres raros y unificar el texto
    df[0] = (
        df[0]
        .astype(str)                       # Asegurarse de que todo sea texto
        .str.lower()                       # Convertir a minúsculas
        .str.replace(r'[^a-záéíóúüñ\s,]', '', regex=True)  # Eliminar signos raros (mantiene letras y comas)
        .str.replace(r',+', ',', regex=True)               # Reemplazar dobles comas por una sola
        .str.replace(r'\s+', ' ', regex=True)              # Quitar espacios múltiples
        .str.strip()                        # Eliminar espacios al inicio y final
    )

    # Dividir en columnas (separa por comas)
    df = df[0].str.split(',', expand=True)

    # Apilar todo en una sola columna
    all_words = df.stack().reset_index(drop=True)

    # 🔹 Limpiar palabras individuales también
    all_words = all_words.str.strip()
    all_words = all_words[all_words != '']  # Eliminar vacíos

    # Contar palabras
    word_counts = all_words.value_counts().reset_index()
    word_counts.columns = ['word', 'frequency']

    # Obtener número de palabras a analizar
    top_n_words = int(entry.get())
    top_words_list = word_counts['word'].head(top_n_words).tolist()

    # Crear matriz de frecuencia
    word_frequency_matrix = pd.DataFrame(0, index=df.index, columns=top_words_list)

    for index, row in df.iterrows():
        words_in_row = [w.strip() for w in row.dropna().tolist()]
        for word in words_in_row:
            if word in top_words_list:
                word_frequency_matrix.loc[index, word] += 1

    # Cerrar ventana
    window.destroy()

    # Mostrar heatmap
    plt.figure(figsize=(15, 8))
    sns.heatmap(word_frequency_matrix, cmap="YlGnBu")
    plt.title("Análisis de Frecuencia de Palabras")
    plt.xlabel("Palabras")
    plt.ylabel("Índice de Documento")
    plt.show()


# Interfaz
window = Tk()
title = Label(window, text="Ingresa el número de palabras que quieres analizar:")
title.pack()
entry = Entry()
entry.config(font=(50))
entry.pack()
submit = Button(window, text="Ingresar", command=ingresar)
submit.pack()
window.mainloop()
