import os
import webbrowser
import serial
import time

# Configuracion del ESP32
PUERTO_SERIAL = "/dev/ttyUSB0"  # cambia si tu ESP32 aparece en otro puerto
BAUDRATE = 9600


def abrir_audacity():
    print("Abriendo Audacity...")
    os.system("audacity &")


def abrir_terminal():
    print("Abriendo terminal...")
    # Ubuntu usa gnome-terminal, ajustar si usan otro escritorio
    os.system("gnome-terminal &")


def abrir_youtube():
    print("Abriendo YouTube...")
    webbrowser.open("https://www.youtube.com")


def mover_servo():
    print("Enviando señal al ESP32...")
    try:
        esp32 = serial.Serial(PUERTO_SERIAL, BAUDRATE, timeout=2)
        time.sleep(2)  # esperar a que el ESP32 inicialice
        esp32.write(b'S')  # enviamos la letra S como señal
        time.sleep(1)
        esp32.close()
        print("Señal enviada al servo.")
    except serial.SerialException as e:
        print(f"Error conectando al ESP32: {e}")


# Diccionario que mapea cada comando a su funcion
ACCIONES = {
    "audacity": abrir_audacity,
    "terminal": abrir_terminal,
    "youtube":  abrir_youtube,
    "servo":    mover_servo
}


def ejecutar_accion(comando):
    """Recibe el nombre del comando y ejecuta la accion correspondiente"""
    if comando in ACCIONES:
        ACCIONES[comando]()
    else:
        print(f"Comando no reconocido: {comando}")