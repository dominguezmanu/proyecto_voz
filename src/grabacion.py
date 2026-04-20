import sounddevice as sd
import soundfile as sf
import numpy as np
import noisereduce as nr

# Constantes globales
FS = 16000
DURACION = 3
DEVICE = 13
RUTA_TEMP = "temp_usuario.wav"


def grabar():
    """Graba audio del microfono y lo guarda en archivo temporal"""
    print("Grabando...")
    audio = sd.rec(
        int(DURACION * FS),
        samplerate=FS,
        channels=1,
        device=DEVICE,
        blocking=True
    )
    # sd.rec devuelve array 2D, lo convertimos a 1D
    audio = audio.flatten()
    print("Grabacion terminada.")
    return audio


def reducir_ruido(audio):
    """Aplica reduccion de ruido a la señal"""
    # Usa los primeros 0.5 segundos como muestra de ruido de fondo
    muestra_ruido = audio[:int(0.5 * FS)]
    audio_limpio = nr.reduce_noise(
        y=audio,
        sr=FS,
        y_noise=muestra_ruido
    )
    return audio_limpio


def guardar(audio, ruta=RUTA_TEMP):
    """Guarda el audio en un archivo wav"""
    sf.write(ruta, audio, FS)
    print(f"Guardado en {ruta}")


def grabar_y_guardar():
    """Funcion principal: graba, limpia y guarda"""
    audio = grabar()
    audio = reducir_ruido(audio)
    guardar(audio)
    return RUTA_TEMP