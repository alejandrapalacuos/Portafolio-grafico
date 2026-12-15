import streamlit as st
import streamlit.components.v1 as components
import base64
import os
import re
import glob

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

CARPETA_IMGS = "img_grafico"
CARPETAS_BUSQUEDA = ["img_grafico", "img", ".", "images"]

MAPA_IMAGENES = {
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
    "aurorea_3": "IMG 7023.jpeg",

    # A Blue Moon (2)
    "ablue_1": "IMG_7014.jpeg",
    "ablue_2": "IMG_7015.jpeg",  # cambia si tu 2ª foto tiene otro nombre

    # Ilustración y animación (3)
    "ilust_cartas": "IMG_7026.jpeg",
    "ilust_autos": "IMG_7027.jpeg",
    "ilust_parque": "IMG_7034.jpeg",

    # Artemisa 3D (2)
    "artemisa_1": "IMG_7029.jpeg",
    "artemisa_2": "IMG_7032.jpeg",

    # Miaushield y Arcana
    "miau_1": "IMG_7002.jpeg",
    "arcana_1": "IMG_6990.jpeg",
    "arcana_2": "IMG_6991.jpeg",
}

def buscar_retrato():
    """Busca la foto de perfil en múltiples carpetas y con múltiples nombres posibles."""
    preferidos = [
        "68c0c715-60b8-4ca0-8bb4-819789b368eb.jpeg",
        "68c0c715-60b8-4ca0-8bb4-819789b368eb.jpg",
        "68c0c715-60b8-4ca0-8bb4-819789b368eb.png",
        "retrato.jpeg", "retrato.jpg", "retrato.png",
        "perfil.jpeg", "perfil.jpg", "perfil.png",
        "foto.jpeg", "foto.jpg", "foto.png",
        "IMG_7000.jpeg", "IMG_7000.jpg"
    ]
    for carpeta in CARPETAS_BUSQUEDA:
        if not os.path.isdir(carpeta):
            continue
        # 1. Nombres exactos preferidos
        for nom in preferidos:
            ruta = os.path.join(carpeta, nom)
            if os.path.exists(ruta):
                return ruta
        # 2. Coincidencias por patrón (retrato, perfil, foto, 68c0c715...)
        for patron in ["*68c0c715*", "*retrato*", "*Retrato*", "*perfil*", "*Perfil*", "*foto*", "*Foto*"]:
            matches = glob.glob(os.path.join(carpeta, patron))
            for m in matches:
                if m.lower().endswith((".jpeg", ".jpg", ".png", ".webp")):
                    return m
    return None

def resolver_archivo(nombre, clave=""):
    if clave == "retrato":
        r = buscar_retrato()
        if r:
            return r

    if not nombre:
        return None
    candidatos = [nombre]
    if " " in nombre:
        candidatos.append(nombre.replace(" ", "_"))
    if "_" in nombre:
        candidatos.append(nombre.replace("_", " "))
    base, ext = os.path.splitext(nombre)
    if not ext:
        for e in [".jpeg", ".jpg", ".png", ".JPG", ".PNG"]:
            candidatos.append(base + e)

    for carpeta in CARPETAS_BUSQUEDA:
        if not os.path.isdir(carpeta):
            continue
        for cand in candidatos:
            ruta = os.path.join(carpeta, cand)
            if os.path.exists(ruta):
                return ruta
        # Búsqueda flexible sin distinguir mayúsculas
        for f in os.listdir(carpeta):
            if f.lower() == nombre.lower() or f.lower().replace(" ", "_") == nombre.lower().replace(" ", "_"):
                return os.path.join(carpeta, f)
    return None

def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    ext = os.path.splitext(image_path)[1].lower()
    if ext == ".png":
        mime = "image/png"
    elif ext == ".webp":
        mime = "image/webp"
    else:
        mime = "image/jpeg"
    return f"data:{mime};base64,{encoded}"

def procesar_html(archivo_html):
    with open(archivo_html, "r", encoding="utf-8") as file:
        html_content = file.read()

    def reemplazar_imagen(match):
        clave = match.group(1)
        nombre_archivo = MAPA_IMAGENES.get(clave, "")
        ruta = resolver_archivo(nombre_archivo, clave)
        if ruta:
            b64 = get_base64_image(ruta)
            return f'src="{b64}"'
        print(f"⚠️ No encontrada imagen para '{clave}' ({nombre_archivo})")
        return 'data-missing="true"'

    return re.sub(r'src="img_grafico/([^"]+)"', reemplazar_imagen, html_content)

if os.path.exists("index_grafico.html"):
    html_final = procesar_html("index_grafico.html")
    components.html(html_final, height=6800, scrolling=True)
else:
    st.error("❌ No se encontró index_grafico.html en esta carpeta.")
