import streamlit as st
import streamlit.components.v1 as components
import base64
import os
import re

# ============================================================
# CONFIGURACIÓN DE STREAMLIT
# ============================================================
st.set_page_config(
    page_title="María Alejandra Palacios · Portafolio Diseño Gráfico",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        header {visibility: hidden;}
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            border: none;
            width: 100%;
            height: 100vh;
        }
    </style>
""", unsafe_allow_html=True)

# ============================================================
# MAPA DE IMÁGENES
# Aquí relacionas la clave que usa el HTML con el archivo real
# de tu carpeta (ej. "IMG_7002.jpeg") sin necesidad de renombrarlo.
# Si aún no tienes una imagen, déjala como "" y saldrá un marco lindo.
# ============================================================
CARPETA_IMGS = "img_grafico"  # O usa "img" si prefieres la misma carpeta

MAPA_IMAGENES = {
    # Retrato
    "retrato": "68c0c715-60b8-4ca0-8bb4-819789b368eb.jpeg",

    # A Blue Moon
    "ablue_1": "IMG_7100.jpeg",  # Reemplaza por el nombre real de tu foto
    "ablue_2": "IMG_7101.jpeg",
    "ablue_3": "IMG_7102.jpeg",

    # Aurorea (Editorial)
    "aurorea_1": "IMG_7103.jpeg",
    "aurorea_2": "IMG_7104.jpeg",
    "aurorea_3": "IMG_7105.jpeg",
    "aurorea_4": "IMG_7106.jpeg",

    # Aphra
    "aphra_1": "IMG_7107.jpeg",
    "aphra_2": "IMG_7108.jpeg",
    "aphra_3": "IMG_7109.jpeg",

    # Colombia x Italia
    "col_italia_1": "IMG_7110.jpeg",
    "col_italia_2": "IMG_7111.jpeg",
    "col_italia_3": "IMG_7112.jpeg",
    "col_italia_4": "IMG_7113.jpeg",
    "col_italia_5": "IMG_7114.jpeg",
    "col_italia_6": "IMG_7115.jpeg",
    "col_italia_7": "IMG_7116.jpeg",
    "col_italia_8": "IMG_7117.jpeg",

    # Artemisa 3D
    "artemisa_1": "IMG_7118.jpeg",
    "artemisa_2": "IMG_7119.jpeg",
    "artemisa_3": "IMG_7120.jpeg",
    "artemisa_4": "IMG_7121.jpeg",

    # Ilustración y animación
    "ilust_parque": "IMG_7122.jpeg",
    "ilust_autos": "IMG_7123.jpeg",
    "ilust_cartas": "IMG_7124.jpeg",

    # Miaushield (Etiqueta)
    "miau_1": "IMG_7002.jpeg",

    # Arcana (Marca e interfaz)
    "arcana_1": "IMG_6990.jpeg",
    "arcana_2": "IMG_6991.jpeg",
}

def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        ext = os.path.splitext(image_path)[1].lower()
        mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
        return f"data:{mime};base64,{encoded}"
    except FileNotFoundError:
        return ""

def procesar_html(archivo_html):
    with open(archivo_html, "r", encoding="utf-8") as file:
        html_content = file.read()

    # Reemplaza src="img_grafico/KEY" por el Base64 real
    def reemplazar_imagen(match):
        clave = match.group(1)
        nombre_archivo = MAPA_IMAGENES.get(clave, "")
        if nombre_archivo:
            ruta = os.path.join(CARPETA_IMGS, nombre_archivo)
            if os.path.exists(ruta):
                b64 = get_base64_image(ruta)
                if b64:
                    return f'src="{b64}" data-loaded="true"'
        return 'data-missing="true"'

    html_procesado = re.sub(r'src="img_grafico/([^"]+)"', reemplazar_imagen, html_content)
    return html_procesado

# --- RENDERIZADO ---
if os.path.exists("index_grafico.html"):
    html_final = procesar_html("index_grafico.html")
    components.html(html_final, height=5200, scrolling=True)
else:
    st.error("❌ No se encontró index_grafico.html en esta carpeta.")
