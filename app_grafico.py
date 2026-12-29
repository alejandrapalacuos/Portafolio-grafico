import streamlit as st
import streamlit.components.v1 as components
import base64
import os
import re
import json
import unicodedata

st.set_page_config(
    page_title="María Alejandra Palacios · Portafolio Diseño Gráfico",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        header, #MainMenu, footer { visibility: hidden !important; }
        html, body, .stApp, [data-testid="stAppViewContainer"],
        [data-testid="stVerticalBlock"], [data-testid="stVerticalBlockBorderWrapper"],
        .block-container {
            width: 100% !important;
            max-width: 100% !important;
            padding: 0 !important;
            margin: 0 !important;
            overflow-x: hidden !important;
        }
        iframe {
            width: 100% !important;
            min-width: 0 !important;
            display: block !important;
            border: none !important;
            height: 100vh !important;
            height: 100dvh !important;
        }
    </style>
""", unsafe_allow_html=True)

CARPETAS_BUSQUEDA = ["img_grafico", "img", ".", "images"]

MAPA_IMAGENES = {
    "retrato": "68c0c715-60b8-4ca0-8bb4-819789b368eb.jpeg",
    "col_italia_1": "Diseño sin título - 1.png",
    "col_italia_2": "Diseño sin título - 2.png",
    "aphra_1": "IMG_7016.jpeg",
    "aphra_2": "IMG_7017.jpeg",
    "aphra_3": "IMG_7018.jpeg",
    "aurorea_1": "IMG_7020.jpeg",
    "aurorea_2": "IMG_7022.jpeg",
    "aurorea_3": "IMG 7023.jpeg",
    "ablue_1": "IMG_7014.jpeg",
    "ablue_2": "IMG_7015.jpeg",
    "ablue_historia1": "historia1.png",
    "ablue_historia2": "historia2.png",
    "ablue_historia3": "historia3.png",
    "ablue_post1": "post1.png",
    "ablue_post2": "post2.png",
    "ablue_post3": "post3.png",
    "ilust_cartas": "IMG_7026.jpeg",
    "ilust_autos": "IMG_7027.jpeg",
    "ilust_parque": "IMG_7034.jpeg",
    "artemisa_1": "IMG_7029.jpeg",
    "artemisa_2": "IMG_7032.jpeg",
    "miau_1": "IMG_7002.jpeg",
    "arcana_1": "IMG_6990.jpeg",
    "arcana_2": "IMG_6991.jpeg",
    "arcana_3": "IMG_6992.jpeg",
    "arcana_4": "IMG_6994.jpeg",
}

def norm(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "", texto.lower())

def listar_imagenes():
    vistas = set()
    archivos = []
    for carpeta in CARPETAS_BUSQUEDA:
        if not os.path.isdir(carpeta):
            continue
        for nombre in os.listdir(carpeta):
            if not nombre.lower().endswith((".jpeg", ".jpg", ".png", ".webp")):
                continue
            ruta = os.path.join(carpeta, nombre)
            if ruta not in vistas:
                vistas.add(ruta)
                archivos.append(ruta)
    return archivos

def buscar_retrato(archivos):
    for ruta in archivos:
        base = os.path.basename(ruta)
        n = norm(os.path.splitext(base)[0])
        if ("68c0c715" in n or "retrato" in n or "perfil" in n
                or n in ("foto", "avatar", "yo", "maria", "mariaalejandra")):
            return ruta
    return None

def resolver_archivo(nombre, clave, archivos):
    if clave == "retrato":
        r = buscar_retrato(archivos)
        if r:
            return r
    if not nombre:
        return None
    objetivo = norm(nombre)
    objetivo_sin_ext = norm(os.path.splitext(nombre)[0])
    for ruta in archivos:
        base = os.path.basename(ruta)
        if norm(base) == objetivo or norm(os.path.splitext(base)[0]) == objetivo_sin_ext:
            return ruta
    if clave.startswith("col_italia"):
        numero = clave[-1]
        for ruta in archivos:
            base_norm = norm(os.path.splitext(os.path.basename(ruta))[0])
            if ("disenosintitulo" in base_norm or "sintitulo" in base_norm) and base_norm.endswith(numero):
                return ruta
    for ruta in archivos:
        base_norm = norm(os.path.splitext(os.path.basename(ruta))[0])
        if objetivo_sin_ext and len(base_norm) > 3:
            if objetivo_sin_ext in base_norm or base_norm in objetivo_sin_ext:
                return ruta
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

    archivos = listar_imagenes()

    # 1) Reemplazar src estáticos del timeline/portada
    def reemplazar_imagen(match):
        clave = match.group(1)
        nombre_archivo = MAPA_IMAGENES.get(clave, "")
        ruta = resolver_archivo(nombre_archivo, clave, archivos)
        if ruta:
            return f'src="{get_base64_image(ruta)}"'
        print(f"⚠️ No encontrada imagen estática '{clave}' ({nombre_archivo})")
        return 'data-missing="true"'

    html_content = re.sub(r'src="img_grafico/([^"]+)"', reemplazar_imagen, html_content)

    # 2) Construir IMG_DATA para el modal dinámico
    img_data = {}
    for clave, nombre in MAPA_IMAGENES.items():
        ruta = resolver_archivo(nombre, clave, archivos)
        if ruta:
            img_data[clave] = get_base64_image(ruta)
        else:
            print(f"⚠️ No encontrada imagen (modal) '{clave}' ({nombre})")

    # 3) Inyectar IMG_DATA justo después de la primera etiqueta <script>
    inyeccion = "<script>window.IMG_DATA = " + json.dumps(img_data) + ";"
    if "<script>" in html_content:
        html_content = html_content.replace("<script>", inyeccion, 1)
    else:
        print("⚠️ No se encontró <script> en el HTML")
    print(f"✅ IMG_DATA inyectado con {len(img_data)} imágenes")

    return html_content

if os.path.exists("index_grafico.html"):
    html_final = procesar_html("index_grafico.html")
    components.html(html_final, height=900, scrolling=True)
else:
    st.error("❌ No se encontró index_grafico.html en esta carpeta.")
