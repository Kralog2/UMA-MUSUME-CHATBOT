"""
Interfaz web en streamlit
"""
import base64
import html
import io
import sys
import warnings
from pathlib import Path

import streamlit as st
from PIL import Image

warnings.filterwarnings("ignore")

RAIZ = Path(__file__).resolve().parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.chatbot import Chatbot  
from src.conocimiento import NOMBRE_ESCENARIO  

AVATAR_PATH = RAIZ / "Avatar.png"

def cargar_avatar_b64():
    if AVATAR_PATH.exists():
        try:
            with open(AVATAR_PATH, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")
        except Exception:
            pass
    return ""

AVATAR_B64 = cargar_avatar_b64()

def avatar_bot():
    try:
        if AVATAR_PATH.exists():
            return Image.open(AVATAR_PATH)
    except Exception:
        pass
    return "🐴"

st.set_page_config(page_title="Profesor Uma Musume", page_icon="🐴", layout="centered")

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800&display=swap');

:root{{
  --verde:#7cc62b;
  --verde-osc:#4fa31c;
  --verde-claro:#eaf7d4;
  --verde-borde:#b9dd8a;
  --naranja:#ffa726;
  --naranja-osc:#f57c16;
  --crema:#f8f4e4;
  --borde-crema:#e4dcc0;
  --sombra-crema:#d9cfa9;
  --texto:#5a4632;
  --gris:#8c8c8c;
}}

.stApp, .stApp p, .stApp label, .stApp button, .stApp textarea,
.stApp div[data-testid="stMarkdownContainer"]{{
  font-family:'M PLUS Rounded 1c','Nunito',sans-serif;
}}
.stApp{{
  background-color:var(--crema);
  background-image:radial-gradient(#eadfb8 1.2px, transparent 1.2px);
  background-size:20px 20px;
  color:var(--texto);
}}
header[data-testid="stHeader"]{{background:transparent;}}
.block-container{{max-width:760px; padding-top:1rem; padding-bottom:6rem;}}

/* Barra de título verde */
.uma-header{{
  background:linear-gradient(#9ddc3f,#6cc31f);
  border-bottom:4px solid var(--verde-osc);
  border-radius:0 0 18px 18px;
  color:#fff;
  text-align:center;
  font-weight:800;
  font-size:1.6rem;
  padding:.7rem 1rem;
  text-shadow:0 2px 0 rgba(0,90,0,.35);
  box-shadow:0 3px 6px rgba(0,0,0,.15);
  margin-bottom:.9rem;
}}

/* Tarjeta de perfil */
.st-key-perfil{{
  background:#fff;
  border:2px solid var(--borde-crema);
  border-radius:18px;
  padding:.9rem;
  box-shadow:0 3px 0 var(--sombra-crema);
  margin-bottom:.9rem;
}}
.uma-profile{{display:flex; gap:1rem; align-items:center;}}
.uma-avatar{{
  position:relative; flex:0 0 auto;
  width:96px; height:96px;
}}
.uma-avatar .uma-face{{
  width:100%; height:100%; border-radius:50%;
  background-image:url('data:image/png;base64,{AVATAR_B64}');
  background-size:cover; background-position:center; background-repeat:no-repeat;
  filter:drop-shadow(0 2px 3px rgba(0,0,0,.25));
}}
.uma-rank{{
  position:absolute; bottom:-4px; right:-10px;
  width:40px; height:40px; border-radius:50%;
  background:linear-gradient(#b9a4ff,#6a8cff);
  border:2px solid #fff;
  color:#fff; font-weight:800; font-size:.85rem;
  display:flex; align-items:center; justify-content:center;
  box-shadow:0 2px 4px rgba(0,0,0,.25);
}}
.uma-name small{{display:block; color:var(--gris); font-size:.8rem; font-weight:700;}}
.uma-name b{{display:block; font-size:1.3rem; color:var(--texto); margin-bottom:.35rem;}}
.uma-ribbon{{
  display:inline-block;
  background:linear-gradient(#ffc04d,#f5891f);
  border:2px solid #fff1c2;
  border-radius:6px;
  color:#fff; font-weight:800; font-size:.95rem;
  padding:.2rem 1.2rem;
  text-shadow:0 1px 0 rgba(150,70,0,.5);
}}

/* Fila de estadísticas (etiqueta verde + valor) */
.uma-stats{{display:grid; grid-template-columns:repeat(4,1fr); gap:.4rem; margin-top:.8rem;}}
.uma-stat .lbl{{
  background:linear-gradient(#8bd04a,#62b52a);
  color:#fff; font-weight:800; font-size:.75rem; text-align:center;
  border-radius:10px 10px 0 0; padding:.2rem .3rem;
}}
.uma-stat .val{{
  background:#fff; border:2px solid var(--verde-borde); border-top:none;
  border-radius:0 0 10px 10px;
  color:#e8741a; font-weight:800; font-size:.95rem; text-align:center;
  padding:.25rem .3rem;
  white-space:nowrap; overflow:hidden; text-overflow:ellipsis;
}}

/* Pestañas */
.stTabs [data-baseweb="tab-list"]{{
  gap:0; background:#fff;
  border:2px solid var(--verde); border-radius:12px; overflow:hidden;
  margin-bottom:.7rem;
}}
.stTabs [data-baseweb="tab"]{{
  flex:1; justify-content:center; height:2.6rem;
  background:transparent; color:var(--verde-osc);
}}
.stTabs [data-baseweb="tab"] p{{color:inherit; font-weight:800; margin:0;}}
.stTabs [aria-selected="true"]{{background:linear-gradient(#8bd04a,#62b52a); color:#fff;}}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"]{{display:none;}}

/* Burbujas de chat */
div[data-testid="stChatMessage"]{{
  background:#fff;
  border:2px solid var(--borde-crema);
  border-radius:16px;
  padding:.7rem .9rem;
  box-shadow:0 2px 0 var(--sombra-crema);
}}
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]),
div[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]){{
  background:var(--verde-claro);
  border-color:var(--verde-borde);
  box-shadow:0 2px 0 #a7cf75;
}}

/* Botones naranjas con forma de píldora */
div.stButton > button{{
  background:linear-gradient(#ffb74d,var(--naranja-osc));
  color:#fff; font-weight:800;
  border:2px solid #fff1c2; border-radius:999px;
  padding:.4rem 1.2rem;
  box-shadow:0 3px 0 #c75f0a;
  text-shadow:0 1px 0 rgba(150,70,0,.5);
}}
div.stButton > button:hover{{filter:brightness(1.07); color:#fff; border-color:#fff1c2;}}
div.stButton > button:active{{transform:translateY(2px); box-shadow:0 1px 0 #c75f0a; color:#fff;}}
div.stButton > button:focus-visible{{outline:3px solid var(--verde-osc); outline-offset:2px; color:#fff;}}

/* Campo de texto: el contenedor exterior ES la píldora; todo lo de dentro queda transparente */
div[data-testid="stChatInput"]{{
  background:#fff !important;
  border:2.5px solid var(--verde) !important;
  border-radius:999px !important;
  box-shadow:0 3px 0 var(--verde-osc) !important;
  padding:.15rem .5rem .15rem 1.1rem !important;
  overflow:hidden !important;
}}
div[data-testid="stChatInput"]:focus-within{{
  border-color:var(--verde-osc) !important;
  box-shadow:0 0 0 4px rgba(124,198,43,.28), 0 3px 0 var(--verde-osc) !important;
}}
div[data-testid="stChatInput"] div,
div[data-testid="stChatInput"] textarea{{
  background:transparent !important;
  background-color:transparent !important;
  border:none !important;
  box-shadow:none !important;
  outline:none !important;
  border-radius:0 !important;
}}
div[data-testid="stChatInput"] textarea{{color:var(--texto) !important;}}
div[data-testid="stChatInput"] textarea::placeholder{{color:#a79a80 !important; opacity:1;}}
div[data-testid="stChatInput"] button{{
  background:linear-gradient(#8bd04a,#62b52a) !important;
  color:#fff !important;
  border:2px solid #fff !important;
  border-radius:50% !important;
  box-shadow:0 2px 0 var(--verde-osc) !important;
}}
div[data-testid="stChatInput"] button:disabled{{opacity:.45;}}
div[data-testid="stBottom"],
div[data-testid="stBottom"] > div,
div[data-testid="stBottomBlockContainer"]{{background:transparent !important;}}

/* Ayuda */
.uma-help{{
  background:#fff; border:2px solid var(--borde-crema); border-radius:14px;
  padding:.8rem 1rem; box-shadow:0 2px 0 var(--sombra-crema);
}}
.uma-help li{{margin:.2rem 0;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

def meta_inicial():
    return {"intencion": "—", "confianza": None, "fuente": "—", "turnos": 0, "slots": {}, "tema": None}

@st.cache_resource(show_spinner="Cargando el modelo...")
def verificar_modelo():
    faltan = [p for p in ("models/modelo.joblib", "models/metadata.json", "data/responses.csv")
              if not (RAIZ / p).exists()]
    return faltan

faltan = verificar_modelo()
if faltan:
    st.error(
        "Falta el modelo o los datos del chatbot: " + ", ".join(faltan) + ". "
        "Ejecuta primero python -m src.exportar_datos y python -m src.entrenar "
        "desde la raíz del proyecto."
    )
    st.stop()

if "bot" not in st.session_state:
    st.session_state.bot = Chatbot()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "meta" not in st.session_state:
    st.session_state.meta = meta_inicial()

def esc(valor):
    return html.escape(str(valor))

def reiniciar_chat():
    st.session_state.bot.reiniciar()
    st.session_state.messages = []
    st.session_state.meta = meta_inicial()

def leer_contexto(bot):
    ctx = bot.gestor.ctx
    carta = ctx.get("carta")
    if carta and carta in bot.kb.cards.index:
        carta = bot.kb.cards.loc[carta, "card"]
    tema = ctx.get("tema")
    return {
        "turnos": int(ctx.get("turnos", 0)),
        "slots": {
            "personaje": ctx.get("personaje"),
            "card": carta,
            "escenario": NOMBRE_ESCENARIO.get(ctx.get("escenario"), ctx.get("escenario")),
        },
        "tema": tema["titulo"] if tema else None,
    }

def enviar_al_chatbot(prompt):
    bot = st.session_state.bot
    try:
        r = bot.responder(prompt)
    except Exception as e:
        return f"Ocurrió un error al procesar tu mensaje: {e}"
    ctx = leer_contexto(bot)
    st.session_state.meta = {
        "intencion": str(r.intencion).lstrip("_") or "—",
        "confianza": float(r.confianza) if r.confianza is not None else None,
        "fuente": r.origen,
        "turnos": ctx["turnos"],
        "slots": ctx["slots"],
        "tema": ctx["tema"],
    }
    return r.texto

prompt = st.chat_input("Escribe tu consulta...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.spinner("Pensando..."):
        respuesta = enviar_al_chatbot(prompt)
    st.session_state.messages.append({"role": "assistant", "content": respuesta})

st.markdown('<div class="uma-header">Profesor Uma Musume</div>', unsafe_allow_html=True)

meta = st.session_state.meta
conf = meta["confianza"]
conf_txt = f"{conf * 100:.0f}%" if isinstance(conf, (int, float)) else "—"
intencion_txt = str(meta["intencion"]).replace("_", " ")

with st.container(key="perfil"):
    col_info, col_btn = st.columns([4, 1.3], vertical_alignment="center")
    with col_info:
        st.markdown(
            '<div class="uma-profile">'
            '<div class="uma-avatar"><div class="uma-face"></div><span class="uma-rank">A</span></div>'
            '<div class="uma-name">'
            "<small>Tutor académico</small>"
            "<b>Profesor Uma Musume</b>"
            '<span class="uma-ribbon">Listo para ayudarte</span>'
            "</div></div>",
            unsafe_allow_html=True,
        )
    with col_btn:
        if st.button("Nuevo chat", use_container_width=True):
            reiniciar_chat()
            st.rerun()

    st.markdown(
        '<div class="uma-stats">'
        f'<div class="uma-stat"><div class="lbl">Intención</div><div class="val" title="{esc(intencion_txt)}">{esc(intencion_txt)}</div></div>'
        f'<div class="uma-stat"><div class="lbl">Confianza</div><div class="val">{esc(conf_txt)}</div></div>'
        f'<div class="uma-stat"><div class="lbl">Fuente</div><div class="val" title="{esc(meta["fuente"])}">{esc(meta["fuente"])}</div></div>'
        f'<div class="uma-stat"><div class="lbl">Turnos</div><div class="val">{esc(meta["turnos"])}</div></div>'
        "</div>",
        unsafe_allow_html=True,
    )

tab_chat, tab_ayuda = st.tabs(["Chat", "Ayuda"])

with tab_chat:
    if not st.session_state.messages:
        st.info("Escribe tu primera pregunta en el campo de abajo para empezar.")
    for message in st.session_state.messages:
        avatar = avatar_bot() if message["role"] == "assistant" else "🧑‍🎓"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

with tab_ayuda:
    st.markdown(
        '<div class="uma-help"><b>Prueba con preguntas como:</b>'
        "<ul>"
        "<li>Háblame de Gold Ship</li>"
        "<li>¿Qué son las support cards?</li>"
        "<li>¿Y en qué distancia le conviene correr? (el bot recuerda el personaje anterior)</li>"
        "</ul></div>",
        unsafe_allow_html=True,
    )
