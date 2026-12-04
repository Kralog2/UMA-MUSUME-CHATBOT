# UMA MUSUME ChatBot v7.0

**Asistente conversacional académico en español especializado en *Umamusume: Pretty Derby*.** Permite consultar personajes, cartas de soporte y mecánicas del juego, recomendar cartas y mazos orientativos, y mantener el contexto entre preguntas relacionadas.

> **Estado de la versión:** v7.0 es la versión funcional incluida en esta entrega. Representa una **reconstrucción de la arquitectura** respecto de las versiones previas. La versión 4.0 planeada anteriormente **quedó incompleta**: antes de realizar su evaluación y cierre. Los resultados de v7.0 no se deben confundir con los de la arquitectura anterior.
>
> **Ámbito del conocimiento:** principalmente **URA Finale** y **Unity Cup**. Proyecto académico no oficial, sin afiliación con los desarrolladores del juego.

## 1. Descripción y objetivo

El sistema combina **clasificación supervisada de intenciones** y **respuestas construidas a partir de una base de conocimiento local**. No utiliza un servicio externo de generación de texto ni requiere credenciales de una API comercial.

La interfaz principal está construida en **Streamlit** y se conecta **directamente** al objeto `Chatbot` de Python; no necesita ejecutar FastAPI, Uvicorn ni otro servidor por separado. Existe también una interfaz de consola para pruebas y depuración.

### Arquitectura actual

```mermaid
flowchart TD
    U[Usuario] --> W[Streamlit: app_frontend.py]
    U --> C[Consola: app_consola.py]
    W --> B[Chatbot: src/chatbot.py]
    C --> B
    B --> P[Normalización y corrección de texto]
    P --> T[TF-IDF de palabras y caracteres]
    T --> M[Clasificador MLP entrenado]
    M --> D[Confianza, ambigüedad y contexto]
    D --> G[Gestor de diálogo]
    G --> K[Conocimiento: CSV exportados de DBCv8]
    K --> G
    G --> R[Respuesta contextual con variantes]
```

El flujo real incorpora reglas adicionales para preguntas de seguimiento, aclaraciones, cambios de tema, corrección de nombres y solicitudes de alternativas. El **MLP** se seleccionó mediante validación cruzada frente a un **árbol de decisión**; ambos modelos se conservan como artefactos para reproducir la comparación.

## 2. Alcance y limitaciones

### Funcionalidades disponibles

- **24 intenciones**: consultas generales, personajes, cartas, estadísticas, entrenamiento, herencias, habilidades, escenarios, carreras, recompensas, modos de juego, economía/gacha, saludos y mensajes fuera de dominio, entre otras.
- **Contexto de conversación**: conserva referencias a personajes, cartas y escenarios; admite seguimientos breves, aclaraciones y respuestas a preguntas formuladas por el propio bot.
- **Corrección y normalización de texto**: trata tildes, abreviaturas, nombres y algunos errores de escritura; puede sugerir una corrección cuando una coincidencia no es segura.
- **Información del juego**: fichas y aptitudes de personajes, efectos de cartas según límite, términos y mecánicas, carreras G1 y sus calendarios dentro del catálogo.
- **Recomendaciones orientativas**: cartas y mazos según personaje, escenario, categoría, rareza y accesibilidad F2P registrada; sugerencias para principiantes y alternativas a cartas menos accesibles.
- **Experiencia de usuario**: chat web con avatar, pestañas *Chat* y *Ayuda*, botón **Nuevo chat**, y modo consola con información opcional de diagnóstico.
- **Reproducibilidad**: scripts para exportar el Excel, entrenar, evaluar los clasificadores y ejecutar conversaciones guionizadas y pruebas automáticas.

### Base de datos incluida

La fuente de trabajo es **`data/DBCv8.xlsx`**, que genera los CSV utilizados en ejecución. Conteos verificados sobre los archivos de esta entrega:

| Componente | Cantidad |
| --- | ---: |
| Intenciones clasificadas | 24 |
| Preguntas de entrenamiento | 890 |
| Preguntas de prueba | 256 |
| Personajes | 32 |
| Cartas de soporte | 42 |
| Registros de efectos de cartas | 62 |
| Carreras G1 | 26 |
| Conceptos de conocimiento | 121 |
| Plantillas y registros de respuesta | 163 |

Las hojas y el método de construcción del dataset se documentan en [`data/DATASET.md`](data/DATASET.md).
### Limitaciones actuales

- El conocimiento se limita a lo registrado en `data/`; **no se actualiza automáticamente** con nuevas versiones, banners o eventos del videojuego.
- No garantiza respuestas correctas para preguntas ambiguas, mensajes muy alejados del vocabulario de entrenamiento o temas fuera del juego.
- La corrección ortográfica es aproximada: nombres muy deformados o ausentes del catálogo pueden no identificarse.
- El contexto sigue reglas y ventanas de continuidad limitadas; no equivale a memoria persistente ni a comprensión abierta del lenguaje.
- Los atributos de disponibilidad F2P o cartas iniciales dependen de los registros disponibles; algunos datos siguen pendientes de verificación externa.
- Las pruebas del clasificador no son equivalentes a una evaluación de satisfacción de usuarios o exactitud factual de todas las respuestas.

## 3. Requisitos del sistema

| Requisito | Especificación |
| --- | --- |
| Sistema operativo | Windows 10/11 recomendado para el equipo; ejecución también posible en Linux/macOS con un entorno compatible. |
| Python | **3.13**, versión de la familia usada en los registros de entrenamiento; evitar reutilizar el entorno virtual que venía en el RAR. |
| scikit-learn | **1.9.1**, fijado en `requirements.txt` por compatibilidad con los archivos `.joblib`. |
| Dependencias | NumPy, pandas, joblib, matplotlib, openpyxl, pytest, notebook, Streamlit y Pillow, instaladas desde `requirements.txt`. |
| Editor | Visual Studio Code recomendado, o una terminal estándar. |
| Internet | Para instalar paquetes y cargar la tipografía web opcional; el motor y los datos funcionan localmente. |

## 4. Instalación y ejecución local

### 4.1. Crear el entorno virtual (PowerShell / VS Code)

Clonar repositorio

```powershell
git clone https://github.com/Kralog2/UMA-MUSUME-CHATBOT.git
```

Situarse en la carpeta raíz

```powershell
cd UMA-MUSUME-CHATBOT
```

Comprueba que Python 3.13 está instalado:

```powershell
py -3.13 --version
```

Desde la carpeta interna del proyecto:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Si PowerShell bloquea la activación, ejecuta lo siguiente **solo en la terminal actual** y vuelve a activarlo:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

En VS Code selecciona el intérprete `.venv\Scripts\python.exe` con **Python: Select Interpreter**. En una terminal nueva vuelve a activar el entorno.

### 4.2. Opción A: interfaz web (recomendada)

```powershell
python -m streamlit run app_frontend.py
```

Abre `http://localhost:8501` si el navegador no se abre automáticamente. La interfaz tiene pestañas **Chat** y **Ayuda**, muestra intención/confianza/contexto y permite comenzar una conversación nueva con **Nuevo chat**. 

Para detenerla presiona `Ctrl+C` en la terminal.

### 4.3. Opción B: consola

```powershell
python app_consola.py
```

Para observar cómo clasifica cada entrada:

```powershell
python app_consola.py --debug
```

Comandos interactivos:

| Comando | Función |
| --- | --- |
| `/reiniciar` | Borra el contexto de la conversación actual. |
| `/debug` | Activa/desactiva la salida de diagnóstico. |
| `/salir` | Finaliza la consola. |

En modo `--debug` se muestran la intención reconocida, la confianza, los tres candidatos principales, el origen de la decisión y las correcciones efectuadas, cuando correspondan.

### 4.4. Conversación recomendada para probar localmente

Envía los mensajes **en una misma sesión y en este orden**:

```text
¿Quién es Silence Suzuka?
¿En qué distancia le conviene correr?
¿Y qué cartas le recomiendas para Unity Cup?
¿Y en URA?
```

Verifica que el personaje permanezca en contexto mientras cambia el escenario. Después pulsa **Nuevo chat** o usa `/reiniciar`, y prueba:

```text
Kitasan Black
la carta
¿Qué cartas me recomiendas para mi primer mazo?
¿Cuáles puedo reemplazar por opciones fáciles de conseguir?
```

Prueba también una pregunta fuera del dominio, por ejemplo `¿Cuál es la capital de Francia?`, para observar cómo se maneja una consulta no relacionada con el juego. **Las respuestas pueden variar** porque existen distintas plantillas y la clasificación no es infalible.

### 4.5. Regenerar datos, entrenar y evaluar (opcional)

**Para utilizar el chatbot no es necesario repetir el entrenamiento:** el archivo `models/modelo.joblib` ya está incluido.

Si se modifica el archivo ubicado en `data/DBCv8.xlsx`, ejecuta en el siguiente orden:

```powershell
python -m src.exportar_datos
python -m src.entrenar
python -m src.evaluar
python -m src.prueba_conversacional
python -m pytest
```

Estos comandos exportan los CSV, validan el dataset, comparan MLP y árbol mediante validación cruzada, generan métricas sobre el conjunto de prueba, ejecutan conversaciones guionizadas y realizan pruebas automáticas. **Respaldar primero `data/`, `models/` y `results/`**: los scripts pueden sobrescribir archivos existentes. No reutilices resultados de test para ajustar el modelo y después presentarlos como evaluación independiente.

Los registros experimentales ya generados están en `results/`. Los datos de entrada y sus criterios de validación se describen en [`data/DATASET.md`](data/DATASET.md).

## 5. Estructura del proyecto

```text
umamusume-chatbot/
├── app_frontend.py              # Interfaz Streamlit (sin API externa)
├── app_consola.py               # Consola; opción --debug
├── Avatar.png                   # Avatar de la interfaz
├── requirements.txt             # Dependencias
├── pytest.ini                   # Configuración de pytest
├── data/
│   ├── DBCv8.xlsx               # Base fuente del equipo
│   ├── DATASET.md               # Procedencia y etiquetas
│   ├── train.csv / test.csv      # Entrenamiento y prueba
│   ├── intents.csv               # Definición de 24 intenciones
│   ├── responses.csv             # Variantes y ofertas del bot
│   ├── characters.csv            # Personajes y aptitudes
│   ├── cards.csv                 # Catálogo de soporte
│   ├── cards_effects.csv         # Efectos por límite
│   ├── races.csv                 # Calendario de carreras
│   └── knowledge.csv             # Conceptos y sinónimos
├── models/
│   ├── modelo.joblib             # Modelo seleccionado (MLP)
│   ├── modelo_mlp.joblib         # MLP entrenado
│   ├── modelo_arbol.joblib       # Árbol de decisión
│   └── metadata.json             # Parámetros, clases y umbral
├── src/
│   ├── chatbot.py                # Orquestación, confianza, aclaraciones
│   ├── preprocesamiento.py       # Normalización, corrección, TF-IDF
│   ├── conocimiento.py           # Entidades y lectura de datos
│   ├── gestor_dialogo.py         # Estado, respuestas, recomendaciones
│   ├── exportar_datos.py         # Excel → CSV y validaciones
│   ├── entrenar.py               # Comparación MLP / árbol
│   ├── evaluar.py                # Métricas de prueba
│   └── prueba_conversacional.py   # Evaluación conversacional guionizada
├── tests/                        # Tests de pytest
└── results/                      # Resultados, errores y gráficos
```

## 6. Resultados experimentales disponibles

Las métricas siguientes se **recuperaron de `models/metadata.json` y `results/metricas_test.json` incluidos en la entrega**. Se presentan como resultados registrados por el equipo, no como una ejecución independiente nueva en este entorno.

### Validación cruzada estratificada (5 particiones, entrenamiento)

| Métrica | MLP seleccionado | Árbol de decisión |
| --- | ---: | ---: |
| Accuracy media | 76.85 % | 50.45 % |
| F1 macro media | **75.50 %** | 48.86 % |
| Desviación estándar F1 macro | 2.24 % | 4.14 % |

### Evaluación registrada sobre 256 preguntas de prueba

| Métrica | MLP | Árbol de decisión |
| --- | ---: | ---: |
| Accuracy | **91.80 %** | 61.72 % |
| Precisión macro | **92.73 %** | 61.63 % |
| Recall macro | **91.44 %** | 60.09 % |
| F1 macro | **91.31 %** | 59.62 % |

El modelo seleccionado tiene un **umbral de confianza de 0.41** y un **margen de ambigüedad de 0.15**. Estos valores controlan parte del manejo de incertidumbre, además de las reglas de contexto y evidencia del dominio.