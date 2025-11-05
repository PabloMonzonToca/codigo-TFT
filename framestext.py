# Lista de números proporcionados
numeros = [
    516, 552, 604, 702, 968, 1484, 2241, 3066, 3380, 3829, 4103, 4165, 4254, 4316, 4438, 4497, 4566, 4711, 4834, 4885, 4930, 4966, 6302, 6505, 6566, 6957, 7369, 7909, 9134, 9345, 11360
]

# Crear y abrir el archivo para escritura
with open("comandos.txt", "w") as archivo:
    for numero in numeros:
        numero_str = f"{numero:05d}"  # Asegura que el número tenga 5 dígitos
        comando = (
            f"python samurai/labelimgprueba/frames.py "
            f".\\LasCanteras\\Train2022\\5\\videos\\00005_{numero_str}.mp4 "
            f".\\LasCanteras\\Train2022\\5\\videos\\00005_{numero_str} "
        )
        archivo.write(comando + "; ")

print("Archivo 'comandos.txt' creado correctamente.")