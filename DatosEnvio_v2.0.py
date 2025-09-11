
###########################
#                         #
# Mostrar todos los datos #
#                         #
###########################


import tkinter as tk
import pyautogui
import time
import pyperclip
import os
import asyncio
import threading

class Fallido(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Copiar Fallidos")
        self.geometry("200x200")
        self.attributes("-topmost", 1)
        self.paused = False
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Presiona el botón para reanudar:")
        self.label.pack(pady=10)
        self.resume_button = tk.Button(self, text="Reanudar", command=self.resume_processing)
        self.resume_button.pack(pady=5)
        self.quit_button = tk.Button(self, text="Salir", command=self.quit)
        self.quit_button.pack(pady=5)

    def resume_processing(self):
        if not self.paused:
            self.resume_button.config(text="Pausado")
            self.paused = True
            self.start_processing_thread()
        else:
            self.resume_button.config(text="Reanudar")
            self.paused = False

    def start_processing_thread(self):
        processing_thread = threading.Thread(target=self.process_failures)
        processing_thread.start()

    def process_failures(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(self.process_failures_async())

    async def process_failures_async(self):
        time.sleep(2)
        fallidos = r'C:\Users\auxsistemas\Desktop\Karlos\Reportes de correos\fallo.xlsx'
        texto_copiado = pyperclip.paste()
        palabra = "De:"
        parrafos = texto_copiado.split(palabra)
        tabla = []

        for parrafo in parrafos:
            if "failed" in parrafo:
                de = parrafo.split('\n')[0].strip()
                para = parrafo.split('\n')[1].replace("Para:", "").strip()
                asunto = parrafo.split('\n')[2].replace("Asunto:", "").strip()
                fecha_envio = parrafo.split('\n')[3].replace("Fecha de envío:", "").strip()
                estatus = "failed"
                fila = [de, para, asunto, fecha_envio, estatus]
                tabla.append(fila)

        os.startfile(fallidos)
        time.sleep(5)
        encabezado = ["De", "Para", "Asunto", "Fecha", "Estatus"]
        pyperclip.copy('\t'.join(encabezado))
        time.sleep(2)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('down')

        for fila in tabla:
            if not self.paused:
                break
            pyperclip.copy('\t'.join(map(str, fila)))
            time.sleep(1)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(1)
            pyautogui.press('down')
            time.sleep(1)
            await asyncio.sleep(0)

if __name__ == "__main__":
    app = Fallido()
    app.mainloop()
