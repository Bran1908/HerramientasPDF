import os
import threading
from tkinter import filedialog
from pdf_utils import unir_pdfs

import customtkinter as ctk


class VistaUnir(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master)

        self.lista_pdfs = [] 

        titulo=ctk.CTkLabel(
            self,
            text="Unir PDFs",
            font=("Arial",20,"bold")
        )

        titulo.pack(pady=20)

        #BOTON PARA BUSCAR ARCHIVOS PDF
        boton_buscar= ctk.CTkButton(
                self,
                text="Buscar PDFs",
                command=self.seleccionar_pdfs, 
            )
        boton_buscar.pack(pady=20)

        self.frame_lista = ctk.CTkFrame(
            self,
        )
        self.frame_lista.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        boton_unir=ctk.CTkButton(
            self,
            text="Unir",
            command=self.unir_pdf
        )
        boton_unir.pack(pady=20)

        #EN QUE PASO DEL PROCESO SE ENCUENTRA
        self.estado_label = ctk.CTkLabel(
            self,
            text="Estado: esperando archivo..."
        )
        self.estado_label.pack(pady=20)



    def seleccionar_pdfs(self):
        archivo= filedialog.askopenfilenames(
            title="Seleccionar los PDFs",
            filetypes=[
            ("Archivos PDF", "*.pdf")
            ]
        )
        for ruta in archivo:
            if ruta in self.lista_pdfs:
                estado =f"El archivo {os.path.basename(ruta)} ya se encuentra agregado"
            else:
                self.lista_pdfs.append(ruta)
                estado= f"{len(self.lista_pdfs)} elementos seleccionados"
        self.mostrar_lista()
        self.estado_label.configure(
                            text= estado
                        )

    def mostrar_lista(self):
        for each in self.frame_lista.winfo_children():
            each.destroy()

        for each in self.lista_pdfs:
            ruta = os.path.basename(each)

            ruta_frame = ctk.CTkFrame(
                self.frame_lista
            )

            ruta_frame.pack(
                fill="x",
                pady=5
            )

            ruta_frame.grid_columnconfigure(0, weight=1)

            ruta_label = ctk.CTkLabel(
                ruta_frame,
                text=ruta
            )
            ruta_label.grid(row=0, column=0, sticky="w")


            boton_eliminar = ctk.CTkButton(
                ruta_frame,
                text="Borrar",
                command=lambda ruta=each: self.eliminar_pdf(ruta)
            )
            boton_eliminar.grid(row=0, column=1,padx=2)

            boton_subir = ctk.CTkButton(
                ruta_frame,
                text="Subir",
                command=lambda ruta=each: self.subir_pdf(ruta)

            )
            boton_subir.grid(row=0,column=2,padx=2)

            boton_bajar = ctk.CTkButton(
                ruta_frame,
                text="Bajar",
                command=lambda ruta=each: self.bajar_pdf(ruta)
            )
            boton_bajar.grid(row=0,column=3,padx=2)

    def eliminar_pdf(self,ruta):
        if ruta in self.lista_pdfs:
            self.lista_pdfs.remove(ruta)
            self.mostrar_lista()

    def subir_pdf(self,ruta):
        if ruta in self.lista_pdfs:
            indice = self.lista_pdfs.index(ruta)
            if indice >0:
                self.lista_pdfs[indice],self.lista_pdfs[indice-1] = self.lista_pdfs[indice-1],self.lista_pdfs[indice]
                self.mostrar_lista()
            else:
                self.estado_label.configure(
                                            text= "El archivo se encuentra hasta arriba"
                                        )

    def bajar_pdf(self,ruta):
            if ruta in self.lista_pdfs:
                indice = self.lista_pdfs.index(ruta)
                maximo = len(self.lista_pdfs)-1
                if indice < maximo:
                    self.lista_pdfs[indice],self.lista_pdfs[indice+1] = self.lista_pdfs[indice+1],self.lista_pdfs[indice]
                    self.mostrar_lista()
                else:
                    self.estado_label.configure(
                                                text= "El archivo se encuentra hasta abajo"
                    )

    def unir_pdf(self):
        if self.lista_pdfs:
            ruta_salida = filedialog.asksaveasfilename(
                title="Guardar PDF",
                defaultextension=".pdf",
                filetypes=[
                    ("Archivos PDF", "*.pdf")
                ]
            )
            if ruta_salida:
                if ruta_salida in self.lista_pdfs:

                    self.estado_label.configure(
                        text= "Es el mismo nombre que un archivo seleccionado"
                    )
                else:
                    self.ruta_salida = ruta_salida
                    self.estado_label.configure(
                        text= "Uniendo PDFS...."
                    )
                    hilo = threading.Thread(
                        target=self.ejecutar_union
                    )
                    hilo.start()

    def ejecutar_union(self):
        resultado,mensaje = unir_pdfs(
                    self.lista_pdfs,
                    self.ruta_salida
                )

        self.estado_label.configure(
            text=mensaje
        )
