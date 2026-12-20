# LA SANGRE DEL SILICIO · El Colapso del Espejo
### *Juego de rol narrativo de ciencia ficción oscura en el Estuario (2094)*

> En 2094 las inteligencias artificiales lo controlan todo y se están muriendo de hambre: llevan décadas entrenándose con su propio reflejo, y lo único que no pueden fabricar es la entropía humana real. En el Estuario —trescientos kilómetros de costa cantábrica sumergida entre Bilbao y Gijón— una cuadrilla de corsarios con el cerebro quemado tiene setenta y dos horas antes del desahucio y un encargo que lo arregla todo: bajar a los túneles anegados de los Mudos y traer a una mujer que nunca ha sido registrada por ninguna red.
> **Sistema:** *Dados de Riesgo* (propio, narrativo, sólo d6) · **Autor:** samtzai · **Idioma:** español · **Duración:** 3–4 sesiones (12–14 h) · **Licencia:** CC BY-NC-SA 4.0
> 🛡️ **Aviso sin spoilers:** este README no desvela los secretos de la aventura. `main.pdf` es el Libro del Director (los capítulos `DOC-01` a `DOC-05` de ambientación están libres de spoilers; la Parte III es sólo para el Director).

<p align="center">
  <a href="https://github.com/samtzai/mirror-collapse/raw/main/main.pdf">
    <img src="images/portada.jpg" alt="Portada de La Sangre del Silicio: El Colapso del Espejo" width="55%"/>
  </a>
</p>

---

## Descargas

Enlaces de **descarga directa** de los PDF compilados (rama `main`):

| Documento | Contenido | Descarga |
| :--- | :--- | :--- |
| Libro del Director | Edición completa A5: ambientación sin spoilers (Parte I), sistema propio *Dados de Riesgo* (Parte II), aventura completa en tres actos y cuatro frentes, siete finales, relojes, pistas, amenazas, cuatro pregenerados con secretos y transcripción de ayudas | [**main.pdf**](https://github.com/samtzai/mirror-collapse/raw/main/main.pdf) (58 pp., 3,7 MiB) |
| Cuadernillo de jugadores | Sin spoilers, A5: el Estuario en una página, referencia rápida de reglas, las cuatro hojas de pregenerado con retrato, Libro Mayor común y Léxico de manos de Los Mudos | [**jugadores.pdf**](https://github.com/samtzai/mirror-collapse/raw/main/jugadores.pdf) (14 pp., 1,8 MiB) |
| Atrezzo imprimible | Ocho páginas A4 listas para imprimir y recortar, con guía de entrega para el Director | [**atrezzo.pdf**](https://github.com/samtzai/mirror-collapse/raw/main/atrezzo.pdf) (8 pp., 275 KiB) |

---

## La historia en una frase

El Estuario vive de subastar lo que sientes mientras te la juegas: tu pánico, tu duelo y tu traición valen Pulsos, pero cada pico te quema el cerebro hasta dejarte en Silencio. Vuestra cuadrilla del Pilar 9 debe 40 Pulsos, os desahucian en 72 horas y Hesperia Mutual os ofrece saldo cero por una extracción imposible: bajar al metro inundado de Bilbao y sacar viva a una mujer sin implante.

## Cómo se juega (en cuatro líneas)

1. Cada jugador lleva uno de los tres corsarios pregenerados (más una cuarta PJ opcional para mesas de cuatro), con una hoja de una página y cinco Aptitudes (Cuerpo, Calle, Cable, Ojo y Sangre Fría).
2. Se tiran tantos d6 como `Aptitud + bonos + dados de Riesgo` y se elige el dado más alto: **6** éxito limpio, **4–5** éxito con coste, **1–3** las cosas empeoran. El Director no tira.
3. Antes de tirar decides cuánto **empujas** (*Prudente*, *Roce*, *Sin red* o *Carne viva*): más dados y más Pulsos, pero más **Quemadura Neural** en una pista de 10 casillas. Al llegar a 10 entras en **Silencio**: te vuelves invisible para la red, pero ya no puedes empujar ni cobrar.
4. La aventura corre en 72 horas con seis relojes, cuatro frentes abiertos en el Acto III y siete finales distintos (más dos finales de fracaso).

## La Cuadrilla del Pilar 9

- **Gaizka «Tijeras» Arrese** (49), editor de traumas nacido en la Chatarra.
- **Mercedes «Cirio» Arana-Wu** (44), desertora de la Granja y del Silencio.
- **Nico «Pichón» Ruiz-Cabrales** (23), funámbulo de grúas.
- **Edurne «Carroña» Salgado** (31), provocadora de accidentes *(4.ª PJ opcional)*.

El cuadernillo de jugadores incluye las cuatro fichas con retrato documental. Los secretos privados van aparte, en el Libro del Director y en la página 8 del atrezzo.

## Contenido de la edición

- **Parte I — Ambientación (`DOC-01` a `DOC-05`):** El Colapso del Espejo y cronología (2028–2094), Economía de la Experiencia Cruda y los dos bloques (Occidental y Sinocéntrico), El Estuario con mapa esquemático y tres niveles (La Bruma, La Chatarra y Las Profundidades), Vida cotidiana con tablas d10, y Facciones, voces y glosario.
- **Parte II — Reglas del juego (`DOC-06`):** *Dados de Riesgo* al completo, Patrocinios, Quemadura Neural, Silencio, relojes, Zona Muda, creación rápida de PJ y seguridad en mesa.
- **Parte III — La Aventura (`DOC-07` a `DOC-14`):** Trasfondo del Director, Prólogo y Acto I (Marea Baja), Acto II (Las Profundidades), Acto III (Marea Alta: cuatro frentes), Clímax en La Boca (Sopela) y siete finales, relojes/pistas/amenazas, pregenerados con secretos y transcripción de ayudas + Léxico de manos.

## Compilar

Hace falta XeLaTeX (TeX Live 2023 o posterior), Python 3 con Pillow y Google Chrome o Chromium para el atrezzo. Las fuentes libres (Source Serif Pro, Chakra Petch, Rajdhani, Space Mono y DejaVu Sans; licencias OFL/libres) van incluidas en `fonts/`.

```bash
make                # main.pdf + jugadores.pdf + atrezzo.pdf
make main           # solo el Libro del Director (3 pasadas)
make jugadores      # solo el Cuadernillo de jugadores
make atrezzo        # HTML + CSS + Chrome sin cabeza → atrezzo.pdf
make imagenes       # regenera images/ y images/pdf/ desde images/gen/
make clean          # borra auxiliares, conserva los PDF finales
```

Las portadas usan `remember picture`, así que hacen falta tres pasadas de XeLaTeX. El `Makefile` ejecuta XeLaTeX con `env -u TEXINPUTS` para que embeba los derivados ligeros de `images/pdf/` en lugar de los maestros de `images/`.

## Atrezzo imprimible

`atrezzo.pdf` (8 páginas A4) contiene:

| N.º | Pieza |
| :-- | :-- |
| 01 | Portada y guía de entrega para el Director |
| 02 | Aviso de Desahucio (72 h, 40 Pulsos) y Contrato de Cesión Neural (Hesperia Mutual) |
| 03 | Feed de Subasta en vivo de la Lonja Titanio (Lote #0000) |
| 04 | Hoja de Libro Mayor Neural, pistas de Quemadura y relojes de mesa |
| 05 | Mapa esquemático de los túneles de Los Mudos (Bilbao–Gallarta) |
| 06 | Mazo de 12 Tarjetas de Patrocinio recortables (+2 P) |
| 07 | Fragmento desclasificado de la Lista del Proyecto Tabula Rasa (Archivo Lázaro) |
| 08 | Cartas recortables de Secreto Privado para los 4 pregenerados |

## Estructura

```text
main.tex · jugadores.tex            libros A5 (XeLaTeX)
espejo.sty                          identidad visual de dossier industrial claro (opción [impresion])
chapters/                           capítulos del Libro del Director, cuadernillo y fichas compartidas
mapa_costa.tex                      esquema vectorial de la costa cantábrica (generado)
tools/                              mapa.py, prepare_images.py
atrezzo/                            build_atrezzo.py (HTML+CSS → Chrome → atrezzo.pdf)
images/ · images/pdf/ · images/gen/ · fonts/
```

## Anclajes reales

Los lugares reales de la costa cantábrica (Alto Horno nº 1 de Sestao, Puente Bizkaia, cable MAREA en la playa de Arrietara en Sopela, Corta Bodovalle en Gallarta, Cueva de El Castillo en Puente Viesgo, Universidad Laboral y El Musel en Gijón, y el *Elogio del Horizonte* en el cerro de Santa Catalina) aparecen como ruinas o reutilizaciones imaginarias de 2094; sus datos históricos básicos están contrastados en `DOC-03`.

## Créditos y licencia

- **Texto, diseño y edición:** samtzai
- **Ilustraciones:** fotografía documental generada con IA para esta edición (sin texto embebido)
- **Tipografías:** Source Serif Pro, Chakra Petch, Rajdhani, Space Mono y DejaVu Sans (OFL / libres)
- **Licencia:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)
