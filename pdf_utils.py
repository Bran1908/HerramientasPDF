import os
from pypdf import PdfReader,PdfWriter

def obtener_numero_paginas(ruta_pdf):
    lector = PdfReader(ruta_pdf)
    cantidad = len(lector.pages)
    return cantidad

def crear_carpeta_salida(ruta_pdf):
    carpeta = os.path.dirname(ruta_pdf)
    nombre_archivo = os.path.basename(ruta_pdf)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]
    carpeta_salida = os.path.join(
        carpeta,
        nombre_sin_extension
    )
    return carpeta_salida

def separar_pdf(ruta_pdf,carpeta_salida):

    try:

        if not os.path.exists(carpeta_salida):
            os.makedirs(carpeta_salida)

        lector = PdfReader(ruta_pdf)
        nombre_base = os.path.splitext(
        os.path.basename(ruta_pdf)
    )[0]

        for numero,pagina in enumerate(lector.pages,start=1):
            escritor = PdfWriter()
            escritor.add_page(pagina)

            nombre_archivo=(
                f"{carpeta_salida}/{nombre_base}_{numero:03}.pdf"
            )

            with open(nombre_archivo, "wb") as archivo:
                escritor.write(archivo)

        return True,"PDF separado correctamente"
    
    except Exception as error:
        print(error)
        return False,"No se puede procesar el PDF"