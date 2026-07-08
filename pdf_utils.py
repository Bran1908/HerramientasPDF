from pypdf import PdfReader

def obtener_numero_paginas(ruta_pdf):
    lector = PdfReader(ruta_pdf)
    cantidad = len(lector.pages)
    return cantidad