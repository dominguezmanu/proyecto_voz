import sounddevice as sd
import soundfile as sf

fs = 16000
duracion = 3

print("Grabando...")
audio = sd.rec(int(duracion * fs), samplerate=fs, channels=1, device=13, blocking=True)
sf.write("prueba.wav", audio, fs)
print("Guardado")
##print('Grabando 3 segundos...')
##audio = sd.rec(int(3*44100), samplerate=44100, channels=1)
##sd.wait()
##sf.write('prueba.wav', audio, 44100)
##print('guardado')
