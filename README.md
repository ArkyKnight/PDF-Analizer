# PDF-Analyzer
## Introduccion
Analizador de archivos pdf, permite:
- Contar palabras
- Generar archivos CSV
- Buscar palabras dentro del documento
- Visualizar frecuencias mediante gráficas

## Estructura de carpetas:
La carpeta con el nombre PdfLecture, contiene los archivos fuente del proyecto, dentro de estos se encuentra un archivo con extension .py, y dos archivos generados de extension .csv.

## Csv Generados:
### frecuenciaPalabra.csv:
Esta tabla indica los numeros de pagina de el pdf ingresado, y cuantas veces se repite:

<img width="186" height="500" alt="image" src="https://github.com/user-attachments/assets/41b47985-7b45-432b-ab9f-920bfcc0f611" />

### words.csv:
Este mismo contiene todas las palabras dentro del pdf separadas.

<img width="1761" height="434" alt="image" src="https://github.com/user-attachments/assets/8141885c-82fa-4498-8c42-76b34ff27441" />

## Tecnologias usadas:
- Uso de Netbeans IDE.
- Lenguaje Java y Python.
- Uso de Java Swing.
- Manejo de eventos mediante ActionListener.
- Uso de Netbeans Gui Builder.
- Uso de libreria externa ApachePdfBox (PDDocument y PDFTextStripper)
- Manejo de archivos Java I/O (File, FileWriter, BufferedReader, InputStreamReader)
- Uso de expresiones regulares para limpieza de caracteres especiales (java.text.Normalizer para la eliminacion de acentos)
- Ejecucion de script externo de Python (Process Builder).
- Uso de Pandas (Lectura de archivos csv)
- Matplotlib y Seaborn para la creacion y configuracion de graficas de barras.
- Uso de Tkinter para la creacion de interfaces dentro de python.


## Funcionamiento general:
El sistema utiliza Apache PDFBox para extraer texto del PDF, procesarlo y generar archivos CSV con las frecuencias de palabras ingresadas por página o poder leerlo dentro de la aplicacion, tambien se utiliza un script externo de python para poder realizar las graficas de las palabras de manera efectiva.

### Ejemplo Funcion Generar frecuencia por palabra:
Dentro del siguiente proyecto el usuario podra ingresar un archivo pdf de su eleccion y mandarlo al programa, el programa tomara el archivo pdf, y mediante la utilizacion de la libreria externa ```org.apache.pdfbox.pdmodel.PDDocument``` (En este caso para poder declarar un objeto llamado PDDocument y asi analizar el pdf que ingrese el usuario), tambien utilizamos de el mismo apartado de pdfbox, la libreria ```import org.apache.pdfbox.text.PDFTextStripper``` de esta manera podemos separar cada palabra y asi poder manejarlas de mejor manera.

Despues de esto usamos  ```FileWriter ``` para poder generar un objeto de tipo csv en donde escribir las frecuencias de las palabras.

Una ves recibido el pdf, este se sanitiza mediante el uso de expresiones regulares ejem: ```.replaceAll("[^a-z0-9\\s]", " ")``` tambien usamos  ```trim()``` para asi poder eliminar espacios en blanco y no afectar el uso de las palabras (Nota esta sanitizacion se repite en la funciones: IngresarButtonActionPeformed, GenerarJButtonActionPerformed), despues de esto tomamos la palabra ingresada por el usuario comparamos el texto de cada pagina mediante el stripper que nos brindo pdfbox, y si se encuentra alguna coincidencia entonces aumentamos el contador, despues de esto mandamos como parametros el numero de la pagina ademas del contador para poder generar el csv con los datos indicados.

## Papel de python dentro del proyecto:

Realizar las graficas dentro de python es mas facil y efectivo, por lo que se realizo un script separado el cual se ejecuta dentro del script principal para poder mandar como parametros las graficas generadas anteriormente, ya dentro de este mismo, se procesan y se realizan las graficas, dando la opcion al usuario para que el mismo eliga la cantidad de palabras a generar.

- Grafica General:
Grafica de todas las palabras existentes, y que tan frecuentes son, contiene opcion de elegir cuantas palabras analizar.

- Grafica Simple:
Grafica de la palabra ingresada y su frecuencia en cada una de las paginas.

## Interfaz Lector Principal:

<img width="1219" height="788" alt="image" src="https://github.com/user-attachments/assets/370bd432-1679-4d8e-966d-559b7ce5d4b9" />

## Interfaz Secundaria generador de graficas:
<p align="center">
<img width="902" height="273" alt="image" src="https://github.com/user-attachments/assets/7e6a320c-977b-4984-aabd-b8b99a959d01" />
</p>
<p align="center">
<img width="413" height="204" alt="image" src="https://github.com/user-attachments/assets/64c10384-a8f6-4b1a-bc3d-3ef63691a2ed" />
</p>

## Ejemplo de graficas:

<img width="1502" height="861" alt="image" src="https://github.com/user-attachments/assets/b639beb4-1da6-4538-abbb-1ea1bf2ec249" />










