# Abre el archivo "image.png" en modo lectura binaria ("rb")
# "rb" se usa para leer archivos que NO son texto (imágenes, audio, videos, PDF, etc.)
with open("image.png", "rb") as archivo:

    # Lee TODO el contenido del archivo y lo guarda en la variable "text"
    # El resultado es una secuencia de bytes (no texto legible)
    text = archivo.read()

    # Imprime los bytes leídos. Esto va a mostrar muchos caracteres raros,
    # porque estás imprimiendo datos binarios de una imagen.
    print(text)
