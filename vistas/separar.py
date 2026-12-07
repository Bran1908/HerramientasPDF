import os
import threading
from tkinter import filedialog
import customtkinter as ctk 
from pdf_utils import (obtener_numero_paginas,
separar_pdf,
crear_carpeta_salida,
)

class VistaSeparar(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master)

        self.ruta_pdf = ""
        self.carpeta_salida = "" 

    #TITULO DEL METODO
        titulo=ctk.CTkLabel(
            self,
            text="Separar PDF",
            font=("Arial",20,"bold")
        )
        titulo.pack(pady=20)

    #PAGINAS COMIENZAN EN...
        numero_label = ctk.CTkLabel(
            self,
            text="Numeracion Inicial del nombre del archivo:"
        )
        numero_label.pack(pady=20) 

    #NUMERO SELECCIONADO
        self.numero_entry = ctk.CTkEntry(
            self,
            width=40
        )
        self.numero_entry.pack(pady=5)
        self.numero_entry.insert(0,"1")

    #ARCHIVO SELECCIONADO
        self.archivo_entry= ctk.CTkEntry(
                self,
                width=450
            )
        self.archivo_entry.pack(pady=20)

    #BOTON PARA BUSCAR UN ARCHIVO PDF
        boton_buscar= ctk.CTkButton(
                self,
                text="Buscar PDF",
                command=self.seleccionar_pdf
            )
        boton_buscar.pack(pady=20)

    #BOTON PARA DIVIDIR EL ARCHIVO PDF
        boton_dividir = ctk.CTkButton(
            self,
            text="Dividir PDF",
            command=self.dividir_pdf
        )
        boton_dividir.pack(pady=20)

    #BOTON PARA ABIRIR LA CARPETA DONDE SE GUARDO EL ARCHIVO
        boton_abrir = ctk.CTkButton(
            self,
            text="Abrir Carpeta",
            command=self.abrir_carpeta
        )
        boton_abrir.pack(pady=20)

    #EN QUE PASO DEL PROCESO SE ENCUENTRA
        self.estado_label = ctk.CTkLabel(
            self,
            text="Estado: esperando archivo..."
        )
        self.estado_label.pack(pady=20)

    def seleccionar_pdf(self):

        archivo= filedialog.askopenfilename(
            title="Seleccionar un PDF",
            filetypes=[
            ("Archivos PDF", "*.pdf")
            ]
        )

        if archivo:
            self.ruta_pdf = archivo

            self.archivo_entry.delete(0, "end")

            self.archivo_entry.insert(0, archivo)

            paginas=obtener_numero_paginas(archivo)

        self.estado_label.configure(
                text=f"El PDF tiene {paginas} paginas"
            )

    def dividir_pdf(self):

        print("Entrando a dividir PDF")

        if self.ruta_pdf:

            print("Ruta seleccionada:", self.ruta_pdf)

            self.estado_label.configure(
                text="Separando PDF..."
            )

            hilo = threading.Thread(
                target=self.ejecutar_separacion
            )

            hilo.start()

        else:

            self.estado_label.configure(
                text="Selecciona un PDF primero"
            )   


    def ejecutar_separacion(self):

        self.numero_inicial = int(
            self.numero_entry.get()
        )

        self.carpeta_salida = crear_carpeta_salida(self.ruta_pdf,self.numero_inicial)        

        resultado,mensaje = separar_pdf(
            self.ruta_pdf,
            self.carpeta_salida,
            self.numero_inicial
        )

        self.estado_label.configure(
            text = mensaje
        )

    def abrir_carpeta(self):
        if self.carpeta_salida and os.path.exists(self.carpeta_salida):
            os.startfile(self.carpeta_salida)
        else:
            self.estado_label.configure(
                text="No hay carpeta para abrir"
            )

    