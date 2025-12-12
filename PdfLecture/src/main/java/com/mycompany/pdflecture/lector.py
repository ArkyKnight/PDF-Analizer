import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from tkinter import *
import re  
from matplotlib.colors import Normalize


def ingresar(entry, prev_window):
    df = pd.read_csv('words.csv', header=None, sep=' ')

    df[0] = (
        df[0]
        .astype(str)
        .str.lower()
        .str.replace(r'[^a-záéíóúüñ\s,]', '', regex=True)
        .str.replace(r',+', ',', regex=True)
        .str.replace(r'\s+', ' ', regex=True)
        .str.strip()
    )

    df = df[0].str.split(',', expand=True)
    all_words = df.stack().reset_index(drop=True)
    all_words = all_words.str.strip()
    all_words = all_words[all_words != '']

    word_counts = all_words.value_counts().reset_index()
    word_counts.columns = ['word', 'frequency']

    try:
        top_n_words = int(entry.get())
    except ValueError:
        top_n_words = 10  

    prev_window.destroy()  

    frequencies = word_counts['frequency'].head(top_n_words)
    norm = Normalize(vmin=frequencies.min(), vmax=frequencies.max())
    cmap = sns.color_palette("YlOrRd", as_cmap=True)
    colors = [cmap(norm(freq)) for freq in frequencies]

    plt.figure(figsize=(15, 6))
    sns.barplot(data=word_counts.head(top_n_words), x="word", y="frequency", palette=colors)
    plt.title("Frecuencia de Palabras Más Comunes")
    plt.xlabel("Palabras")
    plt.ylabel("Frecuencia")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def observarGraficaTotal(prev_window):
    prev_window.destroy()  
    window = Tk()
    window.title("Gráfica General")
    title = Label(window, text="Ingresa el número de palabras que quieres analizar:")
    title.pack(pady=10)
    entry = Entry(window, font=("Arial", 14))
    entry.pack(pady=5)
    submit = Button(window, text="Ingresar", command=lambda: ingresar(entry, window))
    submit.pack(pady=5)
    window.mainloop()



def observarGraficaSimple(prev_window):
    prev_window.destroy()
    df = pd.read_csv('frecuenciaPalabra.csv')
    norm = Normalize(vmin=df['frecuencia'].min(), vmax=df['frecuencia'].max())
    cmap = sns.color_palette("YlOrRd", as_cmap=True)
    colors = [cmap(norm(value)) for value in df['frecuencia']]
    plt.figure(figsize=(10, 5))
    sns.barplot(data=df, x='pagina', y='frecuencia', palette=colors)
    plt.yticks(range(0, int(df['frecuencia'].max()) + 1))
    plt.title("Frecuencia de palabras")
    plt.xlabel("Pagina")
    plt.ylabel("Frecuencia")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
     



def main_menu():
    window = Tk()
    window.geometry("600x150")
    window.title("Menú Principal")
    title = Label(window, text="¿Qué gráfica quieres observar?")
    title.pack(pady=10)
    graficaFull = Button(window, text="Observar gráfica general",command=lambda: observarGraficaTotal(window))
    graficaFull.pack(pady=5)
    graficaSimple = Button(window, text="Observar gráfica palabra simple",command=lambda: observarGraficaSimple(window))
    graficaSimple.pack(pady=5)
    window.mainloop()


main_menu()
