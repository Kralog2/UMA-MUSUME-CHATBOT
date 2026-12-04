# Pruebas conversacionales

Generado con `python -m src.prueba_conversacional`. Ningún mensaje está en train.csv ni test.csv.

**Resultado global: 206/206 turnos correctos.**

| Sección | Turnos correctos |
|---|---|
| 1. Diferentes expresiones para una misma intención | 9/9 |
| 2. Mensajes que no aparecen en el dataset | 6/6 |
| 3. Conversaciones de al menos tres turnos relacionados | 11/11 |
| 4. Tratamiento de preguntas ambiguas | 8/8 |
| 5. Manejo de consultas fuera del dominio | 4/4 |
| 6. Reinicio del contexto conversacional | 7/7 |
| 7. Regresión: chat de prueba del usuario (24/11/2026) | 26/26 |
| 8. Nombres y términos mal escritos | 8/8 |
| 9. Regresión: segundo chat de prueba del usuario (26/11/2026) | 41/41 |
| 10. Funciones nuevas: mazo de principiante, mejor uma, calendario y cartas iniciales | 9/9 |
| 11. Regresión: tercer chat de prueba del usuario y respuestas a '¿quieres...?' (30/11/2026) | 29/29 |
| 12. Regresión: conversación del profesor, alguien que no conoce el juego (30/11/2026) | 9/9 |
| 13. Regresión: cuarto chat, preguntas de jugador nuevo (01/12/2026) | 39/39 |

## 1. Diferentes expresiones para una misma intención

**Caso 1**

- ✅ **Usuario:** explicame el modo unity cup  
  **Bot:** Te explico Unity Cup. Segundo escenario (Aoharu Hai en Japón): entrenas a tu uma junto con un equipo que compite contra otros equipos cada seis meses, hasta la final contra Team Zenith.  
  `intención=info_escenario · confianza=0.34 · origen=clasificador+entidades · esperado=info_escenario`

**Caso 2**

- ✅ **Usuario:** de que se trata ura finale  
  **Bot:** URA Finale: Primer escenario del modo carrera: tres años de entrenamiento (Junior, Classic y Senior) con carreras objetivo y, al final, las Finales URA (eliminatoria, semifinal y final).  
  `intención=info_escenario · confianza=0.89 · origen=clasificador · esperado=info_escenario`

**Caso 3**

- ✅ **Usuario:** como va eso del aoharu  
  **Bot:** Te explico Unity Cup. Segundo escenario (Aoharu Hai en Japón): entrenas a tu uma junto con un equipo que compite contra otros equipos cada seis meses, hasta la final contra Team Zenith.  
  `intención=info_escenario · confianza=0.75 · origen=clasificador · esperado=info_escenario`

**Caso 4**

- ✅ **Usuario:** para que me sirve la stamina  
  **Bot:** Stamina: Cuánto tiempo mantiene la velocidad durante la carrera. Clave en distancias largas.  
  `intención=stats_funcion · confianza=0.99 · origen=clasificador · esperado=stats_funcion`

**Caso 5**

- ✅ **Usuario:** que efecto tiene el power en carrera  
  **Bot:** Power: Aceleración de la uma. También ayuda a subir pendientes.  
  `intención=stats_funcion · confianza=0.98 · origen=clasificador · esperado=stats_funcion`

**Caso 6**

- ✅ **Usuario:** la velocidad para que es  
  **Bot:** Speed: Velocidad máxima de la uma. Pesa sobre todo en el tramo final; suele ser el stat más importante.  
  `intención=stats_funcion · confianza=0.96 · origen=clasificador · esperado=stats_funcion`

**Caso 7**

- ✅ **Usuario:** platicame de Agnes Tachyon  
  **Bot:** Agnes Tachyon es una 'científica' que experimenta (a veces con otras umas) para descubrir los límites de la velocidad. En carrera rinde mejor en pasto (turf), Media y estilo Líder (pace chaser). Crecimiento: Speed +20%, Guts +10%. Metas de stats: Speed 1500, Stamina 800, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.98 · origen=clasificador · esperado=info_personaje`

**Caso 8**

- ✅ **Usuario:** y esa Curren Chan quien es  
  **Bot:** Curren Chan quiere ser siempre la más 'kawaii' y es influencer en redes sociales. Es velocista. Ficha: aptitud A en pista pasto (turf), distancia Sprint y estilo Líder (pace chaser). Crecimiento: Speed +10%, Power +20%. Objetivos de stats: Speed 1500, Stamina 500, Power 1300, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=info_personaje`

**Caso 9**

- ✅ **Usuario:** datos de Seiun Sky porfa  
  **Bot:** Seiun Sky es relajada y astuta, le gustan las siestas y la pesca. Corre como escapista y gana con estrategia. Ficha: aptitud A en pista pasto (turf), distancia Media, Larga y estilo Escapista (front runner). Crecimiento: Stamina +10%, Wit +20%. Objetivos de stats: Speed 1500, Stamina 800, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.87 · origen=clasificador · esperado=info_personaje`


## 2. Mensajes que no aparecen en el dataset

**Caso 1**

- ✅ **Usuario:** me conviene descansar si tengo 25 de fallo  
  **Bot:** Descanso: Acción que recupera mucha energía a cambio de un turno. Úsalo con energía baja, antes de entrenamientos importantes o antes del campamento de verano. Probabilidad de fallo: Porcentaje de que un entrenamiento falle; aumenta mientras menos energía tengas. Si falla pierdes stats y ánimo y puede aparecer una condición negativa; con porcentajes altos es mejor descansar.  
  `intención=entrenamiento_basico · confianza=1.00 · origen=clasificador · esperado=entrenamiento_basico`

**Caso 2**

- ✅ **Usuario:** que carta de stamina me sirve para Super Creek en aoharu  
  **Bot:** Mi recomendación para Unity Cup: Mejiro McQueen (Your Team Ace) [SSR Stamina], Manhattan Cafe (My Solo Drawn to Raindrop Drums) [SR Stamina], Mayano Top Gun (Cute + Cute = ?) [SR Stamina], Zenno Rob Roy (The Perfect Book for You) [SR Stamina] y Tosen Jordan (Turf as Nails) [SR Stamina]. (Filtré por: tipo Stamina y Super Creek (Larga y Media).) Por qué: Mejiro McQueen (sube Stamina, encaja con Larga, fácil de conseguir); Manhattan Cafe (sube Stamina, encaja con Larga, fácil de conseguir); Mayano Top Gun (sube Stamina, encaja con Larga y Media, fácil de conseguir); Zenno Rob Roy (sube Stamina, ideal para Líder (pace chaser), fácil de conseguir); Tosen Jordan (sube Stamina, fácil de conseguir, bono de amistad 30%).  
  `intención=cartas_recomendadas · confianza=0.95 · origen=clasificador · esperado=cartas_recomendadas`

**Caso 3**

- ✅ **Usuario:** cual es la diferencia entre un spirit burst normal y uno extremo  
  **Bot:** Unity Cup: Spirit Burst: Cuando la barra de espíritu de un miembro está llena, el siguiente entrenamiento Unity con él provoca un Spirit Burst. Da muchas stats al miembro, stats moderadas a tu uma y una pista (hint) de habilidad; en Wit además recupera energía.  
  `intención=info_escenario · confianza=0.75 · origen=clasificador · esperado=info_escenario`

**Caso 4**

- ✅ **Usuario:** soy nuevo, que uma agarro primero  
  **Bot:** Para empezar te sugiero Oguri Cap, Vodka y Sakura Bakushin O. Revisa siempre que su aptitud en la distancia y el estilo de sus carreras objetivo sea A.  
  `intención=uma_facil_entrenar · confianza=0.94 · origen=clasificador · esperado=uma_facil_entrenar`

**Caso 5**

- ✅ **Usuario:** que gano si le gano a happy meek  
  **Bot:** Sobre URA Finale: Happy Meek: Rival que puede retarte a duelos durante entrenamientos fuera del verano. Ganar un duelo da stats, puntos de habilidad y sube su nivel; tras 5 victorias aparece reforzada en la final (mecánica añadida en la actualización global del 1 de julio de 2026).  
  `intención=info_escenario · confianza=0.61 · origen=clasificador · esperado=info_escenario`

**Caso 6**

- ✅ **Usuario:** para que quiero tantos zapatos  
  **Bot:** Racing shoes: Objeto que se obtiene al correr carreras. Se usa para subir el nivel de potencial de las umas.  
  `intención=recompensas_items · confianza=0.94 · origen=clasificador · esperado=recompensas_items`


## 3. Conversaciones de al menos tres turnos relacionados

**Conversación 1**

- ✅ **Usuario:** ¿quién es Silence Suzuka?  
  **Bot:** Silence Suzuka es una escapista (front runner) silenciosa que disfruta correr al frente para ver el paisaje que nadie más ve. Es compañera de cuarto de Special Week. Ficha: aptitud A en pista pasto (turf), distancia Mile, Media y estilo Escapista (front runner). Crecimiento: Speed +20%, Guts +10%. Objetivos de stats: Speed 1500, Stamina 700, Power 1200, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=1.00 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** ¿en qué distancia le conviene correr?  
  **Bot:** Según su ficha, Silence Suzuka tiene aptitud A en pista pasto (turf), distancia Mile, Media y estilo Escapista (front runner).  
  `intención=distancia_pista_recomendada · confianza=0.99 · origen=clasificador · esperado=distancia_pista_recomendada`
- ✅ **Usuario:** ¿y qué cartas le recomiendas para unity cup?  
  **Bot:** Para Unity Cup, estas cartas están bien valoradas en mi base de datos: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Rice Shower (Happiness Just around the Bend) [SSR Power], Super Creek (Piece of Mind) [SSR Stamina], Vodka (Wild Rider) [SSR Power], Narita Brian (Two Pieces) [SSR Speed] y Fine Motion (Wave of Gratitude) [SSR Wit]. (Filtré por: Silence Suzuka (Mile y Media).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Rice Shower (sube Power, encaja con Media, eficiencia de entrenamiento 15%); Super Creek (sube Stamina, encaja con Media, eficiencia de entrenamiento 15%); Vodka (sube Power, encaja con Mile y Media, eficiencia de entrenamiento 10%); Narita Brian (sube Speed, encaja con Media, fácil de conseguir); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.99 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** ¿y en URA?  
  **Bot:** Para URA Finale, estas cartas están bien valoradas en mi base de datos: Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Biko Pegasus (Double Carrot Punch!) [SSR Speed], Super Creek (Piece of Mind) [SSR Stamina], Rice Shower (Happiness Just around the Bend) [SSR Power] y Vodka (Wild Rider) [SSR Power]. (Filtré por: Silence Suzuka (Mile y Media).) Por qué: Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Super Creek (sube Stamina, encaja con Media, eficiencia de entrenamiento 15%); Rice Shower (sube Power, encaja con Media, eficiencia de entrenamiento 15%); Vodka (sube Power, encaja con Mile y Media, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.54 · origen=contexto · esperado=cartas_recomendadas`

**Conversación 2**

- ✅ **Usuario:** ¿cómo funciona Unity Cup?  
  **Bot:** Unity Cup: cómo se juega Unity Cup: Entrenas tres años como siempre, pero con un equipo: al entrenar con miembros marcados con llama blanca haces entrenamientos Unity que llenan su barra de espíritu y provocan Spirit Burst. Cada seis meses (fin de junio y fin de diciembre) hay carreras por equipos: 5 carreras (Sprint, Mile, Media, Larga y Tierra) con hasta 3 umas cada una. Al final del año Senior te enfrentas a Team Zenith. Ganar las carreras por equipos sube el rango del equipo y da stats y puntos de habilidad a tu uma.  
  `intención=info_escenario · confianza=0.90 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** ¿y cuál es el límite de stats?  
  **Bot:** Te explico Unity Cup. límite de stats en Unity Cup: Límite de stats en Unity Cup: 1300 en Speed, Stamina, Power y Guts, y 1800 en Wit. Valores tras la actualización global del 1 de julio de 2026; los Extreme Spirit Burst pueden subir los límites de los miembros del equipo.  
  `intención=info_escenario · confianza=0.39 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** ¿y en URA Finale?  
  **Bot:** Te explico URA Finale. Primer escenario del modo carrera: tres años de entrenamiento (Junior, Classic y Senior) con carreras objetivo y, al final, las Finales URA (eliminatoria, semifinal y final).  
  `intención=info_escenario · confianza=0.54 · origen=contexto · esperado=info_escenario`
- ✅ **Usuario:** dame más detalle  
  **Bot:** Claro, ampliando sobre URA Finale: Las instalaciones suben de nivel al entrenar en ellas (4 veces por nivel), hay campamento de verano en los años Classic y Senior y Happy Meek puede retarte a duelos. Es el más sencillo y el recomendado para aprender.  
  `intención=pedir_mas_detalle · confianza=0.98 · origen=clasificador · esperado=pedir_mas_detalle`

**Conversación 3**

- ✅ **Usuario:** ¿qué bonos da la carta de Fine Motion?  
  **Bot:** Fine Motion (Wave of Gratitude) (SSR, tipo Wit) sirve para ambos escenarios. Da la habilidad Speed Star. Con MLB (nivel 50): amistad 30%, eficiencia de entrenamiento 15%, prioridad de especialidad 50, bono de carrera 10%, amistad inicial 35 y bono de stat +1 Wit. La mejor carta de Wit del meta.  
  `intención=info_carta · confianza=1.00 · origen=clasificador · esperado=info_carta`
- ✅ **Usuario:** ¿y a 0lb?  
  **Bot:** Fine Motion (Wave of Gratitude) (SSR, tipo Wit) sirve para ambos escenarios. Da la habilidad Speed Star. Con 0LB (nivel 30): amistad 20%, eficiencia de entrenamiento 15%, prioridad de especialidad 20, bono de carrera 10%, amistad inicial 20 y bono de stat +1 Wit. Muy fuerte desde 0LB (15% Training Eff).  
  `intención=info_carta · confianza=0.24 · origen=contexto · esperado=info_carta`
- ✅ **Usuario:** ¿y la de Vodka?  
  **Bot:** Vodka (Wild Rider): SSR de Power, recomendada para ambos escenarios. Da la habilidad Breath of Fresh Air. Con MLB: prioridad 50, amistad inicial 30, bono de stat +2 Power. Bono plano doble (+2) en Poder.  
  `intención=info_carta · confianza=0.87 · origen=contexto · esperado=info_carta`


## 4. Tratamiento de preguntas ambiguas

**Conversación 1**

- ✅ **Usuario:** Kitasan Black  
  **Bot:** Kitasan Black es personaje y también carta de soporte. ¿Cuál de las dos te interesa?  
  `intención=_uma_o_carta · confianza=0.99 · origen=aclaracion · esperado=_uma_o_carta`
- ✅ **Usuario:** la uma  
  **Bot:** Kitasan Black es la protagonista de la tercera temporada del anime: alegre, servicial y admiradora de Tokai Teio. Es gran amiga de Satono Diamond. Ficha: aptitud A en pista pasto (turf), distancia Media, Larga y estilo Escapista (front runner). Crecimiento: Speed +20%, Stamina +10%. Objetivos de stats: Speed 1400, Stamina 1000, Power 1000, Guts 500 y Wit 800.  
  `intención=info_personaje · confianza=- · origen=aclaracion · esperado=info_personaje`

**Conversación 2**

- ✅ **Usuario:** ¿cómo funciona el escenario?  
  **Bot:** ¿De qué escenario hablas, URA Finale o Unity Cup?  
  `intención=info_escenario · confianza=0.98 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** el primero  
  **Bot:** URA Finale: Primer escenario del modo carrera: tres años de entrenamiento (Junior, Classic y Senior) con carreras objetivo y, al final, las Finales URA (eliminatoria, semifinal y final).  
  `intención=info_escenario · confianza=- · origen=contexto · esperado=info_escenario`

**Conversación 3**

- ✅ **Usuario:** ¿qué stats necesita para sus objetivos?  
  **Bot:** ¿De qué personaje hablas? Dime su nombre para revisar sus aptitudes.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** Oguri Cap  
  **Bot:** Oguri Cap viene de las carreras locales de Kasamatsu y es famosa por su apetito enorme y su fuerza en la recta final. Es la protagonista del manga y anime Cinderella Gray. En carrera rinde mejor en pasto (turf), Mile, Media y estilo Líder (pace chaser), Cierre (late surger). Crecimiento: Speed +20%, Power +10%. Metas de stats: Speed 1500, Stamina 700, Power 1200, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=- · origen=contexto · esperado=info_personaje`

**Conversación 4**

- ✅ **Usuario:** ¿en qué pista debería correr mi uma?  
  **Bot:** Dime qué uma estás usando y te ayudo.  
  `intención=distancia_pista_recomendada · confianza=1.00 · origen=clasificador · esperado=distancia_pista_recomendada`
- ✅ **Usuario:** Haru Urara  
  **Bot:** Según su ficha, Haru Urara tiene aptitud A en pista tierra (dirt), distancia Sprint y estilo Cierre (late surger).  
  `intención=distancia_pista_recomendada · confianza=- · origen=contexto · esperado=distancia_pista_recomendada`


## 5. Manejo de consultas fuera del dominio

**Caso 1**

- ✅ **Usuario:** ¿quién ganó el mundial de 2022?  
  **Bot:** Solo puedo ayudarte con Umamusume: Pretty Derby (URA Finale y Unity Cup). ¿Quieres saber de personajes, stats, cartas o habilidades?  
  `intención=fuera_dominio · confianza=0.99 · origen=clasificador · esperado=_desconocido/fuera_dominio`

**Caso 2**

- ✅ **Usuario:** dame una receta de enchiladas  
  **Bot:** No tengo información sobre eso. Intenta preguntarme algo sobre el juego, por ejemplo qué hace cada stat.  
  `intención=fuera_dominio · confianza=0.93 · origen=clasificador · esperado=_desconocido/fuera_dominio`

**Caso 3**

- ✅ **Usuario:** xyzzy plugh  
  **Bot:** Perdona, no logré identificar tu pregunta. Prueba con algo como "¿para qué sirve cada stat?".  
  `intención=_desconocido · confianza=0.08 · origen=clasificador · esperado=_desconocido/fuera_dominio`

**Caso 4**

- ✅ **Usuario:** que celular me compro  
  **Bot:** No encontré una respuesta clara. ¿Podrías reformular tu pregunta sobre Umamusume?  
  `intención=_desconocido · confianza=0.38 · origen=clasificador · esperado=_desconocido/fuera_dominio`


## 6. Reinicio del contexto conversacional

**Conversación 1**

- ✅ **Usuario:** ¿quién es Gold Ship?  
  **Bot:** Gold Ship es una uma excéntrica, bromista e impredecible, tanto dentro como fuera de la pista. Destaca en carreras de distancia larga. Ficha: aptitud A en pista pasto (turf), distancia Media, Larga y estilo Remate (end closer). Crecimiento: Stamina +20%, Power +10%. Objetivos de stats: Speed 1500, Stamina 1000, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=1.00 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** reiniciar  
  **Bot:** Listo, empecé una conversación nueva. ¿En qué te ayudo?  
  `intención=_reinicio · confianza=- · origen=regla · esperado=_reinicio`
- ✅ **Usuario:** ¿qué stats necesita para sus objetivos?  
  **Bot:** ¿De qué personaje hablas? Dime su nombre para revisar sus aptitudes.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** dame más detalle  
  **Bot:** Perdona, no logré identificar tu pregunta. Prueba con algo como "¿para qué sirve cada stat?".  
  `intención=pedir_mas_detalle · confianza=0.98 · origen=clasificador · esperado=pedir_mas_detalle`

**Conversación 2**

- ✅ **Usuario:** ¿qué cartas uso en Unity Cup?  
  **Bot:** Para Unity Cup, estas cartas están bien valoradas en mi base de datos: Fine Motion (Wave of Gratitude) [SSR Wit], Kitasan Black (Fire at My Heels) [SSR Speed], Riko Kashimoto (Planned Perfection) [SSR Pal], Nice Nature (Daring to Dream) [SSR Wit], Haru Urara (Urara's Day Off!) [SSR Guts] y Biko Pegasus (Double Carrot Punch!) [SSR Speed]. Por qué: Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Kitasan Black (Speed, el stat más importante, eficiencia de entrenamiento 15%); Riko Kashimoto (carta amiga (Pal) que ayuda con energía y eventos, pensada para Unity Cup, eficiencia de entrenamiento 15%); Nice Nature (sube Wit, eficiencia de entrenamiento 15%); Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Biko Pegasus (sube Speed, eficiencia de entrenamiento 20%).  
  `intención=cartas_recomendadas · confianza=1.00 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** /reiniciar  
  **Bot:** Conversación reiniciada: olvidé el contexto anterior. ¿Qué quieres saber?  
  `intención=_reinicio · confianza=- · origen=regla · esperado=_reinicio`
- ✅ **Usuario:** ¿y Gold Ship?  
  **Bot:** Gold Ship es una uma excéntrica, bromista e impredecible, tanto dentro como fuera de la pista. Destaca en carreras de distancia larga. Aptitudes A: pista pasto (turf), distancia Media, Larga, estilo Remate (end closer). Crece en Stamina +20%, Power +10%. Para sus objetivos necesitas Speed 1500, Stamina 1000, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.98 · origen=regla · esperado=_uma_o_carta/info_personaje`


## 7. Regresión: chat de prueba del usuario (24/11/2026)

**Conversación 1**

- ✅ **Usuario:** dame un mazo para silence suzuka  
  **Bot:** Para cualquiera de los dos escenarios, estas cartas están bien valoradas en mi base de datos: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Super Creek (Piece of Mind) [SSR Stamina], Rice Shower (Happiness Just around the Bend) [SSR Power], Ines Fujin (Watch My Star Fly!) [SSR Guts], Vodka (Wild Rider) [SSR Power] y Seiun Sky (Foolproof Plan) [SSR Stamina]. (Filtré por: Silence Suzuka (Mile y Media).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Super Creek (sube Stamina, encaja con Media, eficiencia de entrenamiento 15%); Rice Shower (sube Power, encaja con Media, eficiencia de entrenamiento 15%); Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Vodka (sube Power, encaja con Mile y Media, eficiencia de entrenamiento 10%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.95 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** de marunsenky  
  **Bot:** Supongo que hablas de Maruzensky. Mi recomendación para cualquiera de los dos escenarios: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Vodka (Wild Rider) [SSR Power], Silence Suzuka (Beyond This Shining Moment) [SSR Speed] y Fine Motion (Wave of Gratitude) [SSR Wit]. (Filtré por: Maruzensky (Mile).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Silence Suzuka (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.99 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** cartas  
  **Bot:** Para cualquiera de los dos escenarios, estas cartas están bien valoradas en mi base de datos: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Vodka (Wild Rider) [SSR Power], Silence Suzuka (Beyond This Shining Moment) [SSR Speed] y Fine Motion (Wave of Gratitude) [SSR Wit]. (Filtré por: Maruzensky (Mile).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Silence Suzuka (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.99 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** dame uno mazo para marunzensky  
  **Bot:** Supongo que hablas de Maruzensky. Mi recomendación para cualquiera de los dos escenarios: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Vodka (Wild Rider) [SSR Power], Silence Suzuka (Beyond This Shining Moment) [SSR Speed] y Fine Motion (Wave of Gratitude) [SSR Wit]. (Filtré por: Maruzensky (Mile).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Silence Suzuka (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.93 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** dame uno mazo para maruzenky  
  **Bot:** Supongo que hablas de Maruzensky. Cartas recomendadas para cualquiera de los dos escenarios: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Vodka (Wild Rider) [SSR Power], Silence Suzuka (Beyond This Shining Moment) [SSR Speed] y Fine Motion (Wave of Gratitude) [SSR Wit]. Si no tienes SSR, algunas SR también funcionan. (Filtré por: Maruzensky (Mile).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Silence Suzuka (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.93 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** dame uno mazo para maruzensky  
  **Bot:** Mi recomendación para cualquiera de los dos escenarios: Biko Pegasus (Double Carrot Punch!) [SSR Speed], Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Vodka (Wild Rider) [SSR Power], Silence Suzuka (Beyond This Shining Moment) [SSR Speed] y Fine Motion (Wave of Gratitude) [SSR Wit]. (Filtré por: Maruzensky (Mile).) Por qué: Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Silence Suzuka (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.93 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** qye duferencias tiene  
  **Bot:** URA Finale son tres años con carreras objetivo y, al final, las Finales URA; las instalaciones suben de nivel entrenando en ellas y el tope es 1400 por stat. Unity Cup añade un equipo que compite cada seis meses en carreras de equipo, entrenamientos Unity con llamas, Spirit Burst y un rango de equipo que define el nivel de las instalaciones; el tope es 1300 (Wit 1800).  
  `intención=mejor_escenario · confianza=0.02 · origen=clasificador+entidades · esperado=_ambiguo/_desconocido/mejor_escenario/pedir_mas_detalle`
- ✅ **Usuario:** que diferencias tienen los escenarios  
  **Bot:** URA Finale son tres años con carreras objetivo y, al final, las Finales URA; las instalaciones suben de nivel entrenando en ellas y el tope es 1400 por stat. Unity Cup añade un equipo que compite cada seis meses en carreras de equipo, entrenamientos Unity con llamas, Spirit Burst y un rango de equipo que define el nivel de las instalaciones; el tope es 1300 (Wit 1800).  
  `intención=mejor_escenario · confianza=0.20 · origen=clasificador+entidades · esperado=mejor_escenario`
- ✅ **Usuario:** que es la Unity cup  
  **Bot:** Sobre Unity Cup: Segundo escenario (Aoharu Hai en Japón): entrenas a tu uma junto con un equipo que compite contra otros equipos cada seis meses, hasta la final contra Team Zenith.  
  `intención=info_escenario · confianza=0.99 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** cuales son son caracteristicas  
  **Bot:** Claro, ampliando sobre Unity Cup: Su núcleo son los entrenamientos Unity (con miembros marcados con una llama), los Spirit Burst y el rango de equipo, que define el nivel de las instalaciones. Es más complejo que URA Finale.  
  `intención=pedir_mas_detalle · confianza=0.89 · origen=clasificador · esperado=pedir_mas_detalle`
- ✅ **Usuario:** que diferencia tiene con el otro escenario  
  **Bot:** URA Finale son tres años con carreras objetivo y, al final, las Finales URA; las instalaciones suben de nivel entrenando en ellas y el tope es 1400 por stat. Unity Cup añade un equipo que compite cada seis meses en carreras de equipo, entrenamientos Unity con llamas, Spirit Burst y un rango de equipo que define el nivel de las instalaciones; el tope es 1300 (Wit 1800).  
  `intención=mejor_escenario · confianza=0.94 · origen=clasificador · esperado=mejor_escenario`
- ✅ **Usuario:** cuantas carreras puedo correr antes de descansar  
  **Bot:** Carreras G1 por año para Maruzensky (aptitud A en Mile): Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m); Classic: Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m) y Mile Championship (noviembre, 1600 m); Senior: Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m) y Victoria Mile (mayo, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.94 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** que carreras extras me recomiendas hacer  
  **Bot:** Calendario de G1 por año para Maruzensky (aptitud A en Mile): Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m); Classic: Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m) y Mile Championship (noviembre, 1600 m); Senior: Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m) y Victoria Mile (mayo, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.91 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** que carreras puedo hacer  
  **Bot:** Calendario de G1 por año para Maruzensky (aptitud A en Mile): Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m); Classic: Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m) y Mile Championship (noviembre, 1600 m); Senior: Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m) y Victoria Mile (mayo, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.95 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** que son los fans  
  **Bot:** Fans: Seguidores que ganas al correr y quedar en buenos puestos. Algunos objetivos piden un número mínimo de fans, así que conviene juntarlos con carreras extra de grado alto; las carreras más importantes dan más fans.  
  `intención=planificar_carreras · confianza=0.99 · origen=clasificador · esperado=info_general_juego/planificar_carreras`
- ✅ **Usuario:** para que sirven los fans  
  **Bot:** Fans: Seguidores que ganas al correr y quedar en buenos puestos. Algunos objetivos piden un número mínimo de fans, así que conviene juntarlos con carreras extra de grado alto; las carreras más importantes dan más fans.  
  `intención=planificar_carreras · confianza=0.99 · origen=clasificador · esperado=info_general_juego/planificar_carreras`
- ✅ **Usuario:** como entreno a una uma?  
  **Bot:** En resumen: entrena mientras tengas energía y poco riesgo de fallo, descansa cuando la energía esté baja, sube el ánimo con recreación y usa la enfermería solo si aparece una condición negativa.  
  `intención=entrenamiento_basico · confianza=0.61 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** como entreno a una uma  
  **Bot:** Cada turno del modo carrera eliges una acción: entrenar (Speed, Stamina, Power, Guts o Wit), descansar para recuperar energía, salir de recreación para subir el ánimo, ir a la enfermería si hay una condición negativa o correr. Entrenar gasta energía y, con poca energía, sube la probabilidad de fallo.  
  `intención=entrenamiento_basico · confianza=0.61 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** como entreno  
  **Bot:** La clave del entrenamiento es administrar dos barras: la energía (se gasta al entrenar, se recupera descansando) y el ánimo (se sube con recreación). Si el porcentaje de fallo está alto, descansa; si el ánimo baja de Bueno, sal de recreación.  
  `intención=entrenamiento_basico · confianza=0.82 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** que es el animo  
  **Bot:** Ánimo: Estado de humor de la uma en 5 niveles: Pésimo, Malo, Normal, Bueno y Excelente. Aumenta o reduce lo que ganas al entrenar y afecta el rendimiento en carrera; se sube con recreación y con algunos eventos.  
  `intención=entrenamiento_basico · confianza=0.97 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** cual es el maximo de los stats  
  **Bot:** Límite de stats en URA Finale: 1400 en cada stat. Límite de stats en Unity Cup: 1300 en Speed, Stamina, Power y Guts, y 1800 en Wit.  
  `intención=stats_funcion · confianza=0.97 · origen=clasificador · esperado=info_escenario/stats_funcion`
- ✅ **Usuario:** cual es el rango maximo  
  **Bot:** Rango de la uma: Calificación final de la uma al terminar la carrera, calculada a partir de sus stats y habilidades; va de G hasta SS. Como referencia: B desde 6.500 puntos, B+ desde 8.200, A desde 10.000 y A+ desde 12.100. Se sube con stats altos y comprando más habilidades.  
  `intención=info_general_juego · confianza=0.73 · origen=clasificador · esperado=info_general_juego`
- ✅ **Usuario:** cual es el rango maximo de las habilidades  
  **Bot:** Tipos de habilidad: Hay habilidades normales (blancas), raras (doradas, más fuertes y caras), la habilidad única de cada uma y habilidades negativas (moradas). Por color: amarillas dan velocidad o aceleración, verdes son pasivas, azules recuperan resistencia y rojas perjudican a los rivales. Al aprender una dorada también aprendes su versión normal.  
  `intención=habilidades_comprar · confianza=0.69 · origen=clasificador · esperado=habilidades_comprar`
- ✅ **Usuario:** que habilidades me recomiendas para front  
  **Bot:** Habilidades para front runner: Para escapistas (front runner): Front Runner Savvy, Front Runner Straightaways, Front Runner Corners, Early Lead o Taking the Lead, Fast-Paced y Escape Artist. Groundwork es muy fuerte para escapistas, pero necesita que se activen 3 habilidades al inicio de la carrera; Concentration reduce el tiempo perdido por una mala salida.  
  `intención=habilidades_comprar · confianza=0.98 · origen=clasificador · esperado=habilidades_comprar`
- ✅ **Usuario:** habilidades para front  
  **Bot:** Habilidades para front runner: Para escapistas (front runner): Front Runner Savvy, Front Runner Straightaways, Front Runner Corners, Early Lead o Taking the Lead, Fast-Paced y Escape Artist. Groundwork es muy fuerte para escapistas, pero necesita que se activen 3 habilidades al inicio de la carrera; Concentration reduce el tiempo perdido por una mala salida.  
  `intención=habilidades_comprar · confianza=1.00 · origen=clasificador · esperado=habilidades_comprar`
- ✅ **Usuario:** cual es el rango maximo de las aptitudes  
  **Bot:** Aptitud: Letra que indica qué tan bien corre una uma en una pista, distancia o estilo. Va de G (peor) a S (mejor); lo recomendable es correr con A o superior.  
  `intención=distancias_aptitudes · confianza=0.39 · origen=clasificador · esperado=distancias_aptitudes`


## 8. Nombres y términos mal escritos

**Caso 1**

- ✅ **Usuario:** quien es silense suzuka  
  **Bot:** Supongo que hablas de Silence Suzuka. Silence Suzuka es una escapista (front runner) silenciosa que disfruta correr al frente para ver el paisaje que nadie más ve. Es compañera de cuarto de Special Week. Ficha: aptitud A en pista pasto (turf), distancia Mile, Media y estilo Escapista (front runner). Crecimiento: Speed +20%, Guts +10%. Objetivos de stats: Speed 1500, Stamina 700, Power 1200, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=1.00 · origen=clasificador · esperado=info_personaje`

**Caso 2**

- ✅ **Usuario:** info de golship  
  **Bot:** Supongo que hablas de Gold Ship. Gold Ship es una uma excéntrica, bromista e impredecible, tanto dentro como fuera de la pista. Destaca en carreras de distancia larga. En carrera rinde mejor en pasto (turf), Media, Larga y estilo Remate (end closer). Crecimiento: Stamina +20%, Power +10%. Metas de stats: Speed 1500, Stamina 1000, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=1.00 · origen=clasificador · esperado=info_personaje`

**Caso 3**

- ✅ **Usuario:** hablame de kitasa black  
  **Bot:** Supongo que hablas de Kitasan Black. Kitasan Black es la protagonista de la tercera temporada del anime: alegre, servicial y admiradora de Tokai Teio. Es gran amiga de Satono Diamond. En carrera rinde mejor en pasto (turf), Media, Larga y estilo Escapista (front runner). Crecimiento: Speed +20%, Stamina +10%. Metas de stats: Speed 1400, Stamina 1000, Power 1000, Guts 500 y Wit 800.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=_uma_o_carta/info_personaje`

**Conversación 4**

- ✅ **Usuario:** quien es mcquin  
  **Bot:** No reconocí ese nombre. ¿Te refieres a Mejiro McQueen?  
  `intención=info_personaje · confianza=0.45 · origen=regla · esperado=info_personaje/uma_recomendada`
- ✅ **Usuario:** si  
  **Bot:** Mejiro McQueen es la heredera de la familia Mejiro, elegante y especialista en larga distancia. Su objetivo es ganar el Tenno Sho de primavera, como marca la tradición de su familia. En carrera rinde mejor en pasto (turf), Media, Larga y estilo Líder (pace chaser). Crecimiento: Stamina +20%, Wit +10%. Metas de stats: Speed 1400, Stamina 1000, Power 1000, Guts 500 y Wit 800.  
  `intención=info_personaje · confianza=- · origen=aclaracion · esperado=info_personaje`

**Caso 5**

- ✅ **Usuario:** que es la enfermria  
  **Bot:** Enfermería: Acción para curar condiciones negativas que aparecen por eventos o fallos. Solo conviene usarla si la condición perjudica el entrenamiento o la carrera.  
  `intención=entrenamiento_basico · confianza=0.98 · origen=clasificador · esperado=entrenamiento_basico`

**Caso 6**

- ✅ **Usuario:** que es un spirit brust  
  **Bot:** Unity Cup: Spirit Burst: Cuando la barra de espíritu de un miembro está llena, el siguiente entrenamiento Unity con él provoca un Spirit Burst. Da muchas stats al miembro, stats moderadas a tu uma y una pista (hint) de habilidad; en Wit además recupera energía.  
  `intención=info_escenario · confianza=0.99 · origen=clasificador · esperado=info_escenario`

**Caso 7**

- ✅ **Usuario:** para que sirve la stamna  
  **Bot:** Stamina: Cuánto tiempo mantiene la velocidad durante la carrera. Clave en distancias largas.  
  `intención=stats_funcion · confianza=0.99 · origen=clasificador · esperado=stats_funcion`


## 9. Regresión: segundo chat de prueba del usuario (26/11/2026)

**Conversación 1**

- ✅ **Usuario:** que es el juego?  
  **Bot:** En el modo carrera eliges una uma, armas un mazo de 6 cartas de soporte y la entrenas a lo largo de su carrera (Junior, Classic y Senior): cada turno decides entre entrenar, descansar o correr. Al final se evalúa su desempeño. ¿Quieres que te explique cómo funcionan los stats o las cartas de soporte?  
  `intención=info_general_juego · confianza=0.99 · origen=clasificador · esperado=info_general_juego`
- ✅ **Usuario:** de que va el juego?  
  **Bot:** Resumen rápido: entrenas a una uma, la apoyas con cartas de soporte y herencias (las chispas de otras umas) y compites en carreras donde cuentan sus aptitudes de pista, distancia y estilo. Dime qué te interesa (personajes, cartas, stats…) y te lo explico con más detalle.  
  `intención=info_general_juego · confianza=1.00 · origen=clasificador · esperado=info_general_juego`
- ✅ **Usuario:** como se juega?  
  **Bot:** Cómo se juega: 1) Elige una uma, 2) arma un mazo de 6 cartas de soporte (5 tuyas y 1 prestada), 3) elige 2 padres de herencia, 4) entrénala tres años cumpliendo sus carreras objetivo y 5) al final compra habilidades y queda como veterana. Las veteranas sirven como padres de nuevas umas y para los modos competitivos (Team Trials y Champions Meeting).  
  `intención=info_general_juego · confianza=0.98 · origen=contexto · esperado=info_general_juego`
- ✅ **Usuario:** que carreras me recomienddas correr antes del primer año?  
  **Bot:** Calendario de G1 del año Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m), Hanshin Juvenile Fillies (diciembre, 1600 m) y Hopeful Stakes (diciembre, 2000 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.96 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** que carreras me recomiendas correr antes del año señior?  
  **Bot:** Calendario de G1 del año Classic: Oka Sho (abril, 1600 m), Satsuki Sho (abril, 2000 m), NHK Mile Cup (mayo, 1600 m), Japanese Oaks (Yushun Himba) (mayo, 2400 m), Japanese Derby (Tokyo Yushun) (mayo, 2400 m), Japan Dirt Derby (julio, 2000 m tierra), Shuka Sho (octubre, 2000 m), Kikuka Sho (octubre, 3000 m), Yasuda Kinen (junio, 1600 m), Takarazuka Kinen (junio, 2200 m), Sprinters Stakes (septiembre, 1200 m), Tenno Sho (Otoño) (octubre, 2000 m), Queen Elizabeth II Cup (noviembre, 2200 m), Mile Championship (noviembre, 1600 m), Japan Cup (noviembre, 2400 m), Champions Cup (diciembre, 1800 m tierra), Arima Kinen (diciembre, 2500 m) y Tokyo Daishoten (diciembre, 2000 m tierra). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.99 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** que cartas me recomiendas para mi priimer mazo?  
  **Bot:** Si eres nuevo, arma tu mazo con cartas fáciles de conseguir (cualquiera de los dos escenarios): Haru Urara (Urara's Day Off!) [SSR Guts], Narita Brian (Two Pieces) [SSR Speed], Daiwa Scarlet (Nothing Hard Work Can't Solve!) [SR Wit], Mejiro McQueen (Your Team Ace) [SSR Stamina], Aoi Kiryuin (Trainer's Teamwork) [SR Pal] y Sweep Tosho (Lamplit Training of a Witch-to-Be) [SR Speed]. Por qué: Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Narita Brian (Speed, el stat más importante, fácil de conseguir, eficiencia de entrenamiento 10%); Daiwa Scarlet (sube Wit, fácil de conseguir, bono de amistad 25%); Mejiro McQueen (sube Stamina, fácil de conseguir, eficiencia de entrenamiento 10%); Aoi Kiryuin (carta amiga (Pal) que ayuda con energía y eventos, fácil de conseguir); Sweep Tosho (sube Speed, fácil de conseguir, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=1.00 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** si soy nuevo no tengo ssr  
  **Bot:** Si eres nuevo, arma tu mazo con cartas fáciles de conseguir (cualquiera de los dos escenarios): Haru Urara (Urara's Day Off!) [SSR Guts], Narita Brian (Two Pieces) [SSR Speed], Daiwa Scarlet (Nothing Hard Work Can't Solve!) [SR Wit], Mejiro McQueen (Your Team Ace) [SSR Stamina], Aoi Kiryuin (Trainer's Teamwork) [SR Pal] y Sweep Tosho (Lamplit Training of a Witch-to-Be) [SR Speed]. Por qué: Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Narita Brian (Speed, el stat más importante, fácil de conseguir, eficiencia de entrenamiento 10%); Daiwa Scarlet (sube Wit, fácil de conseguir, bono de amistad 25%); Mejiro McQueen (sube Stamina, fácil de conseguir, eficiencia de entrenamiento 10%); Aoi Kiryuin (carta amiga (Pal) que ayuda con energía y eventos, fácil de conseguir); Sweep Tosho (sube Speed, fácil de conseguir, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.42 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** si soy nuevo no tengo las ssr que mencionas  
  **Bot:** Si eres nuevo, arma tu mazo con cartas fáciles de conseguir (cualquiera de los dos escenarios): Haru Urara (Urara's Day Off!) [SSR Guts], Narita Brian (Two Pieces) [SSR Speed], Daiwa Scarlet (Nothing Hard Work Can't Solve!) [SR Wit], Mejiro McQueen (Your Team Ace) [SSR Stamina], Aoi Kiryuin (Trainer's Teamwork) [SR Pal] y Sweep Tosho (Lamplit Training of a Witch-to-Be) [SR Speed]. Por qué: Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Narita Brian (Speed, el stat más importante, fácil de conseguir, eficiencia de entrenamiento 10%); Daiwa Scarlet (sube Wit, fácil de conseguir, bono de amistad 25%); Mejiro McQueen (sube Stamina, fácil de conseguir, eficiencia de entrenamiento 10%); Aoi Kiryuin (carta amiga (Pal) que ayuda con energía y eventos, fácil de conseguir); Sweep Tosho (sube Speed, fácil de conseguir, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.67 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** que son los carats?  
  **Bot:** Carats: Moneda premium del juego: se usa para las tiradas (scouts) de personajes y cartas; una tirada de 10 cuesta 1,500 carats. Se consiguen con el bono diario de inicio de sesión, misiones, capítulos de la historia, eventos, ganando por primera vez cada carrera con grado y en las carreras diarias; también se compran con dinero real. Conviene usarlos solo para tiradas.  
  `intención=monedas_gacha · confianza=1.00 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como consigo cartas?  
  **Bot:** Tiradas (scouts): Las cartas y los personajes se consiguen con tiradas: el Pretty Derby Scout da personajes y el Support Card Scout da cartas; cada tirada de 10 garantiza al menos una SR o una uma de 2★. Tras 200 tiradas en un mismo banner puedes elegir la carta o uma destacada con los puntos de intercambio; esos puntos no pasan al siguiente banner (se convierten en Clovers).  
  `intención=monedas_gacha · confianza=0.83 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como consigo carats  
  **Bot:** Carats: Moneda premium del juego: se usa para las tiradas (scouts) de personajes y cartas; una tirada de 10 cuesta 1,500 carats. Se consiguen con el bono diario de inicio de sesión, misiones, capítulos de la historia, eventos, ganando por primera vez cada carrera con grado y en las carreras diarias; también se compran con dinero real. Conviene usarlos solo para tiradas.  
  `intención=monedas_gacha · confianza=1.00 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** por cuales cartas debería tirar cuando regresen  
  **Bot:** Prioriza tirar por cartas de soporte antes que por personajes: el juego regala selectores de personajes, pero las cartas deciden la fuerza de tu cuenta. Mi recomendación para cualquiera de los dos escenarios: Fine Motion (Wave of Gratitude) [SSR Wit], Kitasan Black (Fire at My Heels) [SSR Speed], Nice Nature (Daring to Dream) [SSR Wit], Haru Urara (Urara's Day Off!) [SSR Guts], Biko Pegasus (Double Carrot Punch!) [SSR Speed] y Super Creek (Piece of Mind) [SSR Stamina]. Por qué: Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Kitasan Black (Speed, el stat más importante, eficiencia de entrenamiento 15%); Nice Nature (sube Wit, eficiencia de entrenamiento 15%); Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Biko Pegasus (sube Speed, eficiencia de entrenamiento 20%); Super Creek (sube Stamina, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.96 · origen=clasificador · esperado=cartas_recomendadas/monedas_gacha`
- ✅ **Usuario:** que es el team trials?  
  **Bot:** Team Trials: Modo PvP en el que tu equipo de veteranas compite contra equipos de otros jugadores de rango parecido; un equipo completo tiene 15 umas repartidas en Sprint, Mile, Media, Larga y Tierra. Te ubican en una clase según tus puntos y recibes recompensas por clase; las primeras clases usan menos veteranas (1 en clase 1, 2 en clase 2 y 3 desde la clase 3).  
  `intención=modos_juego · confianza=1.00 · origen=clasificador · esperado=modos_juego`
- ✅ **Usuario:** que debo de priorizar en los primeros turnos?  
  **Bot:** Prioridades al inicio: En los primeros turnos (año Junior) prioriza entrenar donde aparezcan más cartas de soporte para subir su vínculo a naranja y desbloquear los entrenamientos arcoíris. Después, concéntrate en Speed y en el stat clave de su distancia (Stamina para carreras largas), sin descuidar la energía.  
  `intención=entrenamiento_basico · confianza=0.26 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** que debo priorizar en la unity cup?  
  **Bot:** Te explico Unity Cup. estrategia en Unity Cup: Prioriza los entrenamientos con 2 o más llamas, porque además de subir a tus compañeros dan stats y puntos de habilidad extra a tu uma, y los que estén a punto de provocar un Spirit Burst. Los Spirit Burst en Wit además recuperan energía; ganar carreras de equipo y hacer entrenamientos Unity sube el rango del equipo, que a su vez sube el nivel de las instalaciones.  
  `intención=info_escenario · confianza=0.92 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** cuanto es el máximo del nivel de cartas?  
  **Bot:** Nivel máximo de las cartas: El nivel máximo depende de la rareza y de cuántas veces rompiste su límite: las SSR llegan a 30, 35, 40, 45 y 50, y las SR a 25, 30, 35, 40 y 45 (de 0LB a MLB). Cada copia repetida sube el tope 5 niveles; se necesitan 4 copias extra para el máximo (MLB). Los niveles se suben con puntos de apoyo y monies.  
  `intención=subir_nivel · confianza=0.91 · origen=clasificador · esperado=subir_nivel`
- ✅ **Usuario:** como consigo los glitter?  
  **Bot:** Dream Glimmer: Material raro para subir el potencial de una uma del nivel 3 en adelante. Se consigue sobre todo en las recompensas por puntos de eventos y en el intercambio de herraduras de la tienda.  
  `intención=monedas_gacha · confianza=0.83 · origen=clasificador · esperado=monedas_gacha/subir_nivel`
- ✅ **Usuario:** que es el glimmer?  
  **Bot:** Dream Glimmer: Material raro para subir el potencial de una uma del nivel 3 en adelante. Se consigue sobre todo en las recompensas por puntos de eventos y en el intercambio de herraduras de la tienda.  
  `intención=monedas_gacha · confianza=0.76 · origen=clasificador · esperado=monedas_gacha/subir_nivel`
- ✅ **Usuario:** para que sirven las herraduras?  
  **Bot:** Herraduras (cleats): Monedas de intercambio que obtienes al convertir cartas repetidas: las R dan herraduras plateadas, las SR doradas y las SSR arcoíris (1 SSR = 10 arcoíris). Se gastan en el intercambio de herraduras (Cleat Exchange) de la tienda: boletos de tirada, estandartes y Dream Glimmer (50 doradas o 5 arcoíris por cada uno). Convierte solo copias que ya no necesites: la carta convertida se pierde.  
  `intención=monedas_gacha · confianza=0.97 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como consigo herraduras plateadas, doradas y arcoiris?  
  **Bot:** Herraduras (cleats): Monedas de intercambio que obtienes al convertir cartas repetidas: las R dan herraduras plateadas, las SR doradas y las SSR arcoíris (1 SSR = 10 arcoíris). Se gastan en el intercambio de herraduras (Cleat Exchange) de la tienda: boletos de tirada, estandartes y Dream Glimmer (50 doradas o 5 arcoíris por cada uno). Convierte solo copias que ya no necesites: la carta convertida se pierde.  
  `intención=monedas_gacha · confianza=1.00 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como puedo competir con otras personas?  
  **Bot:** Competir con otros jugadores: Puedes competir contra otros jugadores en Team Trials (siempre disponible) y en Champions Meeting (torneo mensual). Ambos usan tus umas veteranas, así que primero necesitas entrenar varias en el modo carrera.  
  `intención=modos_juego · confianza=0.20 · origen=clasificador+entidades · esperado=modos_juego`
- ✅ **Usuario:** donde puedo comprar cosas?  
  **Bot:** Tienda: La tienda tiene varias secciones de intercambio: Friend Points, Club Points, herraduras (Cleats), Clovers, estatuas de diosa, vales y ofertas diarias. Lo más recomendable para canjear son boletos de tirada, Star Pieces y las cartas del intercambio de Club Points.  
  `intención=monedas_gacha · confianza=0.32 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como consigo monedas?  
  **Bot:** Monies: Moneda básica: sirve para subir el potencial de las umas, el nivel de las cartas de soporte y comprar objetos. Se gana en el modo carrera, en misiones, en eventos y en las carreras diarias (por ejemplo, la Moonlight Sho).  
  `intención=monedas_gacha · confianza=0.91 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como consigo puntos de apoyo?  
  **Bot:** Puntos de apoyo: Moneda para subir de nivel las cartas de soporte. Se obtienen al terminar carreras del modo carrera, en eventos, al transferir veteranas, en las carreras diarias, en Team Trials y en la tienda.  
  `intención=monedas_gacha · confianza=0.74 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** como puedo curar las enfermedades?  
  **Bot:** Condiciones negativas: Estados malos (en azul) que salen en eventos o al fallar un entrenamiento, más si la energía está baja; por ejemplo bajan el ánimo, quitan energía, suben la probabilidad de fallo (Practice Poor) o impiden subir Speed (Metabolismo lento). Se quitan en la enfermería, a veces con la visita al santuario en la recreación o con eventos de la carta de Tazuna Hayakawa.  
  `intención=entrenamiento_basico · confianza=0.70 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** se pueden enfermar las umas?  
  **Bot:** Enfermería: Acción para curar condiciones negativas que aparecen por eventos o fallos. Solo conviene usarla si la condición perjudica el entrenamiento o la carrera.  
  `intención=entrenamiento_basico · confianza=0.55 · origen=clasificador · esperado=entrenamiento_basico`
- ✅ **Usuario:** que me recomiendas de herencias?  
  **Bot:** Padres recomendados: Para empezar, usa como padres umas con estrellas azules de Speed o Stamina y una estrella rosa en la distancia o pista que necesite tu nueva uma; si no tienes, toma prestado el legado de un amigo. Para conseguir estrellas de 3★: la azul necesita más de 600 en ese stat, la rosa una aptitud A o superior y la verde una uma de 3★ o más.  
  `intención=herencias · confianza=0.98 · origen=clasificador · esperado=herencias`
- ✅ **Usuario:** cual es el recomendado de estrellas para herencias?  
  **Bot:** Nivel de las estrellas (★): Cada estrella de herencia tiene un nivel de 1★ a 3★; más nivel da más stats o más probabilidad de mejorar la aptitud. Una estrella azul da +5, +12 o +21 al stat según su nivel. Lo recomendado es buscar estrellas azules de 3★ en Speed o Stamina; la meta habitual es una uma de 9★: un padre con estrella azul de 3★ cuyos dos padres también la tienen de 3★.  
  `intención=herencias · confianza=0.97 · origen=clasificador · esperado=herencias`
- ✅ **Usuario:** recomiendame un calendario para unity cup  
  **Bot:** Estas son las G1 por año: Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m), Hanshin Juvenile Fillies (diciembre, 1600 m) y Hopeful Stakes (diciembre, 2000 m); Classic: Oka Sho (abril, 1600 m), Satsuki Sho (abril, 2000 m), NHK Mile Cup (mayo, 1600 m), Japanese Oaks (Yushun Himba) (mayo, 2400 m), Japanese Derby (Tokyo Yushun) (mayo, 2400 m), Japan Dirt Derby (julio, 2000 m tierra), Shuka Sho (octubre, 2000 m), Kikuka Sho (octubre, 3000 m), Yasuda Kinen (junio, 1600 m), Takarazuka Kinen (junio, 2200 m), Sprinters Stakes (septiembre, 1200 m), Tenno Sho (Otoño) (octubre, 2000 m), Queen Elizabeth II Cup (noviembre, 2200 m), Mile Championship (noviembre, 1600 m), Japan Cup (noviembre, 2400 m), Champions Cup (diciembre, 1800 m tierra), Arima Kinen (diciembre, 2500 m) y Tokyo Daishoten (diciembre, 2000 m tierra); Senior: Yasuda Kinen (junio, 1600 m), Takarazuka Kinen (junio, 2200 m), Sprinters Stakes (septiembre, 1200 m), Tenno Sho (Otoño) (octubre, 2000 m), Queen Elizabeth II Cup (noviembre, 2200 m), Mile Championship (noviembre, 1600 m), Japan Cup (noviembre, 2400 m), Champions Cup (diciembre, 1800 m tierra), Arima Kinen (diciembre, 2500 m), Tokyo Daishoten (diciembre, 2000 m tierra), February Stakes (febrero, 1600 m tierra), Takamatsunomiya Kinen (marzo, 1200 m), Osaka Hai (abril, 2000 m), Tenno Sho (Primavera) (abril-mayo, 3200 m) y Victoria Mile (mayo, 1600 m). En Unity Cup recuerda las carreras de equipo: ganas el enfrentamiento si ganas al menos 3 de las 5 carreras; hay 4 rondas (fin de Junior, mitad y fin de Classic, mitad de Senior) y la final contra Team Zenith. Al terminar cada ronda tu uma gana stats y puntos de habilidad según el resultado, y sube el rango del equipo. Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.14 · origen=clasificador+entidades · esperado=planificar_carreras`
- ✅ **Usuario:** como consigo las cartas gratis?  
  **Bot:** Cartas gratis: Además de las tiradas, hay cartas que se reparten gratis en eventos y bonos de inicio de sesión (por ejemplo, Silence Suzuka SSR de Stamina en el medio aniversario) y cartas que se canjean en la tienda con Club Points. Las SR son mucho más fáciles de llevar al máximo de límite que las SSR, así que son la base de un mazo sin gastar.  
  `intención=monedas_gacha · confianza=0.87 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** que es la amitad?  
  **Bot:** Vínculo: Barra de relación con cada carta de soporte que sube al entrenar con ella y en sus eventos. Al llegar a naranja habilita el entrenamiento de amistad (arcoíris).  
  `intención=cartas_soporte · confianza=0.95 · origen=clasificador · esperado=cartas_soporte`
- ✅ **Usuario:** que son los rangos?  
  **Bot:** Rango de la uma: Calificación final de la uma al terminar la carrera, calculada a partir de sus stats y habilidades; va de G hasta SS. Como referencia: B desde 6.500 puntos, B+ desde 8.200, A desde 10.000 y A+ desde 12.100. Se sube con stats altos y comprando más habilidades.  
  `intención=info_general_juego · confianza=0.89 · origen=clasificador · esperado=info_general_juego`
- ✅ **Usuario:** cuando me recomiendas usar las llamas?  
  **Bot:** Te explico Unity Cup. estrategia en Unity Cup: Prioriza los entrenamientos con 2 o más llamas, porque además de subir a tus compañeros dan stats y puntos de habilidad extra a tu uma, y los que estén a punto de provocar un Spirit Burst. Los Spirit Burst en Wit además recuperan energía; ganar carreras de equipo y hacer entrenamientos Unity sube el rango del equipo, que a su vez sube el nivel de las instalaciones.  
  `intención=info_escenario · confianza=0.72 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** como consigo dinero?  
  **Bot:** Monies: Moneda básica: sirve para subir el potencial de las umas, el nivel de las cartas de soporte y comprar objetos. Se gana en el modo carrera, en misiones, en eventos y en las carreras diarias (por ejemplo, la Moonlight Sho).  
  `intención=monedas_gacha · confianza=0.97 · origen=clasificador · esperado=monedas_gacha`
- ✅ **Usuario:** para que sirven las carreras diarias?  
  **Bot:** Carreras diarias: Carreras que puedes correr cada día para ganar puntos de apoyo, monies y carats. Se desbloquean al llegar al rango de equipo E y se reinician a diario.  
  `intención=modos_juego · confianza=0.99 · origen=clasificador · esperado=modos_juego`
- ✅ **Usuario:** para que sirven las carreras diarias legendarias?  
  **Bot:** Legend Races: Carreras contra umas legendarias controladas por el juego; sirven sobre todo para conseguir Star Pieces de esas umas. Las Daily Legend Races rotan las umas disponibles y permiten juntar piezas de una uma concreta cada día.  
  `intención=modos_juego · confianza=1.00 · origen=clasificador · esperado=modos_juego`
- ✅ **Usuario:** que son los eventos?  
  **Bot:** Eventos: Durante el modo carrera aparecen eventos de la uma, de tus cartas de soporte o del escenario en los que eliges una opción que da stats, habilidades, energía o vínculo. Fuera del modo carrera también hay eventos por tiempo limitado, que dan monies, puntos de apoyo, Dream Glimmer y a veces cartas gratis.  
  `intención=info_general_juego · confianza=0.97 · origen=clasificador · esperado=info_general_juego/modos_juego`
- ✅ **Usuario:** para que sirven las estrellas de personajes?  
  **Bot:** Estrellas de personaje: Las umas tienen de 1★ a 5★; cada estrella sube sus stats iniciales y el nivel de su habilidad única (a 5★ puede llegar a nivel 6). Se suben con Star Pieces de esa uma: 50 para 2★, 100 para 3★, 200 para 4★ y 300 para 5★ (650 en total). Al llegar a 3★ su habilidad única mejora.  
  `intención=subir_nivel · confianza=0.98 · origen=clasificador · esperado=subir_nivel`
- ✅ **Usuario:** hasta cuantas estrellas puede llegar un personje?  
  **Bot:** Estrellas de personaje: Las umas tienen de 1★ a 5★; cada estrella sube sus stats iniciales y el nivel de su habilidad única (a 5★ puede llegar a nivel 6). Se suben con Star Pieces de esa uma: 50 para 2★, 100 para 3★, 200 para 4★ y 300 para 5★ (650 en total). Al llegar a 3★ su habilidad única mejora.  
  `intención=subir_nivel · confianza=0.70 · origen=clasificador · esperado=subir_nivel`
- ✅ **Usuario:** como consigo estrellas de personajes?  
  **Bot:** Estrellas de personaje: Las umas tienen de 1★ a 5★; cada estrella sube sus stats iniciales y el nivel de su habilidad única (a 5★ puede llegar a nivel 6). Se suben con Star Pieces de esa uma: 50 para 2★, 100 para 3★, 200 para 4★ y 300 para 5★ (650 en total). Al llegar a 3★ su habilidad única mejora.  
  `intención=subir_nivel · confianza=0.57 · origen=clasificador · esperado=subir_nivel`
- ✅ **Usuario:** como mejoro el potencial de un personaje?  
  **Bot:** Potencial: El potencial (niveles 1 a 5) desbloquea habilidades innatas que la uma puede aprender en el modo carrera, casi siempre acordes a sus aptitudes. Se sube con zapatos, estandartes y monies; del nivel 3 en adelante también pide Dream Glimmer (2 para pasar al nivel 4). Hazlo antes de iniciar la carrera.  
  `intención=subir_nivel · confianza=1.00 · origen=clasificador · esperado=subir_nivel`


## 10. Funciones nuevas: mazo de principiante, mejor uma, calendario y cartas iniciales

**Caso 1**

- ✅ **Usuario:** cual uma me recomiendas para correr en tierra  
  **Bot:** Para tierra (dirt), las mejores opciones de mi base son: Haru Urara (tierra A) y Smart Falcon (tierra A).  
  `intención=uma_recomendada · confianza=0.92 · origen=clasificador · esperado=uma_recomendada`

**Caso 2**

- ✅ **Usuario:** mejor uma escapista para milla  
  **Bot:** Para Mile y Escapista (front runner), las mejores opciones de mi base son: Smart Falcon (Mile A, Escapista A), Silence Suzuka (Mile A, Escapista A), Daiwa Scarlet (Mile A, Escapista A) y Maruzensky (Mile A, Escapista A).  
  `intención=uma_recomendada · confianza=1.00 · origen=clasificador · esperado=uma_recomendada`

**Caso 3**

- ✅ **Usuario:** que uma uso para el kikuka sho  
  **Bot:** Umas con buena aptitud para Larga y pasto (turf) (como Kikuka Sho): Gold Ship (Larga A, pasto A), Matikane Tannhauser (Larga A, pasto A), Mayano Top Gun (Larga A, pasto A), Mejiro McQueen (Larga A, pasto A) y Narita Brian (Larga A, pasto A).  
  `intención=uma_recomendada · confianza=0.98 · origen=clasificador · esperado=uma_recomendada`

**Caso 4**

- ✅ **Usuario:** que uma conviene para 3200 metros  
  **Bot:** Para Larga, las mejores opciones de mi base son: Gold Ship (Larga A), Matikane Tannhauser (Larga A), Mayano Top Gun (Larga A), Mejiro McQueen (Larga A) y Narita Brian (Larga A).  
  `intención=uma_recomendada · confianza=0.98 · origen=clasificador · esperado=uma_recomendada`

**Caso 5**

- ✅ **Usuario:** armame un mazo para principiantes en unity cup  
  **Bot:** Mazo para empezar con cartas fáciles de conseguir (Unity Cup): Haru Urara (Urara's Day Off!) [SSR Guts], Riko Kashimoto (Tracen Academy) [R Pal], Narita Brian (Two Pieces) [SSR Speed], Mejiro McQueen (Your Team Ace) [SSR Stamina], Daiwa Scarlet (Nothing Hard Work Can't Solve!) [SR Wit] y Marvelous Sunday (A Marvelous ☆ Plan) [SR Wit]. Por qué: Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Riko Kashimoto (carta amiga (Pal) que ayuda con energía y eventos, pensada para Unity Cup, fácil de conseguir); Narita Brian (Speed, el stat más importante, fácil de conseguir, eficiencia de entrenamiento 10%); Mejiro McQueen (sube Stamina, fácil de conseguir, eficiencia de entrenamiento 10%); Daiwa Scarlet (sube Wit, fácil de conseguir, bono de amistad 25%); Marvelous Sunday (sube Wit, fácil de conseguir, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.99 · origen=clasificador · esperado=cartas_recomendadas`

**Caso 6**

- ✅ **Usuario:** con que cartas empieza un jugador  
  **Bot:** Recompensas iniciales: Las tiradas del tutorial son gratis y fijas: todos los jugadores reciben las mismas aprendices y cartas de soporte. Al terminar el tutorial recibes un boleto para elegir una uma de 3★ y carats en el buzón. En el lanzamiento global también se regalaron boletos de carta SSR al azar; los regalos de inicio cambian según la campaña vigente, así que revisa el buzón (Presents).  
  `intención=monedas_gacha · confianza=0.90 · origen=clasificador · esperado=monedas_gacha`

**Caso 7**

- ✅ **Usuario:** que carreras g1 hay en el segundo año  
  **Bot:** Calendario de G1 del año Classic: Oka Sho (abril, 1600 m), Satsuki Sho (abril, 2000 m), NHK Mile Cup (mayo, 1600 m), Japanese Oaks (Yushun Himba) (mayo, 2400 m), Japanese Derby (Tokyo Yushun) (mayo, 2400 m), Japan Dirt Derby (julio, 2000 m tierra), Shuka Sho (octubre, 2000 m), Kikuka Sho (octubre, 3000 m), Yasuda Kinen (junio, 1600 m), Takarazuka Kinen (junio, 2200 m), Sprinters Stakes (septiembre, 1200 m), Tenno Sho (Otoño) (octubre, 2000 m), Queen Elizabeth II Cup (noviembre, 2200 m), Mile Championship (noviembre, 1600 m), Japan Cup (noviembre, 2400 m), Champions Cup (diciembre, 1800 m tierra), Arima Kinen (diciembre, 2500 m) y Tokyo Daishoten (diciembre, 2000 m tierra). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=1.00 · origen=clasificador · esperado=planificar_carreras`

**Conversación 8**

- ✅ **Usuario:** quien es gold ship  
  **Bot:** Gold Ship es una uma excéntrica, bromista e impredecible, tanto dentro como fuera de la pista. Destaca en carreras de distancia larga. Aptitudes A: pista pasto (turf), distancia Media, Larga, estilo Remate (end closer). Crece en Stamina +20%, Power +10%. Para sus objetivos necesitas Speed 1500, Stamina 1000, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=1.00 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** dame su calendario de carreras  
  **Bot:** Calendario de G1 por año para Gold Ship (aptitud A en Media y Larga): Junior: Hopeful Stakes (diciembre, 2000 m); Classic: Satsuki Sho (abril, 2000 m), Japanese Oaks (Yushun Himba) (mayo, 2400 m), Japanese Derby (Tokyo Yushun) (mayo, 2400 m), Shuka Sho (octubre, 2000 m), Kikuka Sho (octubre, 3000 m), Takarazuka Kinen (junio, 2200 m), Tenno Sho (Otoño) (octubre, 2000 m), Queen Elizabeth II Cup (noviembre, 2200 m), Japan Cup (noviembre, 2400 m) y Arima Kinen (diciembre, 2500 m); Senior: Takarazuka Kinen (junio, 2200 m), Tenno Sho (Otoño) (octubre, 2000 m), Queen Elizabeth II Cup (noviembre, 2200 m), Japan Cup (noviembre, 2400 m), Arima Kinen (diciembre, 2500 m), Osaka Hai (abril, 2000 m) y Tenno Sho (Primavera) (abril-mayo, 3200 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.99 · origen=clasificador · esperado=planificar_carreras`


## 11. Regresión: tercer chat de prueba del usuario y respuestas a '¿quieres...?' (30/11/2026)

**Conversación 1**

- ✅ **Usuario:** que son las habilidaddes  
  **Bot:** Tipos de habilidad: Hay habilidades normales (blancas), raras (doradas, más fuertes y caras), la habilidad única de cada uma y habilidades negativas (moradas). Por color: amarillas dan velocidad o aceleración, verdes son pasivas, azules recuperan resistencia y rojas perjudican a los rivales. Al aprender una dorada también aprendes su versión normal.  
  `intención=habilidades_comprar · confianza=1.00 · origen=clasificador · esperado=habilidades_comprar`
- ✅ **Usuario:** cuales me recomiendas para front  
  **Bot:** Habilidades para front runner: Para escapistas (front runner): Front Runner Savvy, Front Runner Straightaways, Front Runner Corners, Early Lead o Taking the Lead, Fast-Paced y Escape Artist. Groundwork es muy fuerte para escapistas, pero necesita que se activen 3 habilidades al inicio de la carrera; Concentration reduce el tiempo perdido por una mala salida.  
  `intención=habilidades_comprar · confianza=0.94 · origen=contexto · esperado=habilidades_comprar`

**Caso 2**

- ✅ **Usuario:** como puedo conseguir mas cartas  
  **Bot:** Tiradas (scouts): Las cartas y los personajes se consiguen con tiradas: el Pretty Derby Scout da personajes y el Support Card Scout da cartas; cada tirada de 10 garantiza al menos una SR o una uma de 2★. Tras 200 tiradas en un mismo banner puedes elegir la carta o uma destacada con los puntos de intercambio; esos puntos no pasan al siguiente banner (se convierten en Clovers).  
  `intención=monedas_gacha · confianza=0.85 · origen=clasificador · esperado=monedas_gacha`

**Caso 3**

- ✅ **Usuario:** quien es la especialita??  
  **Bot:** Special Week es la protagonista de la primera temporada del anime: una uma alegre y muy comelona que llega a Tracen desde el campo con el sueño de ser la mejor uma de Japón. Está inspirada en la ganadora del Derby japonés de 1998. Aptitudes A: pista pasto (turf), distancia Media, Larga, estilo Líder (pace chaser), Cierre (late surger). Crece en Stamina +20%, Wit +10%. Para sus objetivos necesitas Speed 1500, Stamina 800, Power 1000, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.95 · origen=clasificador · esperado=info_personaje`

**Caso 4**

- ✅ **Usuario:** quien es la protagonista??  
  **Bot:** En mi base encaja con: Special Week, Tokai Teio, Oguri Cap y Kitasan Black.  
  `intención=info_personaje · confianza=0.41 · origen=regla · esperado=info_personaje`

**Caso 5**

- ✅ **Usuario:** quien es tamamo cross  
  **Bot:** No tengo a ese personaje en mi base de datos. Puedo hablarte de umas como Curren Chan, Nice Nature y Gold Ship.  
  `intención=info_personaje · confianza=0.36 · origen=regla · esperado=info_personaje`

**Caso 6**

- ✅ **Usuario:** dame unmazo para oguri cap para mile  
  **Bot:** Mi recomendación para cualquiera de los dos escenarios: Nice Nature (Daring to Dream) [SSR Wit], Biko Pegasus (Double Carrot Punch!) [SSR Speed], Fuji Kiseki (Well, Look Who's Home) [SR Wit], Vodka (Wild Rider) [SSR Power], Fine Motion (Wave of Gratitude) [SSR Wit] y Biwa Hayahide (Trial Initiation) [SR Power]. (Filtré por: Oguri Cap (Mile y Media) y Mile.) Por qué: Nice Nature (sube Wit, ideal para Cierre (late surger), eficiencia de entrenamiento 15%); Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Fuji Kiseki (sube Wit, encaja con Mile, fácil de conseguir); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Biwa Hayahide (sube Power, ideal para Líder (pace chaser), fácil de conseguir).  
  `intención=cartas_recomendadas · confianza=0.94 · origen=clasificador · esperado=cartas_recomendadas`

**Conversación 7**

- ✅ **Usuario:** hablame de oguri cap  
  **Bot:** Oguri Cap viene de las carreras locales de Kasamatsu y es famosa por su apetito enorme y su fuerza en la recta final. Es la protagonista del manga y anime Cinderella Gray. Aptitudes A: pista pasto (turf), distancia Mile, Media, estilo Líder (pace chaser), Cierre (late surger). Crece en Speed +20%, Power +10%. Para sus objetivos necesitas Speed 1500, Stamina 700, Power 1200, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** dame un calendario para mile  
  **Bot:** Carreras G1 por año para Mile: Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m); Classic: Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m) y Champions Cup (diciembre, 1800 m tierra); Senior: Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m), Champions Cup (diciembre, 1800 m tierra), February Stakes (febrero, 1600 m tierra) y Victoria Mile (mayo, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.68 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** las mejores cartas sr para sprint  
  **Bot:** Cartas recomendadas para cualquiera de los dos escenarios: King Halo (First-Rate Plan) [SR Speed], Sweep Tosho (Lamplit Training of a Witch-to-Be) [SR Speed], Marvelous Sunday (A Marvelous ☆ Plan) [SR Wit], Matikane Fukukitaru (Fate's Forecast) [SR Wit], Tosen Jordan (Turf as Nails) [SR Stamina] y Nishino Flower (Lifting Your Spirits) [SR Power]. Si no tienes SSR, algunas SR también funcionan. (Filtré por: rareza SR y Sprint.) Por qué: King Halo (Speed, el stat más importante, encaja con Sprint, fácil de conseguir); Sweep Tosho (sube Speed, fácil de conseguir, eficiencia de entrenamiento 10%); Marvelous Sunday (sube Wit, fácil de conseguir, eficiencia de entrenamiento 10%); Matikane Fukukitaru (sube Wit, fácil de conseguir, eficiencia de entrenamiento 10%); Tosen Jordan (sube Stamina, fácil de conseguir, bono de amistad 30%); Nishino Flower (sube Power, fácil de conseguir, bono de carrera 10%).  
  `intención=cartas_recomendadas · confianza=0.99 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** las mejores cartas para front  
  **Bot:** Para cualquiera de los dos escenarios, estas cartas están bien valoradas en mi base de datos: Ines Fujin (Watch My Star Fly!) [SSR Guts], Silence Suzuka (Beyond This Shining Moment) [SSR Speed], Seiun Sky (Foolproof Plan) [SSR Stamina], Fine Motion (Wave of Gratitude) [SSR Wit], Sakura Bakushin O (Eat Fast! Yum Fast!) [SSR Speed] y Kitasan Black (Fire at My Heels) [SSR Speed]. (Filtré por: Escapista (front runner).) Por qué: Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Silence Suzuka (Speed, el stat más importante, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Sakura Bakushin O (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Kitasan Black (sube Speed, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=1.00 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** tierra  
  **Bot:** Cartas recomendadas para cualquiera de los dos escenarios: El Condor Pasa (Champion's Passion) [SSR Power], Smart Falcon (My Umadol Way! ☆) [SSR Power], Fine Motion (Wave of Gratitude) [SSR Wit], Kitasan Black (Fire at My Heels) [SSR Speed], Nice Nature (Daring to Dream) [SSR Wit] y Haru Urara (Urara's Day Off!) [SSR Guts]. Si no tienes SSR, algunas SR también funcionan. (Filtré por: tierra (dirt).) Por qué: El Condor Pasa (sube Power, eficiencia de entrenamiento 10%); Smart Falcon (sube Power, eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Kitasan Black (Speed, el stat más importante, eficiencia de entrenamiento 15%); Nice Nature (sube Wit, eficiencia de entrenamiento 15%); Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.42 · origen=contexto · esperado=cartas_recomendadas`

**Caso 8**

- ✅ **Usuario:** que debo de priirizar  
  **Bot:** Prioridades al inicio: En los primeros turnos (año Junior) prioriza entrenar donde aparezcan más cartas de soporte para subir su vínculo a naranja y desbloquear los entrenamientos arcoíris. Después, concéntrate en Speed y en el stat clave de su distancia (Stamina para carreras largas), sin descuidar la energía.  
  `intención=entrenamiento_basico · confianza=0.26 · origen=clasificador · esperado=entrenamiento_basico`

**Conversación 9**

- ✅ **Usuario:** ¿que stat dedo de priorizar?  
  **Bot:** Stat más importante: Speed suele ser el stat más importante, seguido de Stamina y Power. Stamina pesa más cuanto más larga es la carrera y Power ayuda a acelerar; Guts y Wit son secundarios, aunque Wit ayuda a activar habilidades. Ajusta según los objetivos de stats de tu uma.  
  `intención=stats_funcion · confianza=0.69 · origen=clasificador · esperado=stats_funcion`
- ✅ **Usuario:** cual es la mas importante  
  **Bot:** Stat más importante: Speed suele ser el stat más importante, seguido de Stamina y Power. Stamina pesa más cuanto más larga es la carrera y Power ayuda a acelerar; Guts y Wit son secundarios, aunque Wit ayuda a activar habilidades. Ajusta según los objetivos de stats de tu uma.  
  `intención=stats_funcion · confianza=0.44 · origen=clasificador · esperado=stats_funcion`

**Conversación 10**

- ✅ **Usuario:** donde consigo mas tickets??  
  **Bot:** Boletos (tickets): Los boletos (tickets) sirven para hacer tiradas sin gastar carats; hay de personajes y de cartas, y los de selección te dejan elegir (por ejemplo, el boleto de uma 3★ que dan al terminar el tutorial). Se consiguen en misiones, eventos, campañas de inicio de sesión y canjeando herraduras en la tienda.  
  `intención=monedas_gacha · confianza=0.22 · origen=clasificador+entidades · esperado=monedas_gacha`
- ✅ **Usuario:** para que sirven los tickets  
  **Bot:** Boletos (tickets): Los boletos (tickets) sirven para hacer tiradas sin gastar carats; hay de personajes y de cartas, y los de selección te dejan elegir (por ejemplo, el boleto de uma 3★ que dan al terminar el tutorial). Se consiguen en misiones, eventos, campañas de inicio de sesión y canjeando herraduras en la tienda.  
  `intención=monedas_gacha · confianza=0.33 · origen=contexto · esperado=monedas_gacha`

**Conversación 11**

- ✅ **Usuario:** cuales son las mejores uma en tierra  
  **Bot:** Si buscas tierra (dirt), te recomiendo: Haru Urara (tierra A) y Smart Falcon (tierra A).  
  `intención=uma_recomendada · confianza=0.80 · origen=clasificador · esperado=uma_recomendada`
- ✅ **Usuario:** las mejores para front  
  **Bot:** Para Escapista (front runner), las mejores opciones de mi base son: Sakura Bakushin O (Escapista A), Kitasan Black (Escapista A), Silence Suzuka (Escapista A), Smart Falcon (Escapista A) y Daiwa Scarlet (Escapista A).  
  `intención=uma_recomendada · confianza=0.93 · origen=contexto · esperado=uma_recomendada`

**Caso 12**

- ✅ **Usuario:** como va eso del aoharu  
  **Bot:** Sobre Unity Cup: Segundo escenario (Aoharu Hai en Japón): entrenas a tu uma junto con un equipo que compite contra otros equipos cada seis meses, hasta la final contra Team Zenith.  
  `intención=info_escenario · confianza=0.75 · origen=clasificador · esperado=info_escenario`

**Conversación 13**

- ✅ **Usuario:** hola buenas  
  **Bot:** ¡Hola, entrenador! Soy un asistente de Umamusume: Pretty Derby (escenarios URA Finale y Unity Cup). ¿Qué quieres saber?  
  `intención=saludo · confianza=1.00 · origen=clasificador · esperado=saludo`
- ✅ **Usuario:** si  
  **Bot:** Va, ¿sobre qué tema?  
  `intención=_oferta · confianza=- · origen=aclaracion · esperado=_oferta`
- ✅ **Usuario:** que es el ura finale  
  **Bot:** Sobre URA Finale: Primer escenario del modo carrera: tres años de entrenamiento (Junior, Classic y Senior) con carreras objetivo y, al final, las Finales URA (eliminatoria, semifinal y final).  
  `intención=info_escenario · confianza=0.94 · origen=clasificador · esperado=info_escenario`

**Conversación 14**

- ✅ **Usuario:** asdf qwer  
  **Bot:** No encontré una respuesta clara. ¿Podrías reformular tu pregunta sobre Umamusume?  
  `intención=_desconocido · confianza=0.23 · origen=clasificador · esperado=_desconocido`
- ✅ **Usuario:** claro  
  **Bot:** Adelante, pregúntame lo que quieras de Umamusume.  
  `intención=_oferta · confianza=- · origen=aclaracion · esperado=_oferta`

**Conversación 15**

- ✅ **Usuario:** zxcv bnm  
  **Bot:** Perdona, no logré identificar tu pregunta. Prueba con algo como "¿para qué sirve cada stat?".  
  `intención=_desconocido · confianza=0.06 · origen=clasificador · esperado=_desconocido`
- ✅ **Usuario:** no gracias  
  **Bot:** Está bien. ¿Hay otra cosa en la que te pueda ayudar?  
  `intención=_oferta · confianza=- · origen=aclaracion · esperado=_oferta`

**Conversación 16**

- ✅ **Usuario:** dame cartas para oguri  
  **Bot:** Mi recomendación para cualquiera de los dos escenarios: Nice Nature (Daring to Dream) [SSR Wit], Biko Pegasus (Double Carrot Punch!) [SSR Speed], Rice Shower (Happiness Just around the Bend) [SSR Power], Fuji Kiseki (Well, Look Who's Home) [SR Wit], Super Creek (Piece of Mind) [SSR Stamina] y Vodka (Wild Rider) [SSR Power]. (Filtré por: Oguri Cap (Mile y Media).) Por qué: Nice Nature (sube Wit, ideal para Cierre (late surger), eficiencia de entrenamiento 15%); Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Rice Shower (sube Power, encaja con Media, eficiencia de entrenamiento 15%); Fuji Kiseki (sube Wit, encaja con Mile, fácil de conseguir); Super Creek (sube Stamina, encaja con Media, eficiencia de entrenamiento 15%); Vodka (sube Power, encaja con Mile y Media, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.96 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** si soy nuevo  
  **Bot:** Si eres nuevo, arma tu mazo con cartas fáciles de conseguir (cualquiera de los dos escenarios): Narita Brian (Two Pieces) [SSR Speed], Daiwa Scarlet (Nothing Hard Work Can't Solve!) [SR Wit], Haru Urara (Urara's Day Off!) [SSR Guts], Fuji Kiseki (Well, Look Who's Home) [SR Wit], Riko Kashimoto (Tracen Academy) [R Pal] y Mayano Top Gun (Cute + Cute = ?) [SR Stamina]. (Filtré por: Oguri Cap (Mile y Media).) Por qué: Narita Brian (Speed, el stat más importante, encaja con Media, fácil de conseguir); Daiwa Scarlet (sube Wit, ideal para Líder (pace chaser), fácil de conseguir); Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Fuji Kiseki (sube Wit, encaja con Mile, fácil de conseguir); Riko Kashimoto (carta amiga (Pal) que ayuda con energía y eventos, fácil de conseguir); Mayano Top Gun (sube Stamina, encaja con Media, fácil de conseguir).  
  `intención=cartas_recomendadas · confianza=0.21 · origen=contexto · esperado=cartas_recomendadas`


## 12. Regresión: conversación del profesor, alguien que no conoce el juego (30/11/2026)

**Conversación 1**

- ✅ **Usuario:** De que va el juego  
  **Bot:** Resumen rápido: entrenas a una uma, la apoyas con cartas de soporte y herencias (las chispas de otras umas) y compites en carreras donde cuentan sus aptitudes de pista, distancia y estilo. Dime qué te interesa (personajes, cartas, stats…) y te lo explico con más detalle.  
  `intención=info_general_juego · confianza=1.00 · origen=clasificador · esperado=info_general_juego`
- ✅ **Usuario:** Que es una uma?  
  **Bot:** Qué es una uma: Una uma (de Umamusume, «chica caballo» en japonés) es una chica con orejas y cola de caballo que corre carreras; cada una lleva el nombre de un caballo de carreras real y su historia se inspira en la de ese caballo. En el juego las umas son los personajes que entrenas en el modo carrera, por ejemplo Special Week, Silence Suzuka u Oguri Cap; muchas también aparecen como cartas de soporte.  
  `intención=info_general_juego · confianza=0.83 · origen=contexto · esperado=info_general_juego`
- ✅ **Usuario:** Porque?  
  **Bot:** Claro, ampliando sobre qué es una uma: Relacionado con esto también puedo explicarte: modo carrera, carreras objetivo, fans, rango de la uma, cómo se juega y eventos.  
  `intención=pedir_mas_detalle · confianza=- · origen=contexto · esperado=pedir_mas_detalle`
- ✅ **Usuario:** Que es la relacion de peso y potencia }  
  **Bot:** Peso (metabolismo lento): El peso no es un stat del juego: solo aparece como la condición negativa Metabolismo lento (Slow Metabolism, sobrepeso), que impide que el entrenamiento suba la Speed. Se quita en la enfermería; mientras dura, la Speed sí puede subir por eventos o por herencia.  
  `intención=stats_funcion · confianza=0.36 · origen=clasificador · esperado=stats_funcion`
- ✅ **Usuario:** Como se juega?  
  **Bot:** Cómo se juega: 1) Elige una uma, 2) arma un mazo de 6 cartas de soporte (5 tuyas y 1 prestada), 3) elige 2 padres de herencia, 4) entrénala tres años cumpliendo sus carreras objetivo y 5) al final compra habilidades y queda como veterana. Las veteranas sirven como padres de nuevas umas y para los modos competitivos (Team Trials y Champions Meeting).  
  `intención=info_general_juego · confianza=0.98 · origen=clasificador · esperado=info_general_juego`

**Conversación 2**

- ✅ **Usuario:** asdf qwer  
  **Bot:** No estoy seguro de haber entendido. ¿Te refieres a personajes, stats, cartas, habilidades o escenarios?  
  `intención=_desconocido · confianza=0.23 · origen=clasificador · esperado=_desconocido`
- ✅ **Usuario:** ¿por qué?  
  **Bot:** Perdona, no supe responder lo anterior. ¿Me lo preguntas de otra forma? Por ejemplo: ¿para qué sirve cada stat?  
  `intención=_porque_sin_contexto · confianza=- · origen=contexto · esperado=_porque_sin_contexto`

**Caso 3**

- ✅ **Usuario:** que son las umas  
  **Bot:** Qué es una uma: Una uma (de Umamusume, «chica caballo» en japonés) es una chica con orejas y cola de caballo que corre carreras; cada una lleva el nombre de un caballo de carreras real y su historia se inspira en la de ese caballo. En el juego las umas son los personajes que entrenas en el modo carrera, por ejemplo Special Week, Silence Suzuka u Oguri Cap; muchas también aparecen como cartas de soporte.  
  `intención=info_general_juego · confianza=0.72 · origen=clasificador · esperado=info_general_juego`

**Caso 4**

- ✅ **Usuario:** explicame que son las uma musume  
  **Bot:** Qué es una uma: Una uma (de Umamusume, «chica caballo» en japonés) es una chica con orejas y cola de caballo que corre carreras; cada una lleva el nombre de un caballo de carreras real y su historia se inspira en la de ese caballo. En el juego las umas son los personajes que entrenas en el modo carrera, por ejemplo Special Week, Silence Suzuka u Oguri Cap; muchas también aparecen como cartas de soporte.  
  `intención=info_general_juego · confianza=0.99 · origen=clasificador · esperado=info_general_juego`


## 13. Regresión: cuarto chat, preguntas de jugador nuevo (01/12/2026)

**Conversación 1**

- ✅ **Usuario:** que son los escenarios  
  **Bot:** Un escenario es la versión del modo carrera que eliges al empezar: cambia los objetivos, las mecánicas extra y el tope de stats. Aquí cubro dos: URA Finale, el original, que termina con las Finales URA, y Unity Cup, en el que entrenas con un equipo que compite cada seis meses. Sirven para variar cómo entrenas: URA Finale es el más sencillo para aprender y Unity Cup agrega entrenamientos en equipo, Spirit Burst y carreras por equipos.  
  `intención=info_escenario · confianza=0.76 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** para que sirven  
  **Bot:** Un escenario es la versión del modo carrera que eliges al empezar: cambia los objetivos, las mecánicas extra y el tope de stats. Aquí cubro dos: URA Finale, el original, que termina con las Finales URA, y Unity Cup, en el que entrenas con un equipo que compite cada seis meses. Sirven para variar cómo entrenas: URA Finale es el más sencillo para aprender y Unity Cup agrega entrenamientos en equipo, Spirit Burst y carreras por equipos.  
  `intención=info_escenario · confianza=- · origen=contexto · esperado=info_escenario`

**Conversación 2**

- ✅ **Usuario:** armame un mazo  
  **Bot:** Cartas recomendadas para cualquiera de los dos escenarios: Fine Motion (Wave of Gratitude) [SSR Wit], Kitasan Black (Fire at My Heels) [SSR Speed], Nice Nature (Daring to Dream) [SSR Wit], Haru Urara (Urara's Day Off!) [SSR Guts], Biko Pegasus (Double Carrot Punch!) [SSR Speed] y Super Creek (Piece of Mind) [SSR Stamina]. Si no tienes SSR, algunas SR también funcionan. Por qué: Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Kitasan Black (Speed, el stat más importante, eficiencia de entrenamiento 15%); Nice Nature (sube Wit, eficiencia de entrenamiento 15%); Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Biko Pegasus (sube Speed, eficiencia de entrenamiento 20%); Super Creek (sube Stamina, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.99 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** porque estas cartas?  
  **Bot:** Las elegí así: Fine Motion (sube Wit, eficiencia de entrenamiento 15%); Kitasan Black (Speed, el stat más importante, eficiencia de entrenamiento 15%); Nice Nature (sube Wit, eficiencia de entrenamiento 15%); Haru Urara (sube Guts, fácil de conseguir, eficiencia de entrenamiento 15%); Biko Pegasus (sube Speed, eficiencia de entrenamiento 20%); Super Creek (sube Stamina, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=- · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** armame un mazo para oguri cap  
  **Bot:** Mi recomendación para cualquiera de los dos escenarios: Nice Nature (Daring to Dream) [SSR Wit], Biko Pegasus (Double Carrot Punch!) [SSR Speed], Rice Shower (Happiness Just around the Bend) [SSR Power], Fuji Kiseki (Well, Look Who's Home) [SR Wit], Super Creek (Piece of Mind) [SSR Stamina] y Vodka (Wild Rider) [SSR Power]. (Filtré por: Oguri Cap (Mile y Media).) Por qué: Nice Nature (sube Wit, ideal para Cierre (late surger), eficiencia de entrenamiento 15%); Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Rice Shower (sube Power, encaja con Media, eficiencia de entrenamiento 15%); Fuji Kiseki (sube Wit, encaja con Mile, fácil de conseguir); Super Creek (sube Stamina, encaja con Media, eficiencia de entrenamiento 15%); Vodka (sube Power, encaja con Mile y Media, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=1.00 · origen=clasificador · esperado=cartas_recomendadas`
- ✅ **Usuario:** si solo lo quisiera para ura final?  
  **Bot:** Mi recomendación para URA Finale: Nice Nature (Daring to Dream) [SSR Wit], Biko Pegasus (Double Carrot Punch!) [SSR Speed], Super Creek (Piece of Mind) [SSR Stamina], Fuji Kiseki (Well, Look Who's Home) [SR Wit], Rice Shower (Happiness Just around the Bend) [SSR Power] y Vodka (Wild Rider) [SSR Power]. (Filtré por: Oguri Cap (Mile y Media).) Por qué: Nice Nature (sube Wit, ideal para Cierre (late surger), eficiencia de entrenamiento 15%); Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Super Creek (sube Stamina, encaja con Media, eficiencia de entrenamiento 15%); Fuji Kiseki (sube Wit, encaja con Mile, fácil de conseguir); Rice Shower (sube Power, encaja con Media, eficiencia de entrenamiento 15%); Vodka (sube Power, encaja con Mile y Media, eficiencia de entrenamiento 10%).  
  `intención=cartas_recomendadas · confianza=0.59 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** y si ahora quisiera que fuese para maruzensky?  
  **Bot:** Para URA Finale, estas cartas están bien valoradas en mi base de datos: Ines Fujin (Watch My Star Fly!) [SSR Guts], Seiun Sky (Foolproof Plan) [SSR Stamina], Biko Pegasus (Double Carrot Punch!) [SSR Speed], Silence Suzuka (Beyond This Shining Moment) [SSR Speed], Vodka (Wild Rider) [SSR Power] y Fine Motion (Wave of Gratitude) [SSR Wit]. (Filtré por: Maruzensky (Mile).) Por qué: Ines Fujin (sube Guts, ideal para Escapista (front runner), eficiencia de entrenamiento 15%); Seiun Sky (sube Stamina, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Biko Pegasus (Speed, el stat más importante, encaja con Mile, eficiencia de entrenamiento 20%); Silence Suzuka (sube Speed, ideal para Escapista (front runner), eficiencia de entrenamiento 10%); Vodka (sube Power, encaja con Mile, eficiencia de entrenamiento 10%); Fine Motion (sube Wit, eficiencia de entrenamiento 15%).  
  `intención=cartas_recomendadas · confianza=0.48 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** que cartas me recomiendas para cambiar lass que no tengo?  
  **Bot:** Si te faltan cartas de ese mazo, estos cambios mantienen el tipo de cada una: Ines Fujin → Haru Urara (Urara's Day Off!); Seiun Sky → Mayano Top Gun (Cute + Cute = ?); Biko Pegasus → King Halo (First-Rate Plan); Silence Suzuka → Sweep Tosho (Lamplit Training of a Witch-to-Be); Vodka → Mihono Bourbon (Pal-Assisted Training); Fine Motion → Fuji Kiseki (Well, Look Who's Home).  
  `intención=cartas_recomendadas · confianza=1.00 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** si no tengo la carta de Biko Pegasus, por cual me recomiendas cambiarla?  
  **Bot:** Alternativas a Biko Pegasus del mismo tipo (Speed) y más fáciles de conseguir: King Halo (First-Rate Plan) [SR] y Sweep Tosho (Lamplit Training of a Witch-to-Be) [SR].  
  `intención=cartas_recomendadas · confianza=0.75 · origen=contexto · esperado=cartas_recomendadas`
- ✅ **Usuario:** y si no la tengo?  
  **Bot:** Alternativas a Biko Pegasus del mismo tipo (Speed) y más fáciles de conseguir: King Halo (First-Rate Plan) [SR] y Sweep Tosho (Lamplit Training of a Witch-to-Be) [SR].  
  `intención=cartas_recomendadas · confianza=0.41 · origen=contexto · esperado=cartas_recomendadas`

**Conversación 3**

- ✅ **Usuario:** como se juega la unity cup?  
  **Bot:** Te explico Unity Cup. cómo se juega Unity Cup: Entrenas tres años como siempre, pero con un equipo: al entrenar con miembros marcados con llama blanca haces entrenamientos Unity que llenan su barra de espíritu y provocan Spirit Burst. Cada seis meses (fin de junio y fin de diciembre) hay carreras por equipos: 5 carreras (Sprint, Mile, Media, Larga y Tierra) con hasta 3 umas cada una. Al final del año Senior te enfrentas a Team Zenith. Ganar las carreras por equipos sube el rango del equipo y da stats y puntos de habilidad a tu uma.  
  `intención=info_escenario · confianza=0.80 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** como jugar el escenario de unity cup  
  **Bot:** Sobre Unity Cup: cómo se juega Unity Cup: Entrenas tres años como siempre, pero con un equipo: al entrenar con miembros marcados con llama blanca haces entrenamientos Unity que llenan su barra de espíritu y provocan Spirit Burst. Cada seis meses (fin de junio y fin de diciembre) hay carreras por equipos: 5 carreras (Sprint, Mile, Media, Larga y Tierra) con hasta 3 umas cada una. Al final del año Senior te enfrentas a Team Zenith. Ganar las carreras por equipos sube el rango del equipo y da stats y puntos de habilidad a tu uma.  
  `intención=info_escenario · confianza=0.69 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** quien es riko kashimoto?  
  **Bot:** Riko Kashimoto: Ejecutiva de la URA que se vuelve directora interina de Tracen cuando la directora Akikawa sale de viaje; es estricta, cambia las reglas de la academia y apuesta a que su equipo, Team Zenith, vencerá al mejor equipo de la academia en la Unity Cup. Entrena a Team Zenith (Bitter Glasse y Little Cocon). También tiene cartas de soporte tipo Pal: la SSR Planned Perfection, útil en Unity Cup para manejar la energía, y una R.  
  `intención=info_escenario · confianza=1.00 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** que hace riko en unity cup?  
  **Bot:** Sobre Unity Cup: Riko Kashimoto: Ejecutiva de la URA que se vuelve directora interina de Tracen cuando la directora Akikawa sale de viaje; es estricta, cambia las reglas de la academia y apuesta a que su equipo, Team Zenith, vencerá al mejor equipo de la academia en la Unity Cup. Entrena a Team Zenith (Bitter Glasse y Little Cocon). También tiene cartas de soporte tipo Pal: la SSR Planned Perfection, útil en Unity Cup para manejar la energía, y una R.  
  `intención=info_escenario · confianza=0.23 · origen=clasificador+entidades · esperado=info_escenario`
- ✅ **Usuario:** que son los enfrentamientos de la unity cup?  
  **Bot:** Sobre Unity Cup: carreras de equipo: Cada seis meses tu equipo compite contra otro en 5 carreras: Sprint, Mile, Media, Larga y Tierra, con hasta 3 umas por carrera. Ganas el enfrentamiento si ganas al menos 3 de las 5 carreras; hay 4 rondas (fin de Junior, mitad y fin de Classic, mitad de Senior) y la final contra Team Zenith. Al terminar cada ronda tu uma gana stats y puntos de habilidad según el resultado, y sube el rango del equipo.  
  `intención=info_escenario · confianza=0.96 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** que es el team zenith?  
  **Bot:** Te explico Unity Cup. Team Zenith: Equipo rival de la final de Unity Cup (fin del año Senior), entrenado por Riko Kashimoto; sus corredoras más fuertes son Bitter Glasse y Little Cocon. En la cuarta ronda puede aparecer un equipo élite opcional si tu equipo tiene rango A o más y al menos un Extreme Spirit Burst.  
  `intención=info_escenario · confianza=0.75 · origen=clasificador · esperado=info_escenario`
- ✅ **Usuario:** que es el espiritu?  
  **Bot:** Te explico Unity Cup. Spirit Burst: Cuando la barra de espíritu de un miembro está llena, el siguiente entrenamiento Unity con él provoca un Spirit Burst. Da muchas stats al miembro, stats moderadas a tu uma y una pista (hint) de habilidad; en Wit además recupera energía.  
  `intención=info_escenario · confianza=0.96 · origen=clasificador · esperado=info_escenario`

**Conversación 4**

- ✅ **Usuario:** que son las team trials?  
  **Bot:** Team Trials: Modo PvP en el que tu equipo de veteranas compite contra equipos de otros jugadores de rango parecido; un equipo completo tiene 15 umas repartidas en Sprint, Mile, Media, Larga y Tierra. Te ubican en una clase según tus puntos y recibes recompensas por clase; las primeras clases usan menos veteranas (1 en clase 1, 2 en clase 2 y 3 desde la clase 3).  
  `intención=modos_juego · confianza=1.00 · origen=clasificador · esperado=modos_juego`
- ✅ **Usuario:** para que me sirve?  
  **Bot:** Recompensas de Team Trials: Team Trials sirve sobre todo para conseguir Friend Points (por las recompensas de clase: cuanto más alta la clase, más dan), además de carats y Support Points; al ganar carreras a veces sueltas premios extra como Support Points, Friend Points, despertadores o carats. Los Friend Points se cambian en la tienda (por ejemplo por piezas de estrella) y también dan más espacios de seguidos para pedir cartas y legados prestados.  
  `intención=modos_juego · confianza=- · origen=contexto · esperado=modos_juego`

**Conversación 5**

- ✅ **Usuario:** que son las chispas  
  **Bot:** Estrellas de herencia: Al empezar una carrera eliges dos umas veteranas como padres (el legado); cada una te transmite estrellas de herencia, que en el juego también se llaman chispas o sparks: azules (stats), rosas (aptitudes), verdes (habilidad única) y blancas (habilidades y carreras). Sirven para que tu nueva uma sea más fuerte: las estrellas se aplican al inicio y en las herencias de abril de los años Classic y Senior, y cada una tiene un nivel de 1★ a 3★.  
  `intención=herencias · confianza=0.99 · origen=clasificador · esperado=herencias`
- ✅ **Usuario:** que son las sparks?  
  **Bot:** Estrellas de herencia: Al empezar una carrera eliges dos umas veteranas como padres (el legado); cada una te transmite estrellas de herencia, que en el juego también se llaman chispas o sparks: azules (stats), rosas (aptitudes), verdes (habilidad única) y blancas (habilidades y carreras). Sirven para que tu nueva uma sea más fuerte: las estrellas se aplican al inicio y en las herencias de abril de los años Classic y Senior, y cada una tiene un nivel de 1★ a 3★.  
  `intención=herencias · confianza=0.95 · origen=contexto · esperado=herencias`
- ✅ **Usuario:** que es un legado  
  **Bot:** Estrellas de herencia: Al empezar una carrera eliges dos umas veteranas como padres (el legado); cada una te transmite estrellas de herencia, que en el juego también se llaman chispas o sparks: azules (stats), rosas (aptitudes), verdes (habilidad única) y blancas (habilidades y carreras). Sirven para que tu nueva uma sea más fuerte: las estrellas se aplican al inicio y en las herencias de abril de los años Classic y Senior, y cada una tiene un nivel de 1★ a 3★.  
  `intención=herencias · confianza=0.97 · origen=contexto · esperado=herencias`
- ✅ **Usuario:** cuantas sparks debo tener?  
  **Bot:** Nivel de las estrellas (★): Cada estrella de herencia tiene un nivel de 1★ a 3★; más nivel da más stats o más probabilidad de mejorar la aptitud. Una estrella azul da +5, +12 o +21 al stat según su nivel. Lo recomendado es buscar estrellas azules de 3★ en Speed o Stamina; la meta habitual es una uma de 9★: un padre con estrella azul de 3★ cuyos dos padres también la tienen de 3★.  
  `intención=herencias · confianza=0.83 · origen=clasificador · esperado=herencias`

**Conversación 6**

- ✅ **Usuario:** que es el campamento dde vereano?  
  **Bot:** Campamento de verano: En los dos escenarios (URA Finale y Unity Cup), julio y agosto de los años Classic y Senior: todas las instalaciones de entrenamiento suben a nivel 5. Llega con energía y ánimo altos para aprovecharlo; en esos turnos no hay recreación normal.  
  `intención=entrenamiento_basico · confianza=0.12 · origen=clasificador+entidades · esperado=entrenamiento_basico`
- ✅ **Usuario:** y en unity cup?  
  **Bot:** En Unity Cup funciona igual que en el otro escenario. Campamento de verano: En los dos escenarios (URA Finale y Unity Cup), julio y agosto de los años Classic y Senior: todas las instalaciones de entrenamiento suben a nivel 5. Llega con energía y ánimo altos para aprovecharlo; en esos turnos no hay recreación normal.  
  `intención=info_escenario · confianza=0.83 · origen=contexto · esperado=info_escenario`

**Caso 7**

- ✅ **Usuario:** que es el campamento de verano en unity cup?  
  **Bot:** En Unity Cup funciona igual que en el otro escenario. Campamento de verano: En los dos escenarios (URA Finale y Unity Cup), julio y agosto de los años Classic y Senior: todas las instalaciones de entrenamiento suben a nivel 5. Llega con energía y ánimo altos para aprovecharlo; en esos turnos no hay recreación normal.  
  `intención=info_escenario · confianza=0.98 · origen=clasificador · esperado=entrenamiento_basico/info_escenario`

**Caso 8**

- ✅ **Usuario:** cual es el nivel maximo de la habilidad del personaje?  
  **Bot:** Habilidad única: La habilidad única de cada uma pasa a su versión completa a 3★ y sube un nivel por cada estrella más; en el modo carrera también sube al llegar a ciertos números de fans. Con 5★ y los fans necesarios puede llegar a nivel 6; una habilidad única heredada de un padre no sube de nivel.  
  `intención=subir_nivel · confianza=0.92 · origen=clasificador · esperado=subir_nivel`

**Caso 9**

- ✅ **Usuario:** que son las condiciones positivas?  
  **Bot:** Condiciones positivas: Estados buenos (en naranja) que ayudan a entrenar: Charming sube el vínculo con las cartas (+2), Fast Learner baja 10% el costo de las habilidades, Practice Perfect ○ baja 2% la probabilidad de fallo y Hot Topic da más vínculo con la directora Akikawa y la reportera Otonashi. Salen en eventos de la uma y de las cartas (por ejemplo, las SSR de Kitasan Black y Fine Motion dan Practice Perfect); normalmente no se pierden, salvo Practice Perfect, que se quita si te cae Practice Poor.  
  `intención=entrenamiento_basico · confianza=0.83 · origen=clasificador · esperado=entrenamiento_basico`

**Conversación 10**

- ✅ **Usuario:** hablame de maruzensky  
  **Bot:** Maruzensky es una uma veloz y carismática que habla con expresiones antiguas y adora los autos deportivos. Su caballo real se retiró invicto. En carrera rinde mejor en pasto (turf), Mile y estilo Escapista (front runner). Crecimiento: Speed +10%, Wit +20%. Metas de stats: Speed 1500, Stamina 700, Power 1200, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** que carreras me recomiendas correr antes del primer año?  
  **Bot:** Estas son las G1 del año Junior para Maruzensky (aptitud A en Mile): Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.96 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** y para el segundo?  
  **Bot:** Calendario de G1 del año Classic para Maruzensky (aptitud A en Mile): Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m) y Mile Championship (noviembre, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.28 · origen=contexto · esperado=planificar_carreras`
- ✅ **Usuario:** que carreras me recomiendas correr por año para marusensky?  
  **Bot:** Supongo que hablas de Maruzensky. Estas son las G1 por año para Maruzensky (aptitud A en Mile): Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m); Classic: Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m) y Mile Championship (noviembre, 1600 m); Senior: Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m) y Victoria Mile (mayo, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.97 · origen=clasificador · esperado=planificar_carreras`
- ✅ **Usuario:** que carreras me recomiendas correr?  
  **Bot:** Carreras G1 por año para Maruzensky (aptitud A en Mile): Junior: Asahi Hai Futurity Stakes (diciembre, 1600 m) y Hanshin Juvenile Fillies (diciembre, 1600 m); Classic: Oka Sho (abril, 1600 m), NHK Mile Cup (mayo, 1600 m), Yasuda Kinen (junio, 1600 m) y Mile Championship (noviembre, 1600 m); Senior: Yasuda Kinen (junio, 1600 m), Mile Championship (noviembre, 1600 m) y Victoria Mile (mayo, 1600 m). Recuerda no correr más de 2 carreras seguidas.  
  `intención=planificar_carreras · confianza=0.95 · origen=clasificador · esperado=planificar_carreras`

**Caso 11**

- ✅ **Usuario:** la carta Maruzensky (Sentimental Flare ♪) que hace?  
  **Bot:** Esa carta no está en mi base. De hecho, aún no tengo ninguna carta de Maruzensky.  
  `intención=info_carta · confianza=0.98 · origen=clasificador · esperado=info_carta/info_personaje`

**Conversación 12**

- ✅ **Usuario:** hablame de maruzensky  
  **Bot:** Maruzensky es una uma veloz y carismática que habla con expresiones antiguas y adora los autos deportivos. Su caballo real se retiró invicto. Aptitudes A: pista pasto (turf), distancia Mile, estilo Escapista (front runner). Crece en Speed +10%, Wit +20%. Para sus objetivos necesitas Speed 1500, Stamina 700, Power 1200, Guts 500 y Wit 1000.  
  `intención=info_personaje · confianza=0.99 · origen=clasificador · esperado=info_personaje`
- ✅ **Usuario:** hablame de sweep tosho  
  **Bot:** Sweep Tosho (Lamplit Training of a Witch-to-Be) (SR, tipo Speed) sirve para ambos escenarios. Con MLB (nivel 45): amistad 30%, eficiencia de entrenamiento 10%, prioridad de especialidad 50, bono de carrera 5%, amistad inicial 25 y bono de stat +1 Speed. Supera a muchas SSR en 0LB/1LB.  
  `intención=info_carta · confianza=0.99 · origen=clasificador · esperado=info_carta`

**Conversación 13**

- ✅ **Usuario:** me puedes ayudar?  
  **Bot:** ¡Buenas! Pregúntame sobre Umamusume: Pretty Derby y te oriento.  
  `intención=saludo · confianza=0.60 · origen=clasificador · esperado=saludo`
- ✅ **Usuario:** si  
  **Bot:** ¡Claro! ¿Qué quieres saber?  
  `intención=_oferta · confianza=- · origen=aclaracion · esperado=_oferta`
- ✅ **Usuario:** dime ejemplos  
  **Bot:** Algunas ideas: ¿para qué sirve cada stat?, ¿qué escenario me conviene?, ¿cómo funciona Unity Cup?, ¿qué cartas son fáciles de conseguir? o ¿qué carreras corro con Tokai Teio cada año?  
  `intención=_ejemplos · confianza=- · origen=aclaracion · esperado=_ejemplos`
