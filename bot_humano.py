import os
import time
import random
import subprocess
import json
import cv2
import numpy as np

class BotHumano:
    def __init__(self, config_path='config.json'):
        self.load_config(config_path)
        self.state = "LOBBY"
        self.template_path = "templates/victory.png"
        print("[*] Bot Humano Inteligente Iniciado")

    def load_config(self, path):
        with open(path, 'r') as f:
            self.config = json.load(f)

    def adb_capture(self):
        # Captura la pantalla del dispositivo
        # Asegúrate de tener permisos de almacenamiento en Android
        subprocess.run(["adb", "shell", "screencap", "-p", "/sdcard/screen.png"])
        subprocess.run(["adb", "pull", "/sdcard/screen.png", "screen.png"])
        return cv2.imread("screen.png")

    def find_image(self, template_file, threshold=0.8):
        # Busca una imagen (template) en la captura actual
        screen = self.adb_capture()
        if screen is None: 
            print("[!] Error: No se pudo capturar la pantalla.")
            return False
        
        template = cv2.imread(template_file)
        if template is None:
            print(f"[!] Error: No se encontró la plantilla en {template_file}")
            return False
        
        res = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)
        
        if max_val >= threshold:
            print(f"[+] Imagen encontrada: {template_file} (Confianza: {max_val:.2f})")
            return max_loc
        return False

    def adb_tap(self, x, y):
        # Humanización de coordenadas: añade un pequeño error aleatorio
        offset_x = random.randint(-10, 10)
        offset_y = random.randint(-10, 10)
        final_x = x + offset_x
        final_y = y + offset_y
        
        print(f"[>] Tapping: ({final_x}, {final_y})")
        subprocess.run(["adb", "shell", "input", "tap", str(final_x), str(final_y)])

    def human_wait(self, min_sec=1.5, max_sec=3.5):
        # Espera aleatoria para no parecer un bot
        wait_time = random.uniform(min_sec, max_sec)
        print(f"[#] Esperando {wait_time:.2f}s...")
        time.sleep(wait_time)

    def run(self):
        try:
            while True:
                if self.state == "LOBBY":
                    print("--- Estado: LOBBY ---")
                    coords = self.config['buttons']['start_battle']
                    self.adb_tap(coords['x'], coords['y'])
                    self.human_wait(2, 4)
                    self.state = "SELECCION_FASE"

                elif self.state == "SELECCION_FASE":
                    print("--- Estado: SELECCION_FASE ---")
                    coords = self.config['buttons']['confirm_phase']
                    self.adb_tap(coords['x'], coords['y'])
                    self.human_wait(5, 8) 
                    self.state = "EN_COMBATE"

                elif self.state == "EN_COMBATE":
                    print("--- Estado: EN_COMBATE (Buscando Final) ---")
                    # Intenta detectar si el combate terminó cada 10 segundos
                    # Debes guardar una captura de la pantalla de victoria como victory.png
                    if self.find_image("templates/victory.png"):
                        print("[!] Combate finalizado detectado.")
                        self.state = "RESULTADOS"
                    else:
                        print("[.] El combate sigue en curso... reintentando en 10s.")
                        time.sleep(10)

                elif self.state == "RESULTADOS":
                    print("--- Estado: RESULTADOS ---")
                    coords = self.config['buttons']['next_button']
                    self.adb_tap(coords['x'], coords['y'])
                    self.human_wait(3, 5)
                    self.state = "LOBBY"

        except KeyboardInterrupt:
            print("\n[!] Bot detenido por el usuario.")

if __name__ == "__main__":
    bot = BotHumano()
    bot.run()
