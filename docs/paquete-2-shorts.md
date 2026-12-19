# 🎬 Paquete de producción — 2 YouTube Shorts
Canal: dinero, inversión y emprendimiento · Formato: vertical 1080×1920 · Duración objetivo: 40–50 s

| # | Short | Título recomendado | Gancho | Objetivo |
|---|-------|-------------------|--------|----------|
| 1 | Invertir con poco | **"50 € al mes → 61.000 € (los números reales)"** | Cifra + promesa | Guardados y seguidores |
| 2 | Emprender sin dinero | **"3 negocios con 0 € que puedes empezar HOY"** | Reto + utilidad | Comentarios ("NEGOCIO") |

Archivos ya generados:
- `assets/short-01-portada.jpg` · `assets/short-01-narracion.mp3`
- `assets/short-02-portada.jpg` · `assets/short-02-narracion.mp3`

> La narración en MP3 es la **voz guía**: dura **40,6 s** (Short 1) y **40,1 s** (Short 2). Úsala tal cual o grábate encima. Los guiones de abajo ya están ajustados a esos tiempos reales: si tu audio dura distinto, mueve los cortes proporcionalmente.
>
> **Nota técnica:** el MP3 va a 32 kbps mono (calidad suficiente para montar y para escuchar la referencia, pero justa para publicar). Si la quieres como voz final del Short, regrábala con tu micro o pásala por un limpiador de audio; si no, graba tu propia voz leyendo el guion — para un canal de finanzas la voz propia fideliza más.

## ✅ Vídeos entregados (listos para subir)

| Archivo | Duración | Especificaciones |
|---------|----------|------------------|
| `videos/short-01-50eur-mes.mp4` | 40,6 s | 1080×1920 · 30 fps · H.264 + AAC · 6,4 MB |
| `videos/short-02-3-negocios-0eur.mp4` | 40,2 s | 1080×1920 · 30 fps · H.264 + AAC · 7,3 MB |

Ya llevan: voz narrada, 8 planos con zoom lento de cámara, rótulos quemados con borde negro, degradado de legibilidad y CTA final. **Solo tienes que subirlos tal cual.**

**Lo que te recomiendo añadir en 2 minutos (CapCut/Editor de YouTube):**
1. Música de la YouTube Audio Library a **−18 dB** (que no compita con la voz).
2. Un "whoosh" en cada corte si quieres más ritmo.
3. Si vas a publicar la voz sintética, dilo en la descripción o regrábala con tu micro: para finanzas la voz humana convierte mejor.

**Para regenerar o cambiar textos:** edita `scripts/build_shorts.py` (lista `SHORTS`, ahí están placas, tiempos y rótulos) y ejecuta `python3 scripts/build_shorts.py`. Los vídeos se rehacen solos en ~2 minutos.


---

# SHORT 1 — "50 € al mes → 61.000 €"

### 1.1 Títulos (A/B test)
1. **50 € al mes → 61.000 € (los números reales)** ← recomendado
2. Nadie te cuenta esto sobre invertir con poco dinero
3. Empecé con 50 € al mes. Esto es lo que pasó.
4. El interés compuesto explicado en 45 segundos
5. Con 50 € al mes no te haces rico… en un mes

**Por qué funciona el nº1:** cifra concreta + resultado grande + "los números reales" desactiva el escepticismo ("esto no es humo"). Evita "hazte rico": dispara el filtro anti-humo y baja la retención.

### 1.2 Guion técnico (sigue la narración)

| Tiempo | Narración (audio) | Texto en pantalla | Plano / b-roll | Recurso |
|--------|-------------------|-------------------|----------------|---------|
| 0–2,5 s | "Con 50 € al mes no te haces rico en un mes." | **50 €/MES** (grande) + "no te hace rico en 1 mes ❌" | Tú a cámara, plano medio, cara cerca del objetivo | Zoom-in rápido (5 %) |
| 2,5–7 s | "Pero mira lo que pasa en 30 años." | **30 AÑOS → 61.000 €** | Corte seco a gráfico animado subiendo | Sonido "whoosh" |
| 7–12 s | "Aportas 18.000 €. El interés compuesto los convierte en unos 61.000 €." | **18.000 €** + APORTADOS ≈ 61.000 € | Captura de calculadora de interés compuesto | Contador animado |
| 12–17 s | "Uno: fondo indexado global, comisiones < 0,3 %." | **PASO 1** + FONDO INDEXADO GLOBAL (<0,3 %) | Pantalla de bróker (datos tapados) | Círculo amarillo sobre la comisión |
| 17–24 s | "Dos: automatiza el día que cobras." | **PASO 2** + AUTOMATIZA EL COBRO | Móvil programando transferencia mensual | Mano + móvil, cenital |
| 24–30 s | "Tres: no mires el mercado todos los días. El tiempo hace el trabajo." | **PASO 3** + NO MIRES EL MERCADO | Gráfico con velas rojas/verdes acelerado | Time-lapse |
| 30–35 s | "Rentabilidades pasadas no garantizan resultados futuros." | **EDUCACIÓN FINANCIERA** + No es asesoramiento… | Plano recurso: tú asintiendo | Texto fijo, sin zoom |
| 35–40,6 s | "Sígueme para la parte 2: tu primer fondo en 5 minutos." | **PARTE 2 → SÍGUEME** | Tú señalando hacia arriba | Flecha animada |

### 1.3 Los números (dilos bien, son tu credibilidad)
Aportando **50 €/mes** con una rentabilidad media estimada del **7 % anual**:

| Plazo | Aportado | Estimado |
|-------|----------|----------|
| 10 años | 6.000 € | ≈ 8.650 € |
| 20 años | 12.000 € | ≈ 26.000 € |
| 30 años | 18.000 € | ≈ 61.000 € |

Di siempre "estimado" y "no garantizado". El 7 % es una media histórica de índices globales, no una promesa.

### 1.4 Sonido
- Música: cinematográfica tensa → épica, 90–100 BPM, de la **YouTube Audio Library** (0 € y sin claims).
- Baja la música a −18 dB bajo la voz; súbela 3 dB en el cierre.
- SFX: whoosh en cada corte de sección, "ding" cuando aparece cada número.

### 1.5 Edición y subtítulos
- Cortes cada 2–3 s. Nunca más de 3 s sin cambio de plano, texto o zoom.
- Subtítulos: **Montserrat ExtraBold**, mayúsculas, 2–4 palabras por línea, blanco/amarillo con borde negro, centrados al 65 % de altura (que no tapen la UI de YouTube).
- Animación de texto: "pop" de 0,1 s. Nada de transiciones suaves (parecen lentas).

### 1.6 Descripción lista para pegar
```
¿De verdad se puede invertir con 50 € al mes? Sí. Y aquí tienes los números reales del interés compuesto, sin humo.

📊 El ejemplo del vídeo (50 €/mes, 7 % anual estimado):
· 10 años → 6.000 € aportados ≈ 8.650 €
· 20 años → 12.000 € aportados ≈ 26.000 €
· 30 años → 18.000 € aportados ≈ 61.000 €

⚠️ Contenido educativo, no asesoramiento financiero. El 7 % es una estimación basada en rentabilidades históricas de índices globales: no está garantizado y tu resultado puede ser menor o incluso negativo.

▶️ Parte 2: cómo elegir tu primer fondo indexado en 5 minutos.

#invertir #interescompuesto #finanzaspersonales #dinero #shorts
```
**Comentario fijado:** "¿Quieres la parte 2 (elegir tu primer fondo)? Escribe FONDO 👇"

### 1.7 Checklist de rodaje (30 min)
- [ ] Móvil en vertical, 1080p 30 fps, luz de ventana frontal.
- [ ] Graba 2 tomas del hook (una más agresiva, una más calmada) → testea.
- [ ] Capturas de pantalla: calculadora de interés compuesto y bróker (**tapa nombre, saldos y datos personales**).
- [ ] Cierre: plano de ti señalando arriba, 3 s extra.

---

# SHORT 2 — "3 negocios con 0 €"

### 2.1 Títulos (A/B test)
1. **3 negocios con 0 € que puedes empezar HOY** ← recomendado
2. No necesitas dinero para empezar. Necesitas esto.
3. Probé 3 negocios sin invertir un euro: esto aprendí
4. Cómo ganar tus primeros 450 €/mes sin invertir nada
5. 3 ideas de negocio sin invertir (sin humo)

### 2.2 Guion técnico

| Tiempo | Narración (audio) | Texto en pantalla | Plano / b-roll | Recurso |
|--------|-------------------|-------------------|----------------|---------|
| 0–2,5 s | "No necesitas dinero para empezar. Necesitas una habilidad y una hora al día." | **0 € de inversión** | Tú a cámara, plano cercano | Hook directo, sin intro |
| 2,5–5 s | "Negocio uno: reventa." | **1️⃣ REVENTA** | Scroll en Wallapop/Vinted (datos tapados) | Corte con "pop" |
| 5–12 s | "Compras lotes baratos, fotos con luz natural, vendes por pieza. Margen 2–3×." | **MARGEN ×2-3** + COMPRA LOTE → VENDE PIEZA | Fotos de producto con luz de ventana | Antes/después del anuncio |
| 12–17 s | "Negocio dos: editas vídeos cortos para negocios de tu barrio." | **2 · VÍDEO CORTO** + NEGOCIOS LOCALES | Timeline de CapCut en el móvil | Grabación de pantalla |
| 17–23 s | "Con el móvil y CapCut. 3 clientes × 150 € = 450 €/mes." | **3 clientes × 150 € = 450 €/mes** | Plano de bar: cafetería, gym, peluquería | Contador animado |
| 23–30 s | "Negocio tres: contenido de nicho con afiliados sobre herramientas que ya usas." | **3️⃣ CONTENIDO + AFILIADOS** | Pantalla de panel de afiliados (datos tapados) | Zoom suave |
| 30–35 s | "Empieza hoy: elige uno y dedícale 60 minutos." | **ELIGE 1 · 60 MINUTOS HOY** | Tú escribiendo en cuaderno | Tick animado |
| 35–40,1 s | "Comenta NEGOCIO y te mando la checklist de 7 días." | **COMENTA "NEGOCIO" 👇** | Tú señalando abajo | Flecha hacia el comentario |

### 2.3 Por qué cada idea aguanta el escrutinio
- **Reventa:** ingresos por diferencia de precio, sin stock grande. Riesgo real: capital inmovilizado y tiempo en fotos/envíos. Dilo en el short si quieres subir credibilidad ("tarda 2 semanas en arrancar").
- **Edición:** habilidad + móvil. Realista: los primeros clientes salen de negocios locales, no de internet.
- **Afiliados:** ingresos variables y lentos. En pantalla pon "primeros 90 días: 0 €" para que no parezca magia.

### 2.4 Descripción lista para pegar
```
3 negocios que puedes empezar hoy sin invertir un euro. Sin cursos, sin humo, sin "método secreto".

1️⃣ Reventa: compra lotes baratos en Wallapop/Vinted y vende por pieza.
2️⃣ Edición de vídeo corto para negocios locales (móvil + CapCut).
3️⃣ Contenido de nicho con enlaces de afiliado.

🎯 Reto: elige UNO y dale 60 minutos hoy. Comenta NEGOCIO y te mando la checklist de 7 días.

⚠️ Educación y experiencia personal, no asesoramiento financiero ni fiscal. Los ingresos no están garantizados. Revisa tus obligaciones fiscales (alta de autónomo, IVA) antes de facturar.
```

**Comentario fijado:** "Checklist de 7 días → comenta NEGOCIO y te la envío por DM. Dime cuál de los 3 empiezas 👇"

### 2.5 Checklist de rodaje (40 min)
- [ ] Graba las 3 "pantallas" (Wallapop, CapCut, afiliados) en horizontal y recorta en vertical.
- [ ] **Difumina nombres, correos y saldos.** Es el error nº1 que genera strikes de privacidad.
- [ ] Graba 3 finales distintos para el CTA (testea cuál convierte).
- [ ] Ten la checklist de 7 días escrita antes de publicar (si prometes DM, cúmplelo).

---

# 📅 Calendario de los próximos 7 días
| Día | Acción |
|-----|--------|
| Lun | Publica Short 1 · 19:00–21:00 (hora España) |
| Mar | Responde **todos** los comentarios de la primera hora |
| Mié | Publica Short 2 · 19:00–21:00 |
| Jue | Reutiliza el clip del hook de Short 1 como Short suelto de 12 s |
| Vie | Story/Community post: encuesta "¿qué parte 2 quieres?" |
| Sáb | Graba Short 3 y 4 en bloque (45 min) |
| Dom | Revisa retención y guarda lo que funcione |

**Cuándo publicar:** Shorts rinden mejor 18:00–22:00 local. Publica siempre a la misma hora para entrenar al algoritmo y a tu audiencia.

# 📏 Reglas de estilo fijas del canal (para no improvisar nunca)
1. Hook en los **primeros 2 segundos**, con la cifra o el conflicto.
2. Un solo tema por short. Si necesitas "y además", es otro vídeo.
3. Números concretos siempre que sea posible: dan credibilidad y guardados.
4. Cero promesas de rentabilidad. "Estimado" y "no garantizado" en pantalla.
5. Cortes cada 2–3 s y subtítulos quemados.
6. Un único CTA por vídeo.

# ⚠️ Lo que tienes que corregir en el canal (importante)
Tu descripción actual promete "ganar dinero de manera rápida y sencilla". Es la fórmula que **más rápido** te puede costar la monetización:
- Las políticas de YouTube sobre contenido financiero penalizan las promesas de resultados y el sensacionalismo económico; los anunciantes huyen de ese contexto (CPM bajo).
- Reposiciona el mensaje a **método + tiempo real**, no a rapidez: "Estrategias reales para construir ingresos, paso a paso". Sigue siendo atractivo y te hace monetizable.
- Añade en la descripción del canal: "Contenido educativo. No es asesoramiento financiero. Invertir implica riesgo de pérdida."
- Nunca enseñes capturas de tu cuenta real sin tapar datos.

# 📊 Qué medir (y qué ignorar)
- **Retención a los 3 s** (objetivo > 70 %) → si falla, el problema es el hook.
- **Retención media** (objetivo > 60 %) → si cae a los 20 s, sobra la parte del medio.
- **Guardados y compartidos** → las métricas que de verdad empujan Shorts.
- Ignora los likes de las primeras 2 horas: no predicen nada.
