import pyautogui
import time

# Intervalo de 10 minutos en segundos
intervalo = 10  

print("Script iniciado. Presionará 'space' cada 10 minutos.")

try:
    while True:
        pyautogui.press('space')  # Presiona la tecla espacio
        print("Tecla 'space' presionada.")
        time.sleep(intervalo)     # Espera 10 minutos
except KeyboardInterrupt:
    print("Script detenido por el usuario.")
