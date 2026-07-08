import customtkinter as ctk
from tkinter import filedialog
from pdf_utils import (obtener_numero_paginas,separar_pdf,crear_carpeta_salida)

class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.ruta_pdf= ""

        self.title("Separador de PDF")
        self.geometry("600x350")

        titulo= ctk.CTkLabel(
            self,
            text="Separador de PDF",
            font=("Arial", 24, "bold")
        )

        titulo.pack(pady=40)

        self.archivo_entry= ctk.CTkEntry(
            self,
            width=450
        )

        self.archivo_entry.pack(pady=20)

        boton= ctk.CTkButton(
            self,
            text="Buscar PDF",
            command=self.seleccionar_pdf
        )

        boton.pack(pady=20)

        boton_dividir = ctk.CTkButton(
            self,
            text="Dividir PDF",
            command=self.dividir_pdf
        )

        boton_dividir.pack(pady=20)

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


            carpeta = crear_carpeta_salida(self.ruta_pdf)
            
            separar_pdf(
                self.ruta_pdf,
                carpeta
            )

            print("Proceso terminado")

            self.estado_label.configure(
                text="PDF separado correctamente"
            )

        else:
            print("No hay PDF seleccionado")
            
            self.estado_label.configure(
                text="Selecciona un PDF primero"
            )


