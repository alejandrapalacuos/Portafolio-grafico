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
# CARPETA Y MAPA DE IMÁGENES
# Puedes poner las imágenes en "img_grafico" o en la raíz (".")
# ============================================================
CARPETA_IMGS = "img_grafico"

MAPA_IMAGENES = {
    # Retrato (opcional si quieres tu foto en el hero)
    "retrato": "68c0c715-60b8-4ca0-8bb4-819789b368eb.jpeg",

    # Colombia x Italia (2)
    "col_italia_1": "Diseño sin título - 1.png",
    "col_italia_2": "Diseño sin título - 2.png",

    # Aphra (3)
    "aphra_1": "IMG_7016.jpeg",
    "aphra_2": "IMG_7017.jpeg",
    "aphra_3": "IMG_7018.jpeg",

    # Aurorea (3)
    "aurorea_1": "IMG_7020.jpeg",
    "aurorea_2": "IMG_7022.jpeg",
    "aurorea_3": "IMG 7023.jpeg",   # El script también prueba IMG_7023.jpeg

    # A Blue Moon (2)
    "ablue_1": "IMG_7014.jpeg",
    "ablue_2": "IMG_7015.jpeg",     # ⚠️ Cambia aquí si tu segunda foto tiene otro nombre

    # Ilustración y animación (3)
    "ilust_cartas": "IMG_7026.jpeg",   # Prueba también IMG_7026, .jpg, .png
    "ilust_autos": "IMG_7027.jpeg",    # Prueba también IMG_7027, .jpg, .png
    "ilust_parque": "IMG_7034.jpeg",

    # Artemisa 3D (2)
    "artemisa_1": "IMG_7029.jpeg",
    "artemisa_2": "IMG_7032.jpeg",

    # Miaushield y Arcana (de tu entrega anterior)
    "miau_1": "IMG_7002.jpeg",
    "arcana_1": "IMG_6990.jpeg",
    "arcana_2": "IMG_6991.jpeg",
}

def resolver_archivo(nombre):
    """Busca el archivo en CARPETA_IMGS o en la raíz, probando variantes de nombre/extensión."""
    if not nombre:
        return None
    candidatos_nombres = [nombre]
    # Variantes espacio <-> guion bajo
    if " " in nombre:
        candidatos_nombres.append(nombre.replace(" ", "_"))
    if "_" in nombre:
        candidatos_nombres.append(nombre.replace("_", " "))

    # Si no tiene extensión, probar extensiones comunes
    base, ext = os.path.splitext(nombre)
    if not ext:
        for e in [".jpeg", ".jpg", ".png", ".JPG", ".PNG"]:
            candidatos_nombres.append(base + e)

    for carpeta in [CARPETA_IMGS, "."]:
        for cand in candidatos_nombres:
            ruta = os.path.join(carpeta, cand)
            if os.path.exists(ruta):
                return ruta
    return None

def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    ext = os.path.splitext(image_path)[1].lower()
    if ext in [".jpg", ".jpeg"]:
        mime = "image/jpeg"
    elif ext == ".png":
        mime = "image/png"
    else:
        mime = "image/jpeg"
    return f"data:{mime};base64,{encoded}"

def procesar_html(archivo_html):
    with open(archivo_html, "r", encoding="utf-8") as file:
        html_content = file.read()

    def reemplazar_imagen(match):
        clave = match.group(1)
        nombre_archivo = MAPA_IMAGENES.get(clave, "")
        ruta = resolver_archivo(nombre_archivo)
        if ruta:
            b64 = get_base64_image(ruta)
            return f'src="{b64}"'
        print(f"⚠️ No encontrada imagen para '{clave}' ({nombre_archivo})")
        return 'data-missing="true"'

    html_procesado = re.sub(r'src="img_grafico/([^"]+)"', reemplazar_imagen, html_content)
    return html_procesado

# --- RENDERIZADO ---
if os.path.exists("index_grafico.html"):
    html_final = procesar_html("index_grafico.html")
    components.html(html_final, height=5200, scrolling=True)
else:
    st.error("❌ No se encontró index_grafico.html en esta carpeta.")
