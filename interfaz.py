import customtkinter as ctk
from tkinter import filedialog

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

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

    def seleccionar_pdf(self):

        archivo= filedialog.askopenfilename(
            title="Seleccionar un PDF",
            filetypes=[
                ("Archivos PDF", "*.pdf")
            ]
        )

        if archivo:

            self.archivo_entry.delete(0, "end")

            self.archivo_entry.insert(0, archivo)