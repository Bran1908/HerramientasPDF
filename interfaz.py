import customtkinter as ctk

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

        boton= ctk.CTkButton(
            self,
            text="Salir",
            command=self.destroy
        )

        boton.pack(pady=20)