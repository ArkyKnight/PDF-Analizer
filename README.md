# PDF-Analyzer
## Introduction:
PDF file analyzer, allows you to:
- Count words
- Generate CSV files
- Search for words within the document
- View frequencies using graphs

## Folder Structure:
The folder named PdfLecture contains the project source files, including a file with the .py extension and two generated files with the .csv extension.

## Generated CSV:
### frecuenciaPalabra.csv:
This table shows the page numbers of the PDF file entered and how many times it is repeated:

<img width="186" height="500" alt="image" src="https://github.com/user-attachments/assets/41b47985-7b45-432b-ab9f-920bfcc0f611" />

### words.csv:
This one contains all the words of the PDF file.

<img width="1761" height="434" alt="image" src="https://github.com/user-attachments/assets/8141885c-82fa-4498-8c42-76b34ff27441" />

## Technologies used:
- Use of Netbeans IDE.
- Java and Python languages.
- Use of Java Swing.
- Event handling using ActionListener.
- Use of Netbeans Gui Builder.
- Use of external ApachePdfBox library (PDDocument and PDFTextStripper)
- Java I/O file handling (File, FileWriter, BufferedReader, InputStreamReader)
- Use of regular expressions for cleaning special characters (java.text.Normalizer for removing accents)
- Execution of external Python script (Process Builder).
- Use of Pandas (reading csv files)
- Matplotlib and Seaborn for creating and configuring bar charts.
- Use of Tkinter for creating interfaces within Python.

## General operation:
The system uses Apache PDFBox to extract text from the PDF, process it, and generate CSV files with the frequencies of words entered per page or to be able to read it within the application. An external Python script is also used to effectively generate graphs of the words.

### Generar Frecuencia Palabra Function Example:
In the following project, the user can enter a PDF file of their choice and send it to the program. The program will take the PDF file and, using the external library ```org.apache.pdfbox.pdmodel. PDDocument``` library (in this case, to declare an object called PDDocument and thus analyze the PDF entered by the user), we also use the same section of pdfbox, the library ```import org.apache.pdfbox.text.PDFTextStripper```. This way, we can separate each word and thus handle them better.

Then we use  ```FileWriter ``` to declare an object, that way we can generate the CSV that we want to use.

Once the PDF is received, it is sanitized using regular expressions, e.g.: ```.replaceAll(“[^a-z0-9\\s]”, “ ”) ``` We also use  ```trim()``` to remove blank spaces and not affect the use of words (Note: this sanitization is repeated in the functions: IngresarButtonActionPerformed, GenerarJButtonActionPerformed). After this, we take the word entered by the user and compare the text on each page using the stripper provided by pdfbox. and if a match is found, we increase the counter. After this, we send the page number and the counter as parameters to generate the CSV with the indicated data.

## Role of Python within the project:

Creating graphs in Python is easier and more effective, so a separate script was created which runs within the main script in order to send the previously generated graphs as parameters. Within this script, the graphs are processed and created, giving the user the option to choose the number of words to be generated.

- General graph:
Graph showing all existing words and their frequency, with the option to choose how many words to analyze.

- Simple Graph:
Graph showing the word ingresed and his frequency on every page.

## Main Reader Window:

<img width="1219" height="788" alt="image" src="https://github.com/user-attachments/assets/370bd432-1679-4d8e-966d-559b7ce5d4b9" />

## Graph Generator Secondary Window:
<p align="center">
<img width="902" height="273" alt="image" src="https://github.com/user-attachments/assets/7e6a320c-977b-4984-aabd-b8b99a959d01" />
</p>
<p align="center">
<img width="413" height="204" alt="image" src="https://github.com/user-attachments/assets/64c10384-a8f6-4b1a-bc3d-3ef63691a2ed" />
</p>

## Graph Example:

<img width="1502" height="861" alt="image" src="https://github.com/user-attachments/assets/b639beb4-1da6-4538-abbb-1ea1bf2ec249" />










