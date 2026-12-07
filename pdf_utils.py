from csv import reader
import os
from tkinter import filedialog
from pypdf import PdfReader,PdfWriter

def obtener_numero_paginas(ruta_pdf):
    lector = PdfReader(ruta_pdf)
    cantidad = len(lector.pages)
    return cantidad

def crear_carpeta_salida(ruta_pdf,numero_inicial):
    lector = PdfReader(ruta_pdf)
    cantidad_paginas = len(lector.pages)
    numero_final = (
        numero_inicial + cantidad_paginas - 1
    )
    carpeta = os.path.dirname(ruta_pdf)
    nombre_archivo = os.path.basename(ruta_pdf)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]
    nombre_con_numeracion = f"{nombre_sin_extension:03}_{numero_inicial:03}-{numero_final:03}"
    carpeta_salida = os.path.join(
        carpeta,
        nombre_con_numeracion,
    )
    return carpeta_salida

def separar_pdf(ruta_pdf,carpeta_salida,numero_inicial):

    try:

        if not os.path.exists(carpeta_salida):
            os.makedirs(carpeta_salida)

        lector = PdfReader(ruta_pdf)
        nombre_base = os.path.splitext(
        os.path.basename(ruta_pdf)
    )[0]
        
        numero_archivo = numero_inicial

        for pagina in lector.pages:
            escritor = PdfWriter()
            escritor.add_page(pagina)

            nombre_archivo=(
                f"{carpeta_salida}/{numero_archivo:03}_{nombre_base}.pdf"
            )

            with open(nombre_archivo, "wb") as archivo:
                escritor.write(archivo)
                
            numero_archivo += 1

        return True,"PDF separado correctamente"
    
    except Exception as error:
        print(error)
        return False,"No se puede procesar el PDF"

def unir_pdfs(lista_paginas,ruta_salida):
    try:
        escritor = PdfWriter()
        for ruta_pdf,numero_pagina in lista_paginas:
            lector= PdfReader(ruta_pdf)
            paginas = lector.pages[numero_pagina]
            escritor.add_page(paginas)

        with open(ruta_salida, "wb") as archivo_salida:
            escritor.write(archivo_salida)
            
        os.startfile(ruta_salida)

        return True,"PDF unido con exito."
            
    except Exception as error:
            print(error)
            return False,"No se puede unir el PDF"


                
            
