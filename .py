from cryptography.fernet import Fernet
import os

# Crear los parametros
file_view = os.access("keyText.txt", os.F_OK)
key = Fernet.generate_key()
cipher = Fernet(key)
encript_text = cipher.encrypt(b"keyText.txt")

# Encontrar el archivo
if file_view:
    print("[!] Archivo encontrado")
else:
    try:
        file_found_again = os.listdir(path=".")
        if file_found_again[0] == "keyText.txt":
            try:
                file_found = os.access("keyText.txt", os.F_OK)
            except Exception as e:
                print(f"[!] Error: {e}")
                pass
            pass
    except Exception as e:
        print(f"[!] Error: {e}")
        pass

# Encontrar el keyText.txt
read_file = os.access("keyText.txt", os.R_OK)

# Guardar datos
data_save = []

try:
    # Guardar la contraseña encriptada
    data_save.append(str(key))
    if key in data_save:
        print(data_save)
        print("[!] La llave a sido guardada con exito")
except:
    print("[!] La llave no fue guardada")

# Eliminar el archivo original y crear otro
os.remove("keyText.txt")

file_created = "new_file.txt"
with open(file_created, "w", encoding="utf-8") as file_created:
    # Poner la contraseña encriptada en este nuevo archivo
    file_created.write(str(encript_text))
