import tkinter as tk
import random
import time
import pyautogui
import math
import sys
import ctypes # Librería para detectar teclas a bajo nivel
from PIL import Image, ImageTk, ImageDraw

# --- CONFIGURACIÓN ---
# FAILSAFE: Si mueves el mouse a la esquina superior izquierda, se cierra.
pyautogui.FAILSAFE = True 

class InvasiónCalva:
    def __init__(self):
        self.root = tk.Tk()
        
        # --- ANTI-CIERRE ---
        self.root.protocol("WM_DELETE_WINDOW", self.castigo_por_intentar_cerrar)
        
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()

        # Configuración ventana invisible
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        try:
            self.root.wm_attributes('-transparentcolor', 'black')
        except:
            pass

        # --- GENERADOR DE CALVO ---
        self.width = 150
        self.height = 150
        self.img_tk = self.generar_calvo_vectorial()

        self.label = tk.Label(self.root, image=self.img_tk, bg='black', bd=0)
        self.label.pack()

        # Posición
        self.x = self.screen_width // 2
        self.y = self.screen_height // 2
        
        # Estados
        self.robando_cursor = False
        self.contador_robo = 0
        
        # Contador para la tecla ESC
        self.tiempo_presionando_esc = 0
        
        # Arrancar
        self.actualizar_posicion()
        self.game_loop()
        
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            pass

    def generar_calvo_vectorial(self):
        """Dibuja al calvo en memoria"""
        img = Image.new('RGB', (self.width, self.height), (0, 0, 0))
        draw = ImageDraw.Draw(img)
        # Cabeza
        draw.ellipse([10, 10, 140, 140], fill='#ffccaa', outline='white')
        # Ojos desorbitados
        draw.ellipse([30, 40, 60, 70], fill='white')
        draw.ellipse([40, 50, 50, 60], fill='black')
        draw.ellipse([90, 40, 120, 70], fill='white')
        draw.ellipse([100, 50, 110, 60], fill='black')
        # Boca gritando
        draw.ellipse([50, 90, 100, 130], fill='black')
        # Cejas enfadadas
        draw.line([30, 30, 60, 45], fill='black', width=3)
        draw.line([90, 45, 120, 30], fill='black', width=3)
        return ImageTk.PhotoImage(img)

    def castigo_por_intentar_cerrar(self):
        self.lanzar_horda_ventanas(cantidad=10)

    def safe_run(self, func, *args):
        try:
            func(*args)
        except:
            pass

    def cerrar_ventana_activa(self):
        self.safe_run(pyautogui.hotkey, 'alt', 'f4')

    def vibrar_mouse(self):
        off_x = random.randint(-8, 8)
        off_y = random.randint(-8, 8)
        self.safe_run(pyautogui.moveRel, off_x, off_y)

    def lanzar_horda_ventanas(self, cantidad=20):
        for i in range(cantidad):
            tiempo_espera = i * 100 
            self.root.after(tiempo_espera, self.crear_popup_calvo)

    def crear_popup_calvo(self):
        try:
            top = tk.Toplevel(self.root)
            top.overrideredirect(True)
            top.attributes('-topmost', True)
            
            w = random.randint(300, 500)
            h = random.randint(100, 200)
            x = random.randint(0, self.screen_width - w)
            y = random.randint(0, self.screen_height - h)
            top.geometry(f"{w}x{h}+{x}+{y}")
            
            colors = ['red', 'blue', 'yellow', 'lime', 'magenta', 'cyan']
            bg = random.choice(colors)
            fg = 'black' if bg != 'black' else 'white'
            
            msg = tk.Label(top, text="¡¡ CALVOOOO !!\n>:D >:D >:D", 
                          bg=bg, fg=fg, font=("Comic Sans MS", 24, "bold"))
            msg.pack(expand=True, fill='both')
            
            def parpadear_popup():
                try:
                    current = msg.cget('bg')
                    new = random.choice([c for c in colors if c != current])
                    msg.config(bg=new)
                    top.after(100, parpadear_popup)
                except:
                    pass
            
            parpadear_popup()
            top.after(2000, top.destroy)
        except:
            pass

    def comprobar_salida_emergencia(self):
        """Comprueba si ESC está presionado globalmente"""
        # 0x1B es el código virtual para la tecla ESC
        # GetAsyncKeyState funciona aunque la ventana no tenga foco
        if ctypes.windll.user32.GetAsyncKeyState(0x1B) & 0x8000:
            self.tiempo_presionando_esc += 1
            # Si se mantiene presionado ~1.5 segundos (35 frames aprox)
            if self.tiempo_presionando_esc > 35:
                print("SALIDA DE EMERGENCIA ACTIVADA")
                self.root.destroy()
                sys.exit()
        else:
            self.tiempo_presionando_esc = 0

    def comportamiento(self):
        mx, my = pyautogui.position()
        dist = math.hypot(mx - self.x, my - self.y)
        if dist == 0: dist = 1

        if self.robando_cursor:
            cx = self.x + self.width // 2
            cy = self.y + self.height // 2
            self.safe_run(pyautogui.moveTo, cx, cy)
            
            self.contador_robo -= 1
            if self.contador_robo <= 0:
                self.robando_cursor = False
                self.x = random.randint(100, self.screen_width - 200)
                self.y = random.randint(100, self.screen_height - 200)
        else:
            if dist < 200: 
                speed = 35 
                self.x += ((mx - self.x) / dist) * speed
                self.y += ((my - self.y) / dist) * speed
                
                if dist < 50:
                    self.robando_cursor = True
                    self.contador_robo = 70 
            else:
                self.x += random.randint(-40, 40)
                self.y += random.randint(-40, 40)
                
                if random.random() < 0.25:
                    self.vibrar_mouse()

    def actualizar_posicion(self):
        self.x = max(0, min(self.x, self.screen_width - self.width))
        self.y = max(0, min(self.y, self.screen_height - self.height))
        try:
            self.root.geometry(f'{int(self.width)}x{int(self.height)}+{int(self.x)}+{int(self.y)}')
        except:
            pass

    def game_loop(self):
        try:
            # 1. Chequeo de seguridad (ESC)
            self.comprobar_salida_emergencia()

            # 2. Comportamiento normal
            self.comportamiento()
            self.actualizar_posicion()

            r = random.random()
            if r < 0.005: 
                self.cerrar_ventana_activa()
            elif r < 0.02:
                self.lanzar_horda_ventanas(cantidad=20)

        except Exception:
            pass
        
        self.root.after(40, self.game_loop)

if __name__ == "__main__":
    # Recuerda cambiar esto a 60 segundos si es para la broma final
    time.sleep(1) 
    InvasiónCalva()