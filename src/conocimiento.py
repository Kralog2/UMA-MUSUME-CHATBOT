"""
Acceso a la base de datos donde se almacena el conocimiento del bot, se exporta los datos en csv, solo extrae datos que necesita el clasificador
"""
import random
import re
from pathlib import Path

import pandas as pd

from src.preprocesamiento import limpiar, tokenizar

DATA = Path(__file__).resolve().parents[1] / "data"

NOMBRE_ESCENARIO = {"ura_finale": "URA Finale", "unity_cup": "Unity Cup"}
NIVEL_RAREZA = {"SSR": 3, "SR": 2, "R": 1}
STAT_DE_CONOCIMIENTO = {"speed": "Speed", "stamina": "Stamina", "power": "Power", "guts": "Guts", "wit": "Wit"}
STAT_DE_CARTA_K = {"speed (carta)": "Speed", "stamina (carta)": "Stamina", "power (carta)": "Power",
                   "guts (carta)": "Guts", "wit (carta)": "Wit", "pal (carta)": "Pal"}
TRADUCCION = {"turf": "pasto (turf)", "dirt": "tierra (dirt)", "sprint": "Sprint", "mile": "Mile",
              "medium": "Media", "long": "Larga", "front": "Escapista (front runner)",
              "pace": "Líder (pace chaser)", "late": "Cierre (late surger)", "end": "Remate (end closer)"}


def texto_busqueda(texto: str) -> str:
    return " " + " ".join(tokenizar(limpiar(texto))) + " "


def _alias(valor) -> list:
    if pd.isna(valor) or not str(valor).strip():
        return []
    return [a.strip() for a in str(valor).split("|") if a.strip()]


def cargar_nombres(data_dir: Path = DATA) -> list:
    chars = pd.read_csv(Path(data_dir) / "characters.csv")
    cards = pd.read_csv(Path(data_dir) / "cards.csv")
    nombres = list(chars["name"])
    for a in chars["alias"]:
        nombres += _alias(a)
    nombres += [c.split(" (")[0] for c in cards["card"]]
    for a in cards["alias"]:
        nombres += _alias(a)
    return nombres


def cargar_vocabulario_extra(data_dir: Path = DATA) -> list:
    know = pd.read_csv(Path(data_dir) / "knowledge.csv").fillna("")
    palabras = []
    for _, r in know.iterrows():
        palabras += str(r["synonym"]).split("|") + [str(r["name"])]
    races = Path(data_dir) / "races.csv"
    if races.exists():
        r = pd.read_csv(races).fillna("")
        palabras += list(r["carrera"]) + [a for v in r["alias"] for a in str(v).split("|") if a]
    return palabras + ["unity cup", "aoharu hai", "ura finale", "escenario", "escenarios", "habilidades",
                      "diferencias", "caracteristicas", "entrenamiento", "carreras"]


class BaseConocimiento:
    def __init__(self, data_dir: Path = DATA, semilla=None):
        d = Path(data_dir)
        self.rng = random.Random(semilla)
        self.chars = pd.read_csv(d / "characters.csv").set_index("name", drop=False)
        self.know = pd.read_csv(d / "knowledge.csv").fillna("")
        self.cards = pd.read_csv(d / "cards.csv").set_index("card_id", drop=False)
        self.effects = pd.read_csv(d / "cards_effects.csv")
        self.resp = pd.read_csv(d / "responses.csv")
        self.intents = pd.read_csv(d / "intents.csv").fillna("").set_index("intencion", drop=False)
        self.races = pd.read_csv(d / "races.csv").fillna("") if (d / "races.csv").exists() else pd.DataFrame()
        self._carreras = {}
        for _, r in self.races.iterrows():
            for n in [r["carrera"]] + _alias(r["alias"]):
                self._carreras[" ".join(tokenizar(limpiar(n)))] = r["race_id"]

        self._personajes = {}
        for _, r in self.chars.iterrows():
            for n in [r["name"]] + _alias(r["alias"]):
                self._personajes[" ".join(tokenizar(limpiar(n)))] = r["name"]
        self._cartas = {}
        for _, r in self.cards.iterrows():
            for n in [r["card"].split(" (")[0]] + _alias(r["alias"]):
                self._cartas.setdefault(" ".join(tokenizar(limpiar(n))), []).append(r["card_id"])
        self._sinonimos = []
        for i, r in self.know.iterrows():
            for s in str(r["synonym"]).split("|"):
                s = " ".join(tokenizar(limpiar(s)))
                if s:
                    self._sinonimos.append((s, i))
        self._sinonimos.sort(key=lambda x: len(x[0]), reverse=True)

    #funciones para extraer datos
    @staticmethod
    def _buscar(diccionario: dict, texto: str) -> list:
        t = texto_busqueda(texto)
        ocupados, hallados = [], []
        for clave in sorted(diccionario, key=len, reverse=True):
            for m in re.finditer(r"(?<= )" + re.escape(clave) + r"(?= )", t):
                if not any(a < m.end() and m.start() < b for a, b in ocupados):
                    ocupados.append((m.start(), m.end()))
                    hallados.append((m.start(), clave))
        return sorted(hallados)

    def categorias(self, intencion: str) -> set:
        if not intencion or intencion not in self.intents.index:
            return set()
        valor = self.intents.loc[intencion, "categorias_knowledge"]
        return {c for c in str(valor).split("|") if c}

    def respuesta(self, intencion: str, **valores) -> str:
        filas = self.resp[self.resp["intencion"] == intencion]
        fila = filas.iloc[self.rng.randrange(len(filas))]
        oferta = fila.get("oferta", None)
        self.ultima_oferta = oferta if isinstance(oferta, str) and oferta.strip() else None
        plantilla = fila["respuesta"]
        return plantilla.format(**valores) if valores else plantilla

    VACIAS = set("quien quienes cual cuales sobre tiene tienen conoces sabes dime hablame personaje personajes "
                 "umas juego mejor mejores donde como porque cuando".split())

    def buscar_descripcion(self, texto: str) -> list:
        claves = [w for w in texto_busqueda(texto).split() if len(w) >= 5 and w not in self.VACIAS]
        if not claves:
            return []
        hallados = []
        for _, r in self.chars.iterrows():
            frases = re.split(r"(?<=\.)\s+", str(r["descripcion"]))
            for f in frases:
                palabras = texto_busqueda(f).split()
                if all(any(p.startswith(c[:6]) for p in palabras) for c in claves):
                    hallados.append((r["name"], f.strip()))
                    break
        return hallados

    #entidades
    def personajes(self, texto: str) -> list:
        vistos = []
        for _, clave in self._buscar(self._personajes, texto):
            n = self._personajes[clave]
            if n not in vistos:
                vistos.append(n)
        return vistos

    def cartas(self, texto: str) -> list:
        ids = []
        for _, clave in self._buscar(self._cartas, texto):
            for cid in self._cartas[clave]:
                if cid not in ids:
                    ids.append(cid)
        return ids

    def menciona_nombre(self, texto: str) -> list:
        claves = self._buscar({**self._personajes, **{k: k for k in self._cartas}}, texto)
        return [c for _, c in claves]

    def conocimiento(self, texto: str, categorias=None) -> list:
        t = texto_busqueda(texto)
        ocupados, filas = [], []
        for sin, i in self._sinonimos:
            if categorias and self.know.loc[i, "category"] not in categorias:
                continue
            for m in re.finditer(r"(?<= )" + re.escape(sin) + r"(?= )", t):
                tramo = (m.start(), m.end())
                if tramo in ocupados or not any(a < m.end() and m.start() < b for a, b in ocupados):
                    ocupados.append(tramo)
                    if i not in filas:
                        filas.append(i)
        return [self.know.loc[i] for i in filas]

    def evidencia_fila(self, texto: str, fila) -> int:
        t = texto_busqueda(texto)
        return max((len(s) for s in str(fila["synonym"]).split("|") if f" {s} " in t), default=0)

    def evidencia(self, texto: str, categorias) -> int:
        if not categorias:
            return 0
        t = texto_busqueda(texto)
        for sin, i in self._sinonimos:   #se ordena del mas largo al mas corto
            if self.know.loc[i, "category"] in categorias and f" {sin} " in t:
                return len(sin)
        return 0

    #apartado de carreras y años
    ANIOS = ["Junior", "Classic", "Senior"]

    def anio(self, texto: str):
        t = texto_busqueda(texto).replace("ñ", "n")
        patrones = [("Junior", r"junior|primer ano|primero|1er ano|ano 1|1 ano"),
                    ("Classic", r"classic|clasico|clasica|segundo ano|2do ano|ano 2|2 ano"),
                    ("Senior", r"senior|seniors|senor|tercer ano|tercero|ultimo ano|3er ano|ano 3|3 ano")]
        for nombre, patron in patrones:
            m = re.search(r" (antes* del? (?:ano )?)?(?:el )?(?:ano )?(" + patron + r") ", t)
            if m:
                i = self.ANIOS.index(nombre)
                return self.ANIOS[max(i - 1, 0)] if m.group(1) and i > 0 else nombre
        return None

    def carreras_mencionadas(self, texto: str) -> list:
        return [self._carreras[c] for _, c in self._buscar(self._carreras, texto)]

    def carreras_g1(self, anio=None, distancias=None, pistas=None) -> pd.DataFrame:
        r = self.races
        if anio:
            r = r[r["año"].str.contains(anio)]
        if distancias:
            r = r[r["categoria"].isin(distancias)]
        if pistas:
            r = r[r["pista"].isin(pistas)]
        return r

    @staticmethod
    def preferencia_principiante(texto: str) -> bool:
        t = texto_busqueda(texto)
        return bool(re.search(
            r" (nuevo|nueva|novato|novata|principiante|principiantes|empiezo|empezando|acabo de empezar|apenas empiezo|"
            r"pri+mer mazo|primer deck|faciles de conseguir|facil de conseguir|faciles|baratas|iniciales|de inicio|"
            r"no tengo (las |esas |cartas |ninguna )?ssr|sin ssr) ", t))

    def umas_para(self, distancias=(), pistas=(), estilos=()):
        orden = "SABCDEFG"
        crecimiento = {"long": ["sta"], "medium": ["sta", "spd"], "mile": ["spd", "pow"], "sprint": ["spd", "pow"],
                       "dirt": ["pow"], "turf": [], "front": ["spd"], "pace": ["spd"], "late": ["pow"], "end": ["pow"]}
        columnas = list(distancias) + list(pistas) + list(estilos)
        filas = []
        for _, r in self.chars.iterrows():
            letras = [orden.index(r[c]) for c in columnas]
            cumple = all(l <= 1 for l in letras)
            afin = sum(r[f"{s}_growth"] for c in columnas for s in crecimiento.get(c, []))
            filas.append((not cumple, sum(letras), -afin, -int(r["recommended_beginner"]), r["name"]))
        filas.sort()
        cumplen = [f for f in filas if not f[0]]
        elegidas = (cumplen or filas)[:5]
        return [f[-1] for f in elegidas], bool(cumplen)

    @staticmethod
    def escenario(texto: str):
        t = texto_busqueda(texto)
        if re.search(r" (unity cup|unity|aoharu( hai| cup)?|segundo escenario) ", t):
            return "unity_cup"
        if re.search(r" (ura( finale| finals| final)?|primer escenario) ", t):
            return "ura_finale"
        return None

    @staticmethod
    def limite(texto: str):
        t = texto_busqueda(texto)
        if re.search(r" (mlb|limite maximo|nivel maximo|al maximo|maximo nivel|max) ", t):
            return "MLB"
        if re.search(r" sin romper (el )?limite ", t):
            return "0LB"
        m = re.search(r" ([0-4]) ?lb ", t)
        if m:
            return "MLB" if m.group(1) == "4" else f"{m.group(1)}LB"
        return None

    @staticmethod
    def rareza(texto: str):
        t = texto_busqueda(texto)
        for r in ("SSR", "SR"):
            if f" {r.lower()} " in t:
                return r
        if re.search(r" (carta|rareza) r ", t):
            return "R"
        return None

    @staticmethod
    def preferencia_f2p(texto: str) -> bool:
        t = texto_busqueda(texto)
        return bool(re.search(
            r" (f2p|free (to|2) play|gratis|gratuitas?|sin ssr|sin cartas ssr|no tengo (las |todas las |cartas )?ssr|"
            r"solo tengo sr|sin gastar|reemplazos? sr|en lugar de las ssr) ", t))

    def stat_de_carta(self, texto: str):
        for fila in self.conocimiento(texto, categorias={"carta", "stat"}):
            nombre = fila["name"]
            if nombre in STAT_DE_CARTA_K:
                return STAT_DE_CARTA_K[nombre]
            if nombre in STAT_DE_CONOCIMIENTO:
                return STAT_DE_CONOCIMIENTO[nombre]
        return None

    def preferencias_carrera(self, texto: str) -> dict:
        pref = {}
        mapa = {"distancia": {"sprint": "sprint", "mile": "mile", "media": "medium", "larga": "long"},
                "estilo": {"front runner": "front", "pace chaser": "pace", "late surger": "late", "end closer": "end"},
                "pista": {"turf": "turf", "dirt": "dirt"}}
        for fila in self.conocimiento(texto, categorias=set(mapa)):
            pref[fila["category"]] = mapa[fila["category"]][fila["name"]]
        return pref

    #consultas
    def aptitudes(self, nombre: str) -> dict:
        r = self.chars.loc[nombre]
        grupos = {"pistas": ["turf", "dirt"], "distancias": ["sprint", "mile", "medium", "long"],
                  "estilos": ["front", "pace", "late", "end"]}
        salida = {}
        for g, cols in grupos.items():
            a = [c for c in cols if r[c] in ("A", "S")]
            salida[g] = a
            salida[g + "_mejor"] = min(cols, key=lambda c: "SABCDEFG".index(r[c]))
        return salida

    def ficha(self, nombre: str) -> dict:
        r = self.chars.loc[nombre]
        apt = self.aptitudes(nombre)

        def texto(lista, mejor, grupo):
            if lista:
                return ", ".join(TRADUCCION[c] for c in lista)
            return f"ninguna A en {grupo} (su mejor es {TRADUCCION[mejor]}, {r[mejor]})"

        crec = [f"{s.capitalize()} +{int(r[s + '_growth'])}%" for s in ("spd", "sta", "pow", "gut", "wit")
                if r[s + "_growth"] > 0]
        crec = ", ".join(crec).replace("Spd", "Speed").replace("Sta", "Stamina").replace(
            "Pow", "Power").replace("Gut", "Guts") or "sin bonos"
        objetivos = (f"Speed {int(r['spd_goal'])}, Stamina {int(r['sta_goal'])}, Power {int(r['pow_goal'])}, "
                     f"Guts {int(r['gut_goal'])} y Wit {int(r['wit_goal'])}")
        return {
            "personaje": nombre, "descripcion": r["descripcion"],
            "pistas": texto(apt["pistas"], apt["pistas_mejor"], "pista"),
            "distancias": texto(apt["distancias"], apt["distancias_mejor"], "distancia"),
            "estilos": texto(apt["estilos"], apt["estilos_mejor"], "estilo"),
            "crecimiento": crec, "objetivos": objetivos,
        }

    def principiantes(self) -> list:
        return list(self.chars[self.chars["recommended_beginner"] == 1]["name"])

    def efecto(self, card_id: str, lb: str = None):
        filas = self.effects[self.effects["card_id"] == card_id]
        orden = ["0LB", "1LB", "2LB", "3LB", "MLB"]
        if filas.empty:   # carta sin efectos capturados en CardsEffects: valores neutros
            return pd.Series({"card_id": card_id, "limit_break": None, "level": 0, "friendship_bonus_pct": 0,
                              "training_eff_pct": 0, "specialty_prio": 0, "race_bonus_pct": 0,
                              "initial_friendship": 0, "stat_bonus": "", "note": ""}), False
        if lb and lb in set(filas["limit_break"]):
            return filas[filas["limit_break"] == lb].iloc[0], True
        filas = filas.assign(_o=filas["limit_break"].map(orden.index)).sort_values("_o")
        return filas.iloc[-1], lb is None
