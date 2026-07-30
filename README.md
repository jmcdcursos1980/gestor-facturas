# Gestor de Facturas con IA

## 📋 Descripción
Sistema inteligente que extrae automáticamente los datos de facturas a partir de imágenes o PDFs, utilizando inteligencia artificial (Gemini) y los guarda directamente en un archivo Excel listo para usar.

## 🎯 ¿Qué hace?
- Lee **imágenes (.jpg, .png)** y **PDFs** de facturas
- Identifica y extrae: **número, fecha, cliente, RUT, monto y detalle**
- Guarda los datos en **Excel (.xlsx)** con un solo clic
- No necesita plantillas ni configuración previa
- Ideal para empresas que reciben muchas facturas y quieren automatizar su registro

## 🧠 Tecnología
- **Gemini AI** (Google) para leer y entender imágenes
- **Python 3.12+**
- **Tkinter** para seleccionar archivos
- **OpenPyXL** para generar Excel

## 📦 Instalación

```bash
git clone https://github.com/jmcdcursos1980/gestor-facturas.git
cd gestor-facturas
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
⚙️ Configuración
Copia el archivo .env.ejemplo como .env

Agrega tu API Key de Google Gemini

🚀 Cómo usar
Ejecuta: python gestor_facturas.py

Selecciona la imagen o PDF de la factura

El sistema analiza el documento y extrae los datos

Los datos se guardan automáticamente en facturas.xlsx

📊 Ejemplo de salida en Excel
Numero factura  	Fecha	  Cliente	     cedula	   Monto	    Detalle
004367	         25/01/2013	  el nombre 	00000000	300,16	factureros magicos

No requiere conocimientos técnicos

Funciona con facturas impresas, escaneadas o fotografiadas

100% local (los datos no se almacenan en la nube)

Ideal para contadores, administradores y emprendedores

📄 Licencia
MIT

👤 Autor
jmcdcursos
Jose Maestre