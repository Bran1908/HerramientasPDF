from pdf_utils import obtener_numero_paginas


archivo = r"C:\Users\Brandon GP\Documents\SF MAYO.pdf"


paginas = obtener_numero_paginas(archivo)


print("El PDF tiene", paginas, "páginas")