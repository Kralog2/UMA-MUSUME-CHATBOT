"""
Preparación y representación del texto 
"""
import re
import unicodedata
from difflib import SequenceMatcher
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion

# Abreviaturas y modismos frecuentes en mensajes de chat.
ABREVIATURAS = {
    "q": "que", "k": "que", "ke": "que", "pa": "para", "pq": "porque",
    "xq": "porque", "porq": "porque", "pls": "por favor", "plis": "por favor",
    "porfa": "por favor", "tmb": "tambien", "tb": "tambien", "dnd": "donde",
    "aver": "a ver", "xfa": "por favor", "qye": "que", "qeu": "que", "qie": "que",
    "xk": "porque", "pk": "porque", "komo": "como", "kual": "cual",
}

# Sinónimos de escenario de forma única.
ESCENARIOS = [
    (r"\b(aoharu hai|aoharu cup|aoharu|unity cup|unity|segundo escenario)\b", "unitycup"),
    (r"\b(ura finale|ura finals|ura final|ura|primer escenario)\b", "urafinale"),
]

TOKEN_ENTIDAD = "nombreuma"


def quitar_acentos(texto: str) -> str:
    texto = texto.replace("ñ", "\0")
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto.replace("\0", "ñ")


def limpiar(texto: str) -> str:
    texto = quitar_acentos(str(texto).lower())
    texto = re.sub(r"https?://\S+|www\.\S+", " ", texto)
    texto = re.sub(r"([a-zñ])\1{2,}", r"\1", texto)
    texto = re.sub(r"[^a-zñ0-9]+", " ", texto)
    return texto.strip()


def tokenizar(texto: str) -> list:
    tokens = re.findall(r"[a-zñ0-9]+", texto)
    salida = []
    for t in tokens:
        salida.extend(ABREVIATURAS.get(t, t).split())
    return salida


def compilar_patron_nombres(nombres) -> re.Pattern:
    limpios = sorted({limpiar(n) for n in nombres if str(n).strip()}, key=len, reverse=True)
    if not limpios:
        return None
    return re.compile(r"\b(" + "|".join(re.escape(n) for n in limpios) + r")\b")


def normalizar(texto: str, patron_nombres: re.Pattern = None) -> str:
    texto = " ".join(tokenizar(limpiar(texto)))
    if patron_nombres is not None:
        texto = patron_nombres.sub(TOKEN_ENTIDAD, texto)
    for patron, reemplazo in ESCENARIOS:
        texto = re.sub(patron, reemplazo, texto)
    return texto


# Palabras cortas que suelen quedar pegadas a la siguiente
FUNCIONALES = {"un", "una", "el", "la", "los", "las", "de", "del", "para", "por", "en", "mi", "mis", "que",
               "con", "al", "su", "sus", "lo", "le", "y"}
UMBRAL_NOMBRE = 0.78   
UMBRAL_SUGERENCIA = 0.70  


def distancia_edicion(a: str, b: str) -> int:
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        d[i][0] = i
    for j in range(len(b) + 1):
        d[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            costo = 0 if a[i - 1] == b[j - 1] else 1
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + costo)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[-1][-1]


class CorrectorTexto:
    
    def __init__(self, nombres, vocabulario, terminos=()):
        self.nombres = sorted({limpiar(n) for n in nombres if str(n).strip()})
        self._difusos = [(n, n.replace(" ", ""), len(n.split())) for n in self.nombres
                         if len(n.replace(" ", "")) >= 6]
        self._tokens_nombre = {t for n in self.nombres for t in n.split()}
        self._nombres_set = set(self.nombres)
        self.vocabulario = set(vocabulario) | self._tokens_nombre | set(terminos)
        self._terminos = sorted({t for t in terminos if len(t) >= 4} - self._tokens_nombre)
        self._raices = {t for t in self.vocabulario if len(t) >= 5}

    def _mejor_nombre(self, ventana):
        unido = "".join(ventana)
        mejor, puntaje = None, 0.0
        for nombre, compacto, n_palabras in self._difusos:
            if abs(n_palabras - len(ventana)) > 1:
                continue
            r = SequenceMatcher(None, unido, compacto).ratio()
            if r > puntaje:
                mejor, puntaje = nombre, r
        return mejor, puntaje

    def _palabra_reparada(self, t):
        if t in self.vocabulario or any(c.isdigit() for c in t) or len(t) < 4:
            return None
        if len(t) >= 5:
            for k in range(1, len(t) - 2):
                a, b = t[:k], t[k:]
                if a in FUNCIONALES and b in self.vocabulario and len(b) >= 3:
                    return f"{a} {b}"
            posiciones = sorted(range(1, len(t) - 1), key=lambda i: t[i] != t[i - 1])
            for i in posiciones:
                sin = t[:i] + t[i + 1:]
                if len(sin) >= 4 and sin in self.vocabulario and sin not in self._tokens_nombre:
                    return sin
        if len(t) == 4:
            for i in range(3):
                cambio = t[:i] + t[i + 1] + t[i] + t[i + 2:]
                if cambio in self.vocabulario:
                    return cambio
        return None

    def _termino_parecido(self, t):
        if t in self.vocabulario or len(t) < 5 or any(c.isdigit() for c in t):
            return None
        if any(t.startswith(r) or r.startswith(t) for r in self._raices):
            return None
        limite = 1 if len(t) <= 7 else 2
        candidatos = []
        for c in self._terminos:
            if abs(len(c) - len(t)) > limite:
                continue
            if c[0] != t[0] and c != "h" + t:   
                continue
            if t[:-1] == c[:-1] or t == c + "s" or c == t + "s":  
                continue
            dist = distancia_edicion(t, c)
            if dist <= limite:
                candidatos.append((dist, c))
        return min(candidatos)[1] if candidatos else None

    def corregir(self, texto):
        tokens = tokenizar(limpiar(texto))
        correcciones, sugerencias, salida, i = [], [], [], 0
        while i < len(tokens):
            elegido = None
            for n in (3, 2, 1):
                ventana = tokens[i:i + n]
                if len(ventana) < n or not any(t not in self.vocabulario for t in ventana):
                    continue
                if not all(t not in self.vocabulario or t in self._tokens_nombre
                           for t in (ventana[0], ventana[-1])):
                    continue
                if len("".join(ventana)) < 5:
                    continue
                nombre, r = self._mejor_nombre(ventana)
                if r < 0.9 and any(" ".join(ventana[a:b]) in self._nombres_set
                                   for a in range(n) for b in range(a + 1, n + 1)):
                    continue
                if nombre and (elegido is None or r > elegido[2]):
                    elegido = (n, nombre, r)
            if elegido and elegido[2] >= UMBRAL_NOMBRE:
                n, nombre, _ = elegido
                correcciones.append((" ".join(tokens[i:i + n]), nombre, "nombre"))
                salida.extend(nombre.split())
                i += n
                continue
            if elegido and elegido[2] >= UMBRAL_SUGERENCIA:
                sugerencias.append((elegido[1], len(salida), elegido[0]))
            salida.append(tokens[i])
            i += 1
        reparadas = []
        for t in salida:
            arreglo = self._palabra_reparada(t)
            if arreglo:
                correcciones.append((t, arreglo, "palabra"))
                reparadas.extend(arreglo.split())
            else:
                reparadas.append(t)
        salida = reparadas
        for j, t in enumerate(salida):
            parecida = self._termino_parecido(t)
            if parecida:
                correcciones.append((t, parecida, "palabra"))
                salida[j] = parecida
        corregidos = {c[1] for c in correcciones if c[2] == "nombre"}
        finales = []
        for nombre, inicio, n in sugerencias:
            fuente = salida[inicio:inicio + n]
            if nombre in corregidos or nombre in finales or all(w in self.vocabulario for w in fuente):
                continue
            finales.append(nombre)
        sugerencias = finales
        return " ".join(salida), correcciones, sugerencias


class NormalizadorTexto(BaseEstimator, TransformerMixin):
    def __init__(self, nombres=(), palabras_extra=()):
        self.nombres = nombres
        self.palabras_extra = palabras_extra

    def fit(self, X, y=None):
        self.patron_ = compilar_patron_nombres(self.nombres)
        vocab = {t for x in X for t in tokenizar(limpiar(x))}
        terminos = {t for p in self.palabras_extra for t in tokenizar(limpiar(p))}
        self.corrector_ = CorrectorTexto(self.nombres, vocab, terminos)
        return self

    def corregir(self, texto):
        return self.corrector_.corregir(texto)

    def transform(self, X):
        return [normalizar(self.corrector_.corregir(x)[0], self.patron_) for x in X]


def construir_vectorizador(usar_caracteres: bool = True) -> FeatureUnion:
    palabras = TfidfVectorizer(
        analyzer="word", tokenizer=str.split, token_pattern=None,
        lowercase=False, ngram_range=(1, 2), sublinear_tf=True,
    )
    caracteres = TfidfVectorizer(
        analyzer="char_wb", lowercase=False, ngram_range=(3, 5),
        sublinear_tf=True, min_df=2,
    )
    return FeatureUnion([
        ("palabras", palabras),
        ("caracteres", caracteres if usar_caracteres else "drop"),
    ])
