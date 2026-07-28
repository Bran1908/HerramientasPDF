from tkinter import filedialog

import customtkinter as ctk 

class VistaUnir(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master)

        titulo=ctk.CTkLabel(
            self,
            text="Unir PDFs",
            font=("Arial",20,"bold")
        )

        titulo.pack(pady=20)

        #BOTON PARA BUSCAR UN ARCHIVO PDF
        boton_buscar= ctk.CTkButton(
                self,
                text="Buscar PDF",
                command=self.seleccionar_pdfs
            )
        boton_buscar.pack(pady=20)

   