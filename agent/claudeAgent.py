import anthropic
import pandas as pd
from docx import Document
import json
import os
from dotenv import load_dotenv
from io import BytesIO
from openai import OpenAI


load_dotenv()

api_key = os.getenv("gemini_api_key")

class Agent:
    def __init__(self):
        self.model = "gemini-2.5-flash"
        self.max_tokens = 8000
        self.temperature = 0.7

    def analizar_excel_con_claude(self, archivo_excel):
        # Leer el Excel desde el objeto UploadedFile de Streamlit
        df = pd.read_excel(archivo_excel)
        
        datos_resumen = {
            "columnas": df.columns.tolist(),
            "filas": len(df),
            "primeras_filas": df.head(10).to_dict(),
            "estadisticas": df.describe().to_dict()
        }
        
        #cliente = anthropic.Anthropic(api_key=claude_api_key)
        client = OpenAI(
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            api_key=api_key,
        )
        mensaje = client.chat.completions.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{
                "role": "user",
                "content": f"""Analiza estos datos de Excel y proporciona un informe profesional completo con:

                1. **Resumen General**: Descripción de los datos y contexto
                2. **Insights Principales**: Hallazgos más importantes y patrones detectados
                3. **Tendencias Identificadas**: Análisis de tendencias y correlaciones
                4. **Recomendaciones**: Acciones sugeridas basadas en el análisis

                Datos del archivo Excel:
                {json.dumps(datos_resumen, ensure_ascii=False, indent=2)}

                Proporciona un análisis detallado y profesional. Usa encabezados claros y explica cada punto a profundidad."""
            }]
        )
        analisis = mensaje.choices[0].message.content.strip()
        #analisis = mensaje.content[0].text
        
        # Crear documento Word
        doc = Document()
        doc.add_heading('Análisis de Datos', 0)
        
        for linea in analisis.split('\n'):
            if linea.strip():
                doc.add_paragraph(linea)
        
        # Guardar en BytesIO en lugar de archivo físico
        archivo_bytes = BytesIO()
        doc.save(archivo_bytes)
        archivo_bytes.seek(0)  # Importante: volver al inicio del stream
        
        return archivo_bytes