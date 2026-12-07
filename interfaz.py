import customtkinter as ctk
import os

from vistas.separar import VistaSeparar 
from vistas.unir import VistaUnir

class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        import os
        print(os.getcwd())
        print(os.path.exists("recursos/icono_separador_pdf.ico"))

        try:
            self.iconbitmap("recursos/icono_separador_pdf.ico")
            print("Icono cargado correctamente")
        except Exception as e:
            print(e)
            
        self.vista_actual= None

        self.title("Herramientas PDF")
        self.geometry("1000x600")

        #title_principal = ctk.CTkLabel(
        #    self,
        #    text="HERAMIENTAS PDF"
        #)
        #title_principal.grid(row=0,pady=15)
        self.grid_columnconfigure(0,weight=1)
        self.grid_columnconfigure(1,weight=3)
        self.grid_rowconfigure(1,weight=0)


        self.frame_menu = ctk.CTkFrame(
            self
        )
        self.frame_menu.grid(row=1,column=0,sticky="nsew",padx=10,pady=10)


        self.frame_contenido = ctk.CTkFrame(
            self
        )
        self.frame_contenido.grid(row=1,column=1,sticky="nsew",padx=10,pady=10)
        

        boton_dividir_main = ctk.CTkButton(
            self.frame_menu,
            text="Separar PDF",
            command=lambda:self.mostrar_vista(VistaSeparar)
        )
        boton_dividir_main.grid(row=2,column=0,pady=30,padx=50)



        boton_unir_main = ctk.CTkButton(
            self.frame_menu,
            text="Unir PDF",
            command=lambda:self.mostrar_vista(VistaUnir)
        )
        boton_unir_main.grid(row=4,column=0,pady=30,padx=50)
        

    def mostrar_vista(self,vista):
        if self.vista_actual is not None:
            self.vista_actual.destroy()
        self.vista_actual = vista(self.frame_contenido)
        self.vista_actual.pack(fill="both",expand=True)

    
        
            
