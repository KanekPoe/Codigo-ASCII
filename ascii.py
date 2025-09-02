import os

# Esta línea encuentra automáticamente tu carpeta de Escritorio, sin importar tu nombre de usuario.
file_path = os.path.join(os.path.expanduser("~"), "Desktop", "ascii_table.txt")

# Genera la cadena de texto con formato
ascii_string = "Tabla de Caracteres ASCII (1-255):\n"
ascii_string += "====================================\n"

for i in range(1, 256):
    # Saltamos los caracteres de control que no se ven bien en un .txt
    if i < 32 and i not in [9, 10, 13]:
        continue
    
    # Añadimos cada caracter con su código y un salto de línea
    ascii_string += f"Codigo {i}: {chr(i)}\n"

# Escribe toda la cadena al archivo de texto en tu Escritorio
# El encoding 'utf-8' es importante para que guarde bien los símbolos y acentos
try:
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ascii_string)
except Exception as e:
    # Si algo falla, escribirá el error en el archivo
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"Ocurrio un error: {e}")