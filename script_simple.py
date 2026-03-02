import schedule
import subprocess
import time
import sys

def apagar_equipo():
    print("⏰ ¡Hora de dormir! Ejecutando apagado...")
 
    subprocess.run(["shutdown", "/s", "/f", "/t", "0"], shell=True)

hora_apagado = "23:30"
schedule.every().day.at(hora_apagado).do(apagar_equipo)

print(f"🚀 Script activo. El PC se apagará automáticamente a las {hora_apagado}.")
print("Presiona Ctrl+C para cancelar el programa.")

try:
    while True:
        schedule.run_pending()
        time.sleep(1) 
except KeyboardInterrupt:
    print("\n🚫 Programa detenido por el usuario.")
    sys.exit()
