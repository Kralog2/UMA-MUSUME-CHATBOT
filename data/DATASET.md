# Dataset de intenciones

Fuente única: `DBCv8.xlsx`. Los CSV de esta carpeta se generan con `python -m src.exportar_datos`, que
además valida los requisitos de la sección 3.2. La hoja **Cambios** del Excel registra cada modificación.

## Archivos

| Archivo | Hoja | Contenido |
|---|---|---|
| `train.csv` | DataTrain | 890 mensajes etiquetados (`texto`, `intencion`) para entrenar y seleccionar el modelo |
| `test.csv` | DataTest | 256 mensajes independientes, usados una sola vez para la evaluación final |
| `intents.csv` | Intents | 24 intenciones: descripción, ejemplo, uso de contexto, acción del gestor y categorías de conocimiento |
| `responses.csv` | Responses | 163 respuestas: ≥3 variantes por intención y estados internos (aclaraciones, reinicio, fallback, respuestas a "sí"/"no"); la columna `oferta` indica qué hacer si el usuario responde "sí" a una pregunta del bot |
| `characters.csv` | Characters | 32 umas: aptitudes, bonos de crecimiento, metas de stats, alias y descripción |
| `cards.csv` / `cards_effects.csv` | Cards / CardsEffects | 33 cartas de soporte y sus bonos por límite (0LB–MLB); columnas `facil_conseguir` e `inicial` |
| `races.csv` | Races | 26 carreras G1: pista, distancia, categoría, año del modo carrera y mes |
| `knowledge.csv` | Knowledge | 121 conceptos del juego con sinónimos, descripción y detalle |

## Etiquetas

| Intención | Train | Test | Intención | Train | Test |
|---|---|---|---|---|---|
| cartas_recomendadas | 65 | 18 | info_general_juego | 40 | 10 |
| info_personaje | 56 | 18 | mejor_escenario | 33 | 10 |
| cartas_soporte | 33 | 10 | modos_juego | 30 | 10 |
| despedida | 30 | 10 | monedas_gacha | 30 | 10 |
| distancia_pista_recomendada | 30 | 10 | pedir_mas_detalle | 36 | 10 |
| distancias_aptitudes | 30 | 10 | planificar_carreras | 36 | 10 |
| entrenamiento_basico | 41 | 10 | recompensas_items | 30 | 10 |
| fuera_dominio | 30 | 10 | saludo | 30 | 10 |
| habilidades_comprar | 34 | 10 | stats_funcion | 35 | 10 |
| herencias | 35 | 10 | subir_nivel | 38 | 10 |
| info_carta | 30 | 10 | uma_facil_entrenar | 30 | 10 |
| info_escenario | 36 | 10 | uma_recomendada | 30 | 10 |

La descripción de cada intención está en `intents.csv` y en `docs/PASO_A_PASO.md` (paso 1).

## Procedencia

- **Mensajes (train/test):** redactados por el equipo (versiones DBCv1–DBCv4) en español formal e informal,
  con abreviaturas, errores de escritura y frases largas para dar diversidad. En DBCv5 se añadieron 80
  mensajes (60 de train y 20 de test) y se reescribieron 27, propuestos con apoyo de una herramienta generativa
  (Claude) y revisados uno a uno para que fueran pertinentes, distintos entre sí y no triviales. En DBCv6 se
  añadieron 58 de train y 10 de test a partir del chat de prueba del equipo: paráfrasis de las preguntas que
  fallaron, nunca las frases exactas (esas quedan como prueba de regresión en `src/prueba_conversacional.py`).
  En DBCv7 se añadieron 135 de train y 30 de test por el segundo chat de prueba y los pedidos del equipo, con el
  mismo criterio.
- **Carreras (Races):** calendario JRA en que se basa el juego (G1, pista, distancia y mes).
- **Conocimiento del juego:** notas del equipo y guías públicas del servidor global: GameTora
  (gametora.com/umamusume), uma.guide, Game8, GameWith, umamusu.wiki, Prydwen, Deltia's Gaming, PC Gamer,
  Destructoid y bo3.gg. Los datos de URA Finale y Unity Cup corresponden a la
  actualización global del 1 de julio de 2026.
- No hay datos personales, credenciales ni información sensible.

## Procedimiento de construcción

1. Definir las intenciones (necesidades distinguibles, no paráfrasis) y su acción en el gestor de diálogo.
2. Escribir ejemplos variados para cada intención: preguntas directas, coloquiales, con faltas, con nombres de
   umas o cartas, con escenario y sin él.
3. Separar train y test desde el inicio; los ejemplos de test no se usan para entrenar ni para elegir modelo.
4. Validar automáticamente (`src/exportar_datos.py`):
   - ≥10 intenciones, ≥200 ejemplos de train, ≥20 por intención y ≥50 de test;
   - sin duplicados en train **después de normalizar** (los nombres de umas se sustituyen por `NOMBREUMA`,
     así que "quién es Oguri Cap" y "quién es Tokai Teio" cuentan como el mismo ejemplo);
   - sin textos de test idénticos a train tras normalizar y sin casi duplicados (similitud coseno ≥ 0,9);
   - ≥3 variantes de respuesta por intención.
