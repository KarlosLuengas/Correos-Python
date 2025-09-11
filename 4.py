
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

        #tiempo de 2 segundos
        time.sleep(2)

        #se declara la variable que es igual a la ruta donde se pondra el texto
        fallidos = r'C:\Users\auxsistemas\Desktop\Karlos\Reportes de correos\error.xlsx'

        #se declara la variable para la funcion que llama al texto de la papelera
        texto_copiado = pyperclip.paste()

        #variable que es igual a la funcion para separar por parrafos el texto
        parrafos = texto_copiado.split('\n')

        #se manda a llamar a la lista tabla que es igual a un objeto vacio
        tabla = []

        #se declara un parrafo vacio
        current_paragraph = ""

        # Diccionario de terminaciones de error y sus significados correspondientes
        terminaciones_significado = {
            "error-codes": "el mensaje de error 421 4.7.0 [TSS04] indica que los correos electrónicos enviados desde la dirección IP se han retrasado temporalmente debido a un alto volumen inesperado o quejas de usuarios.",
            "delivery information": "el servidor de correo electrónico al que intentaste enviar un mensaje ha limitado temporalmente su capacidad para aceptar correos provenientes de tu dirección IP debido a problemas de reputación.",
            "no such host": "indica que no se pudo encontrar ningún registro MX para el dominio rafael.gmail.com, y además, no se pudo resolver el nombre de dominio rafael.gmail.com a una dirección IP específica",
            "gsmtp": "el mensaje de error indica que el destinatario no puede recibir el correo electrónico debido a que su bandeja de entrada está llena y se necesita liberar espacio antes de que puedan recibir nuevos mensajes.",
            "[Stage: DeliverMessage]": "Este mensaje de error indica que el intento de entrega de correo electrónico ha fallado porque el buzón del destinatario está lleno.",
            "mailbox unavailable": "el mensaje de error indica que el correo electrónico no se pudo entregar porque la dirección de correo electrónico de destino no está disponible."
        }

        #se declara la funcion FOR para un ciclo con la condicion si el parrafo esta dentro de parrafos 
        for parrafo in parrafos:
            
            #funcion IF donde si se cumple la condicion si failed o will retry in esta dentro 
            #del parrafo ejecuta la funcion
            if "Failed:" in parrafo or "Will retry in" in parrafo or "ESP" in parrafo:

                # IF que forma el parrafo actual con el nombre, error y la fecha 
                if current_paragraph:

                    # Nombre
                    #se declaran las variables para que se separe el texto con los delimitadores en cada 
                    #parrafo
                    start_name_index = current_paragraph.find("CFDI")
                    end_name_index = current_paragraph.find("periodo") + len("periodo")
                    name_text = current_paragraph[start_name_index:end_name_index].strip()

                    # Error
                    # Buscar la terminación del error
                    for terminacion, significado in terminaciones_significado.items():
                        if terminacion in current_paragraph:
                            error_text = significado
                            break
                    else:
                        error_text = "No se pudo determinar el significado del error"

                    # Fecha
                    #se declaran las variables para que se separe el texto con los delimitadores en cada 
                    #parrafo
                    start_fecha_index = current_paragraph.find("Fecha de envío:")
                    end_fecha_index = current_paragraph.find("-0000") + len("-0000")
                    fecha_error = current_paragraph[start_fecha_index:end_fecha_index].strip().replace("Fecha de envío:", "")
                    
                    #se declara la variable para poner en una formacion de lista las variables de 
                    #error, fecha y nombre 
                    fila = [error_text, fecha_error, name_text]
                    
                    #se agrega la fila al final de la lista tabla 
                    tabla.append(fila)
                
                #se declara que el parrafo actual es igual al parrafo
                current_paragraph = parrafo

            # si no cumple la condicion no se insertara el parrafo 
            else:
                current_paragraph += "\n" + parrafo

        # en esta parte es el mismo proceso pero es para verificar si 
        #hay un párrafo final pendiente
        if current_paragraph:
            if "Failed:" in current_paragraph or "Will retry in" in current_paragraph or "ESP" in current_paragraph:
                # Nombre
                start_name_index = current_paragraph.find("CFDI")
                end_name_index = current_paragraph.find("periodo") + len("periodo")
                name_text = current_paragraph[start_name_index:end_name_index].strip()

                # Error
                # Buscar la terminación del error
                for terminacion, significado in terminaciones_significado.items():
                    if terminacion in current_paragraph:
                        error_text = significado
                        break
                    
                else:
                    error_text = "No se pudo determinar el significado del error"

                # Fecha
                start_fecha_index = current_paragraph.find("Fecha de envío:")
                end_fecha_index = current_paragraph.find("-0000") + len("-0000")
                fecha_error = current_paragraph[start_fecha_index:end_fecha_index].strip().replace("Fecha de envío:", "")

                fila = [error_text, fecha_error, name_text]
                tabla.append(fila)

        #se ejecuta la funcion para abrir el archivo de excel dentro de la variable fallidos
        os.startfile(fallidos)

        #espera 5 segundos para abrir el archivo
        time.sleep(5)


        #este es el codigo del encabezado
        #-------------------------------------------------------------------------------------------------
        #se declara una varible lista para el emcabezado
        encabezado = ["Error", "Fecha de Error", "Nombre"]

        #se manda a llamar la funsion para copiar el encabezado
        pyperclip.copy('\t'.join(encabezado))

        #tiempo de 1 segundo para copiarlo
        time.sleep(1)

        #se ejecuta la funcion para reconocer y realizar un comando de teclas
        pyautogui.hotkey('ctrl', 'v')

        #tiempo de 1 segundo despues de pegarlo
        time.sleep(1)

        #se realiza la funcion para el comando de flecha hacia abajo
        pyautogui.press('down')
        #-------------------------------------------------------------------------------------------------
        #se declara un ciclo FOR con la condicion si fila esta dentro de tabla
        for fila in tabla:
            if not self.paused:
                break
            #se realiza la copia de todos los parrafos dentro de la fila
            pyperclip.copy('\t'.join(map(str, fila)))

            #tiempo de 1 segundo para que el programa procese toda la fila
            time.sleep(1)

            #pegar la fila 
            pyautogui.hotkey('ctrl', 'v')

            #tiempo de 1 segundo despues de copiar 
            time.sleep(1)

            #se realiza la funcion para el comando de flecha hacia abajo
            pyautogui.press('down')
            #tiempo de 1 segundo antes de reptir el ciclo
            time.sleep(1)
            await asyncio.sleep(0)
if __name__ == "__main__":
    app = Fallido()
    app.mainloop()
