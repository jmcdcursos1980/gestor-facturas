import os
import json
import tkinter as tk
from tkinter import filedialog
from PIL import Image
from dotenv import load_dotenv
from google import genai
from google.genai import types
from openpyxl import Workbook, load_workbook

# Cargar API Key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

def seleccionar_archivo():
    root = tk.Tk()
    root.withdraw()
    ruta = filedialog.askopenfilename(
        title="Selecciona una factura",
        filetypes=[("Archivos soportados", "*.pdf *.png *.jpg *.jpeg"), ("PDF", "*.pdf"), ("Imagen", "*.png *.jpg *.jpeg")]
    )
    return ruta

def extraer_datos_con_gemini(ruta_imagen):
    imagen = Image.open(ruta_imagen)

    prompt = """
    Analiza la siguiente imagen de una factura y extrae estos datos:
    - Número de factura
    - Fecha (formato dia/mes/año)
    - Nombre del cliente
    - RUT o cédula del cliente
    - Monto total (solo el número)
    - Descripción de productos o servicios

    Devuelve SOLO un JSON válido, sin texto adicional, con esta estructura:
    {
      "numero": "...",
      "fecha": "...",
      "cliente": "...",
      "rut": "...",
      "monto": "...",
      "detalle": "..."
    }
    """

    config = types.GenerateContentConfig(temperature=0.2, max_output_tokens=1500)
    respuesta = client.models.generate_content(
        model="gemini-flash-latest",
        contents=[prompt, imagen],
        config=config
    )
    return respuesta.text

def guardar_excel(datos, archivo_salida='facturas.xlsx'):
    if not os.path.exists(archivo_salida):
        wb = Workbook()
        ws = wb.active
        ws.append(['Numero', 'Fecha', 'Cliente', 'RUT', 'Monto', 'Detalle'])
    else:
        wb = load_workbook(archivo_salida)
        ws = wb.active

    ws.append([
        datos.get('numero', ''),
        datos.get('fecha', ''),
        datos.get('cliente', ''),
        datos.get('rut', ''),
        datos.get('monto', ''),
        datos.get('detalle', '')
    ])
    wb.save(archivo_salida)

def limpiar_respuesta(texto):
    texto = texto.strip()
    if '```json' in texto:
        texto = texto.split('```json')[1].split('```')[0].strip()
    elif '```' in texto:
        texto = texto.split('```')[1].split('```')[0].strip()
    return texto

if __name__ == "__main__":
    ruta = seleccionar_archivo()
    if not ruta:
        print("No seleccionaste ningún archivo.")
    else:
        print("Enviando imagen a Gemini...")
        respuesta = extraer_datos_con_gemini(ruta)
        print("\nRespuesta de Gemini:\n", respuesta)

        try:
            texto_limpio = limpiar_respuesta(respuesta)
            datos = json.loads(texto_limpio)
            guardar_excel(datos)
            print("\nDatos guardados en facturas.xlsx")
        except Exception as e:
            print(f"No se pudo parsear la respuesta como JSON: {e}")