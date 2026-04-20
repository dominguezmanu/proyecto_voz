from grabacion import grabar_y_guardar
from correlacion import identificar_comando
from acciones import ejecutar_accion

# Patrones pregrabados
PATRONES = {
    "audacity": "patrones/audacity.wav",
    "terminal": "patrones/terminal.wav",
    "youtube":  "patrones/youtube.wav",
    "servo":    "patrones/servo.wav"
}


def main():
    print("=== Reconocimiento de Comandos de Voz ===")
    print("Presiona Enter para grabar tu comando...")
    
    while True:
        input()  # espera que el usuario presione Enter
                 # luego reemplazaremos esto por el boton del ESP32
        
        # Fase 4: grabar audio del usuario
        ruta_audio = grabar_y_guardar()
        
        # Fase 3: identificar comando
        print("\nComparando con patrones...")
        comando = identificar_comando(ruta_audio, PATRONES)
        
        print(f"\nComando detectado: {comando}")
        
        # Fase 5: ejecutar accion
        ejecutar_accion(comando)
        
        print("\n--- Listo para el siguiente comando ---\n")


if __name__ == "__main__":
    main()