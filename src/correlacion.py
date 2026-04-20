import numpy as np
import soundfile as sf


def cargar_audio(ruta):
    audio, fs = sf.read(ruta)
    return audio, fs


def normalizar(señal):
    maximo = np.max(np.abs(señal))
    if maximo == 0:
        # evitar division por cero
        return señal  
    return señal / maximo


def igualar_longitud(señal1, señal2):
    largo1 = len(señal1)
    largo2 = len(señal2)
    if largo1 < largo2:
        señal1 = np.pad(señal1, (0, largo2 - largo1))
    elif largo2 < largo1:
        señal2 = np.pad(señal2, (0, largo1 - largo2))
    return señal1, señal2


def correlacionar(patron, usuario):
    patron = normalizar(patron)
    usuario = normalizar(usuario)
    patron, usuario = igualar_longitud(patron, usuario)
    correlacion = np.correlate(patron, usuario, mode='full')
    return np.max(np.abs(correlacion))


def identificar_comando(ruta_usuario, patrones):
    """
    ruta_usuario: ruta al wav grabado por el usuario
    patrones: diccionario {'nombre': 'ruta/al/patron.wav'}
    retorna: nombre del comando con mayor correlacion
    """
    usuario, _ = cargar_audio(ruta_usuario)
    resultados = {}

    for nombre, ruta in patrones.items():
        patron, _ = cargar_audio(ruta)
        puntaje = correlacionar(patron, usuario)
        resultados[nombre] = puntaje
        print(f"  {nombre}: {puntaje:.4f}")

    mejor = max(resultados, key=resultados.get)
    return mejor