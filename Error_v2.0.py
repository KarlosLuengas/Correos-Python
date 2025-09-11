
#############################
#                           #
# Mostrar todos los errores #
#                           #
#############################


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
        self.geometry("200x250")
        self.attributes("-topmost", 1)
        self.paused = False
        self.insert_header = False  
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Presiona el botón para reanudar:")
        self.label.pack(pady=10)
        self.resume_button = tk.Button(self, text="Reanudar", command=self.resume_processing)
        self.resume_button.pack(pady=5)
        self.header_button = tk.Button(self, text="Insertar Encabezado", command=self.toggle_header)
        self.header_button.pack(pady=5)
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

    def toggle_header(self):
        self.insert_header = not self.insert_header
        if self.insert_header:
            self.header_button.config(text="Desactivar Encabezado")
        else:
            self.header_button.config(text="Insertar Encabezado")

    def start_processing_thread(self):
        processing_thread = threading.Thread(target=self.process_failures)
        processing_thread.start()

    def process_failures(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(self.process_failures_async())

    async def process_failures_async(self):
        time.sleep(2)
        fallidos = r'C:\Users\auxsistemas\Desktop\Karlos\Reportes de correos\error.xlsx'
        texto_copiado = pyperclip.paste()
        parrafos = texto_copiado.split('\n')
        tabla = []
        current_paragraph = ""
        terminaciones_significado = {
            "error-codes": "el mensaje de error 421 4.7.0 [TSS04] indica que los correos electrónicos enviados desde la dirección IP se han retrasado temporalmente debido a un alto volumen inesperado o quejas de usuarios.",
            "delivery information": "el servidor de correo electrónico al que intentaste enviar un mensaje ha limitado temporalmente su capacidad para aceptar correos provenientes de tu dirección IP debido a problemas de reputación.",
            "no such host": "indica que no se pudo encontrar ningún registro MX para el dominio rafael.gmail.com, y además, no se pudo resolver el nombre de dominio rafael.gmail.com a una dirección IP específica",
            "gsmtp": "el mensaje de error indica que el destinatario no puede recibir el correo electrónico debido a que su bandeja de entrada está llena y se necesita liberar espacio antes de que puedan recibir nuevos mensajes.",
            "[Stage: DeliverMessage]": "Este mensaje de error indica que el intento de entrega de correo electrónico ha fallado porque el buzón del destinatario está lleno.",
            "mailbox unavailable": "el mensaje de error indica que el correo electrónico no se pudo entregar porque la dirección de correo electrónico de destino no está disponible."
        }

        for parrafo in parrafos:
            if "Failed:" in parrafo or "Will retry in" in parrafo or "ESP" in parrafo:
                if current_paragraph:
                    start_name_index = current_paragraph.find("CFDI")
                    end_name_index = current_paragraph.find("periodo") + len("periodo")
                    name_text = current_paragraph[start_name_index:end_name_index].strip()
                    
                    for terminacion, significado in terminaciones_significado.items():
                        if terminacion in current_paragraph:
                            error_text = significado
                            break

                    else:
                        error_text = "No se pudo determinar el significado del error"

                    start_fecha_index = current_paragraph.find("Fecha de envío:")
                    end_fecha_index = current_paragraph.find("-0000") + len("-0000")
                    fecha_error = current_paragraph[start_fecha_index:end_fecha_index].strip().replace("Fecha de envío:", "")
                    fila = [error_text, fecha_error, name_text]
                    tabla.append(fila)

                current_paragraph = parrafo

            else:
                current_paragraph += "\n" + parrafo

        if current_paragraph:
            if "Failed:" in current_paragraph or "Will retry in" in current_paragraph or "ESP" in current_paragraph:
                start_name_index = current_paragraph.find("CFDI")
                end_name_index = current_paragraph.find("periodo") + len("periodo")
                name_text = current_paragraph[start_name_index:end_name_index].strip()
                for terminacion, significado in terminaciones_significado.items():
                    if terminacion in current_paragraph:
                        error_text = significado
                        break

                else:
                    error_text = "No se pudo determinar el significado del error"
                start_fecha_index = current_paragraph.find("Fecha de envío:")
                end_fecha_index = current_paragraph.find("-0000") + len("-0000")
                fecha_error = current_paragraph[start_fecha_index:end_fecha_index].strip().replace("Fecha de envío:", "")
                fila = [error_text, fecha_error, name_text]
                tabla.append(fila)

        os.startfile(fallidos)
        time.sleep(5)


        if self.insert_header:
            encabezado = ["Error", "Fecha de Error", "Nombre"]
            pyperclip.copy('\t'.join(encabezado))
            time.sleep(1)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(1)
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
