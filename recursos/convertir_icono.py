from PIL import Image

imagen = Image.open("recursos/icono.png")

imagen.save(
    "recursos/icono.ico",
    format="ICO",
    sizes=[
        (16,16),
        (24,24),
        (32,32),
        (48,48),
        (64,64),
        (128,128),
        (256,256)
    ]
)

print("Icono convertido correctamente.")