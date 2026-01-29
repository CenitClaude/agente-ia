import os
import streamlit as st
from agent.claudeAgent import Agent

st.set_page_config(
    page_title="Agente IA",
    page_icon="🤖",
)

class Gui:
    def __init__(self):
        self.file = None
        self.types = [".xlsx", ".xlsm", ".xlsb", ".xls", ".csv", ".txt"]

    def run(self):
        agent = Agent()
        st.title("Agente IA")
        st.header('Cargue su archivo excel para generar el informe', divider="grey")
        self.file = st.file_uploader('Subir archivo', type=self.types)

        if self.file is not None:
            st.success('Archivo subido exitosamente!')

            if st.button('Generar reporte'):
                with st.spinner("Generando informe...", show_time=True):
                    try:
                        file2download = agent.analizar_excel_con_claude(self.file)
                        st.success('Informe creado exitosamente')
                        
                        # Obtener nombre base del archivo sin extensión
                        nombre_base = os.path.splitext(self.file.name)[0]
                        
                        st.download_button(
                            label='Descargar informe Word',
                            data=file2download,
                            file_name=f'{nombre_base}_analisis.docx',
                            mime='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
                        )
                    except Exception as e:
                        st.error(f'Error al generar el informe: {str(e)}')