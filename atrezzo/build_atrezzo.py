#!/usr/bin/env python3
"""Genera atrezzo.pdf (8 páginas A4 imprimibles) mediante HTML+CSS y Google Chrome sin cabeza.
Estética de dossier clínico / industrial (papel hueso, carbón, rojo óxido, azul petróleo)."""
from pathlib import Path
import subprocess, shutil, sys

ROOT = Path(__file__).resolve().parent.parent
OUT_HTML = ROOT / "atrezzo" / "atrezzo.html"
OUT_PDF = ROOT / "atrezzo.pdf"
FONTS = (ROOT / "fonts").resolve().as_uri()

PATROCINIOS = [
    ("01", "AVERÍA EN EL ASCENSOR", "Un ascensor o compuerta falla en el peor segundo y parte al grupo en dos."),
    ("02", "TORMENTA ÁCIDA", "El temporal arrecia: la lluvia quema ojos y equipo (−1 dado a la vista en esta escena)."),
    ("03", "PRIMER PLANO DE LA LONJA", "Un dron de la Lonja Titanio baja a grabaros en directo (+1 al reloj El Cerco)."),
    ("04", "OFERTA AL OÍDO", "Tu Tasador sube el volumen con una contraoferta que te distrae en plena acción."),
    ("05", "CARA CONOCIDA", "Un antiguo acreedor o socio de la Chatarra te reconoce y exige hablar ahora."),
    ("06", "PASARELA OXIDADA", "Un peldaño o tablón cede bajo tu peso: tirada inmediata de Cuerpo o Magullado."),
    ("07", "APAGÓN DE SECTOR", "Tres minutos a oscuras salvo linternas de dínamo y velas."),
    ("08", "PELEA PATROCINADA", "Un provocador local monta una trifulca justo delante de vuestra salida."),
    ("09", "PEAJE BLOQUEADO", "Un cobrador de Hesperia congela el acceso o retiene la barquilla."),
    ("10", "ECO NEURAL", "Un fragmento de recuerdo ajeno cruza tu cabeza en mitad de una frase."),
    ("11", "MAREA ADELANTADA", "El agua sube media hora antes de lo previsto y anega el regreso."),
    ("12", "GESTO ANTE CÁMARA", "El postor exige una verdad incómoda en voz alta para liberar los 2 Pulsos."),
]

cards_html = "\n".join(
    f'''<div class="card">
      <div class="card-top"><span>PATROCINIO #{num}</span><span class="badge">+2 P</span></div>
      <div class="card-title">{tit}</div>
      <div class="card-body">{txt}</div>
      <div class="card-foot">LONJA TITANIO // ACEPTAR ANTES DE TIRAR</div>
    </div>'''
    for num, tit, txt in PATROCINIOS
)

quem_rows = "\n".join(
    f'''<div class="track-row">
      <div class="track-name">{pj}</div>
      <div class="boxes">{"".join(f'<span class="box {"ash" if i>=6 and i<10 else ("sil" if i==10 else "")}">{i}</span>' for i in range(1,11))}</div>
      <div class="heridas">Heridas: □ Mag. □ Roto □ Lím.</div>
    </div>'''
    for pj in ["GAIZKA (init. 6)", "MERCEDES (init. 7)", "NICO (init. 5)", "EDURNE (opc. 3)"]
)

HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>La Sangre del Silicio — Atrezzo imprimible (A4)</title>
<style>
@font-face {{ font-family: 'Serif'; src: url('{FONTS}/SourceSerifPro-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: 'Serif'; src: url('{FONTS}/SourceSerifPro-Semibold.ttf'); font-weight: 600; }}
@font-face {{ font-family: 'Serif'; src: url('{FONTS}/SourceSerifPro-It.ttf'); font-style: italic; }}
@font-face {{ font-family: 'Display'; src: url('{FONTS}/ChakraPetch-Bold.ttf'); font-weight: 700; }}
@font-face {{ font-family: 'UI'; src: url('{FONTS}/Rajdhani-SemiBold.ttf'); font-weight: 600; }}
@font-face {{ font-family: 'Mono'; src: url('{FONTS}/SpaceMono-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: 'Mono'; src: url('{FONTS}/SpaceMono-Bold.ttf'); font-weight: 700; }}

:root {{
  --papel: #F4F1EA; --panel: #EAE5DA; --suave: #EFECE4; --tinta: #1B1E21;
  --oxido: #9E3A26; --petroleo: #2B505E; --petroleo-osc: #1C3843; --regla: #CFCAC0; --gris: #596066;
}}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--papel); color: var(--tinta); font-family: 'Serif', Georgia, serif; font-size: 10pt; line-height: 1.42; }}
.page {{
  width: 210mm; height: 297mm; padding: 14mm 15mm 13mm 15mm;
  background: var(--papel); page-break-after: always; position: relative; overflow: hidden;
}}
.page:last-child {{ page-break-after: auto; }}
.meta {{ font-family: 'Mono', monospace; font-size: 7.2pt; color: var(--petroleo); letter-spacing: .04em; display: flex; justify-content: space-between; border-bottom: 1px solid var(--regla); padding-bottom: 2.5mm; margin-bottom: 4mm; }}
.meta .tag {{ color: var(--oxido); font-weight: 700; }}
h1 {{ font-family: 'Display', sans-serif; font-size: 20pt; margin: 0 0 2mm 0; letter-spacing: .02em; text-transform: uppercase; }}
h2 {{ font-family: 'UI', sans-serif; font-size: 12.5pt; color: var(--petroleo-osc); text-transform: uppercase; margin: 4mm 0 2mm 0; border-bottom: .7pt solid var(--regla); padding-bottom: 1mm; }}
.rule {{ height: 2px; background: linear-gradient(90deg, var(--oxido) 0 28mm, var(--petroleo) 28mm 52mm, var(--regla) 52mm 100%); margin: 2mm 0 4mm 0; }}
.foot {{ position: absolute; left: 15mm; right: 15mm; bottom: 8mm; border-top: .5pt solid var(--regla); padding-top: 2mm; font-family: 'Mono', monospace; font-size: 6.5pt; color: var(--gris); display: flex; justify-content: space-between; }}

table {{ width: 100%; border-collapse: collapse; font-size: 8.8pt; margin: 2.5mm 0 4mm 0; }}
th {{ background: var(--petroleo-osc); color: var(--papel); font-family: 'Mono', monospace; font-size: 7.2pt; text-align: left; padding: 2mm 2.5mm; text-transform: uppercase; }}
td {{ padding: 2mm 2.5mm; border-bottom: .5pt solid var(--regla); vertical-align: top; }}
tr:nth-child(even) td {{ background: var(--suave); }}

.doc-box {{ border: 1px solid var(--tinta); background: #FAF8F3; padding: 5.5mm 6mm; margin-bottom: 5mm; position: relative; }}
.doc-box.ox {{ border-top: 3.5px solid var(--oxido); }}
.doc-box.pt {{ border-top: 3.5px solid var(--petroleo); }}
.stamp {{ position: absolute; top: 5mm; right: 6mm; border: 1.5px solid var(--oxido); color: var(--oxido); font-family: 'Mono', monospace; font-weight: 700; font-size: 7.5pt; padding: 1.2mm 2.8mm; transform: rotate(-4deg); letter-spacing: .06em; }}
.mono {{ font-family: 'Mono', monospace; font-size: 8pt; }}
.cut {{ border-top: 1px dashed var(--gris); margin: 4.5mm 0; text-align: center; font-family: 'Mono', monospace; font-size: 6.2pt; color: var(--gris); padding-top: 1mm; }}

.term {{ background: var(--panel); border-left: 3px solid var(--petroleo); padding: 4mm 5mm; font-family: 'Mono', monospace; font-size: 8pt; line-height: 1.55; margin: 3mm 0; }}
.kpi-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; margin: 3.5mm 0; }}
.kpi {{ background: var(--panel); border: .6pt solid var(--regla); border-top: 2px solid var(--oxido); padding: 2.5mm 3mm; }}
.kpi .k {{ font-family: 'Mono', monospace; font-size: 6.4pt; color: var(--gris); text-transform: uppercase; }}
.kpi .v {{ font-family: 'Display', sans-serif; font-size: 14pt; color: var(--tinta); margin-top: .8mm; }}

.track-row {{ display: flex; align-items: center; justify-content: space-between; border: .6pt solid var(--regla); background: #FAF8F3; padding: 2.2mm 3mm; margin-bottom: 2.2mm; }}
.track-name {{ font-family: 'Mono', monospace; font-weight: 700; font-size: 7.5pt; width: 38mm; color: var(--petroleo-osc); }}
.boxes {{ display: flex; gap: 1.5mm; }}
.box {{ width: 7.2mm; height: 7.2mm; border: .8pt solid var(--tinta); display: inline-flex; align-items: center; justify-content: center; font-family: 'Mono', monospace; font-size: 7pt; background: #FFF; }}
.box.ash {{ background: var(--panel); }}
.box.sil {{ background: #E9CFC7; border-color: var(--oxido); color: var(--oxido); font-weight: 700; }}
.heridas {{ font-family: 'Mono', monospace; font-size: 6.8pt; color: var(--gris); width: 44mm; text-align: right; }}

.cards {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3.5mm; margin-top: 2mm; }}
.card {{ border: 1px dashed var(--gris); background: #FAF8F3; padding: 3mm 3.2mm; height: 59mm; display: flex; flex-direction: column; justify-content: space-between; }}
.card-top {{ display: flex; justify-content: space-between; align-items: center; font-family: 'Mono', monospace; font-size: 6.5pt; color: var(--petroleo); border-bottom: .6pt solid var(--regla); padding-bottom: 1.2mm; }}
.badge {{ background: var(--oxido); color: var(--papel); font-weight: 700; padding: .4mm 1.8mm; font-size: 7pt; }}
.card-title {{ font-family: 'UI', sans-serif; font-size: 10pt; font-weight: 700; color: var(--tinta); margin: 1.5mm 0 1mm 0; }}
.card-body {{ font-size: 8.3pt; line-height: 1.35; flex: 1; }}
.card-foot {{ font-family: 'Mono', monospace; font-size: 5.8pt; color: var(--gris); border-top: .5pt solid var(--regla); padding-top: 1.2mm; }}

.secrets {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; margin-top: 3mm; }}
.sec-card {{ border: 1px dashed var(--tinta); border-top: 3px solid var(--oxido); background: #FAF8F3; padding: 5mm; min-height: 112mm; display: flex; flex-direction: column; justify-content: space-between; }}
.sec-card h3 {{ font-family: 'Display', sans-serif; font-size: 12pt; margin: 0 0 2mm 0; text-transform: uppercase; }}
.sec-card p {{ font-size: 9pt; line-height: 1.45; margin: 0 0 2.5mm 0; }}
.sec-warn {{ font-family: 'Mono', monospace; font-size: 6.5pt; color: var(--oxido); border-top: .6pt solid var(--regla); padding-top: 2mm; }}
.redacted {{ background: var(--tinta); color: var(--tinta); padding: 0 1.5mm; }}
</style>
</head>
<body>

<!-- PÁGINA 1: PORTADA Y GUÍA DE ENTREGA -->
<div class="page">
  <div class="meta"><span>EXPEDIENTE EST-2094 // PAQUETE DE ATREZZO IMPRIMIBLE (A4)</span><span class="tag">USO DE MESA</span></div>
  <h1>La Sangre del Silicio<br>Atrezzo de Campaña</h1>
  <div class="rule"></div>
  <p style="font-style:italic;color:var(--gris);margin-bottom:5mm;">Ocho páginas A4 listas para imprimir y recortar, diseñadas con la misma estética de dossier clínico e industrial que el Libro del Director. Todas las piezas se entregan progresivamente conforme avanza la aventura.</p>

  <h2>Guía de entrega para el Director de Juego</h2>
  <table>
    <thead><tr><th style="width:14mm">Pág.</th><th style="width:58mm">Pieza</th><th>Cuándo entregarla en mesa</th></tr></thead>
    <tbody>
      <tr><td class="mono"><strong>02</strong></td><td><strong>Aviso de Desahucio (Pilar 9)</strong></td><td>Al abrir el <strong>Prólogo</strong>: sobre la mesa antes de que suenen los Tasadores.</td></tr>
      <tr><td class="mono"><strong>02</strong></td><td><strong>Contrato de Cesión Neural</strong></td><td>En la reunión del Prólogo con <strong>Delfina Vázquez-Arrieta</strong> (Hesperia Mutual).</td></tr>
      <tr><td class="mono"><strong>03</strong></td><td><strong>Feed de Subasta (Lonja Titanio)</strong></td><td>En el <strong>Acto I (Escena 1)</strong>, cuando llegan a las gradas del Guggenheim hundido.</td></tr>
      <tr><td class="mono"><strong>04</strong></td><td><strong>Libro Mayor y Pistas de Quemadura</strong></td><td>Desde el inicio de la sesión 1, en el centro de la mesa para llevar Pulsos y relojes.</td></tr>
      <tr><td class="mono"><strong>05</strong></td><td><strong>Mapa de túneles (Bilbao–Gallarta)</strong></td><td>En el <strong>Acto I (Escena 3)</strong>, al hablar con el Doctor Basurto o bajar por Zazpikaleak.</td></tr>
      <tr><td class="mono"><strong>06</strong></td><td><strong>Mazo de Tarjetas de Patrocinio (12)</strong></td><td>Recortar antes de jugar. Ofrecer una carta (+2 P) en cualquier escena de riesgo.</td></tr>
      <tr><td class="mono"><strong>07</strong></td><td><strong>Fragmento de la Lista Tabula Rasa</strong></td><td>En el <strong>Acto III (Frente B)</strong>, cuando Lázaro abre el registro en El Musel (Gijón).</td></tr>
      <tr><td class="mono"><strong>08</strong></td><td><strong>Cartas de Secreto Privado (4)</strong></td><td>Recortar y entregar dobladas a cada jugador al comienzo de la sesión 1.</td></tr>
    </tbody>
  </table>

  <div class="term">
    &gt; RECOMENDACIÓN DE IMPRESIÓN: A4 vertical, escala 100 %, papel ahuesado o blanco de 90–120 g.<br>
    &gt; Las páginas 02, 06 y 08 llevan líneas discontinuas de corte.<br>
    &gt; Licencia: CC BY-NC-SA 4.0 · Autor: samtzai · El Estuario, 2094.
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · ATREZZO A4</span><span>PÁGINA 01 / 08</span></div>
</div>

<!-- PÁGINA 2: AVISO DE DESAHUCIO + CONTRATO HESPERIA -->
<div class="page">
  <div class="meta"><span>ANEXO A-01 / A-02 // PRÓLOGO — EL DESAHUCIO</span><span class="tag">RECORTABLE</span></div>

  <div class="doc-box ox">
    <div class="stamp">PLAZO: 72 HORAS</div>
    <div class="mono" style="color:var(--petroleo);margin-bottom:1.5mm;">ADMINISTRACIÓN DE PLATAFORMA · NEGURI-ALTO · PILAR 9 (SECTOR BAJO)</div>
    <h1 style="font-size:15pt;margin-bottom:1.5mm;">NOTIFICACIÓN AUTOMÁTICA DE DESAHUCIO</h1>
    <div class="mono" style="color:var(--gris);margin-bottom:3mm;">EXP. DH-2094-118 · MÓDULO HABITACIONAL 9-B · EMISIÓN SIN VISTA PREVIA</div>
    <table>
      <tr><th style="width:45mm">Titulares solidarios</th><td>Arrese, Gaizka · Arana-Wu, Mercedes · Ruiz-Cabrales, Nico (y ocupantes)</td></tr>
      <tr><th>Deuda de renta vencida</th><td><strong style="color:var(--oxido)">40,0 PULSOS (P)</strong> — tres semanas impagadas + tasa de filtrado de aire</td></tr>
      <tr><th>Ejecución automática</th><td>Bloqueo de cerradura biométrica y traslado de enseres al <strong>Nivel del Agua (La Chatarra)</strong> al vencimiento de las 72 horas.</td></tr>
    </table>
    <p style="font-size:8.5pt;color:var(--gris);margin:0;">Aviso del Tasador de Plataforma: <em>«Una subida de riesgo controlada durante las próximas 48 horas puede evitar el descenso de nivel. Consulte opciones de hipoteca de señal con Hesperia Mutual.»</em></p>
  </div>

  <div class="cut">✂ — — — — — — — — — CORTAR POR LA LÍNEA — — — — — — — — — ✂</div>

  <div class="doc-box pt">
    <div class="stamp" style="border-color:var(--petroleo);color:var(--petroleo);">CONFIDENCIAL</div>
    <div class="mono" style="color:var(--petroleo);margin-bottom:1.5mm;">HESPERIA MUTUAL · DIVISIÓN DE SINIESTROS VOLUNTARIOS · AGUJA DE ABANDOIBARRA</div>
    <h1 style="font-size:15pt;margin-bottom:1.5mm;">CONTRATO DE ENCARGO Y CESIÓN NEURAL</h1>
    <div class="mono" style="color:var(--gris);margin-bottom:3mm;">REF. HV-00-17 // ACTIVO «LOTE CERO» // FIRMA: DELFINA VÁZQUEZ-ARRIETA</div>
    <p style="font-size:8.8pt;margin:0 0 2.5mm 0;"><strong>1. Objeto del encargo:</strong> localización, extracción y entrega viva —<em>sin conexión, enlace ni lectura neural previa</em>— de un activo femenino sin implante (edad aproximada: 23 años) oculto en los túneles anegados de la Margen Izquierda.</p>
    <p style="font-size:8.8pt;margin:0 0 2.5mm 0;"><strong>2. Contraprestación:</strong> cancelación íntegra de la deuda común del Pilar 9 (<strong>40 P</strong>) y de las deudas personales registradas de cada agente, más <strong>20 P</strong> en metálico neural por cabeza y una sesión clínica de reposo cortical.</p>
    <p style="font-size:8.8pt;margin:0 0 3mm 0;"><strong>3. Cláusula 14.b (Cesión Neural):</strong> el Cedente acepta que toda emoción generada durante la vigencia de este contrato es propiedad exclusiva del Cesionario, incluidas aquellas que el Cedente no llegue a sentir.</p>
    <div style="display:flex;justify-content:space-between;margin-top:5mm;" class="mono">
      <span>FIRMA AGENTES: __________________________</span>
      <span>AUTORIZA: <em>D. Vázquez-Arrieta</em></span>
    </div>
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · PRÓLOGO</span><span>PÁGINA 02 / 08</span></div>
</div>

<!-- PÁGINA 3: FEED DE SUBASTA LONJA TITANIO -->
<div class="page">
  <div class="meta"><span>ANEXO A-03 // ACTO I — LONJA TITANIO (GUGGENHEIM HUNDIDO)</span><span class="tag">EMISIÓN EN VIVO</span></div>
  <h1>Lonja Titanio · Sala Cerrada 04</h1>
  <div class="rule"></div>
  <div class="mono" style="color:var(--oxido);font-weight:700;margin-bottom:3mm;">LOTE #0000 // «LOTE CERO — ENTROPÍA VIRGEN SIN HISTORIAL DE RED»</div>

  <div class="kpi-grid">
    <div class="kpi"><div class="k">Puja actual</div><div class="v">12.400 P</div></div>
    <div class="kpi"><div class="k">Comisión de Lonja</div><div class="v">12,0 %</div></div>
    <div class="kpi"><div class="k">Cuenta atrás</div><div class="v">64:18:02</div></div>
  </div>

  <div class="term">
    &gt; VERIFICACIÓN DE IMPOSTURA: EXENTA (SUJETO SIN IMPLANTE PREVIO)<br>
    &gt; ESTADO DEL ACTIVO: EN TRÁNSITO // SECTOR MARGEN IZQUIERDA (BAJO COTA)<br>
    &gt; ADVERTENCIA TÉCNICA: LA PRIMERA LECTURA ES IRREPETIBLE. CUALQUIER CONTACTO CON UN TASADOR LOCAL ANULA LA GARANTÍA DE LOTE VIRGEN.
  </div>

  <h2>Registro reciente de pujas verificadas</h2>
  <table>
    <thead><tr><th style="width:22mm">Hora</th><th style="width:45mm">Postor (código)</th><th style="width:26mm">Puja</th><th>Observaciones de sala</th></tr></thead>
    <tbody>
      <tr><td class="mono">21:04:11</td><td class="mono">CASA-01 (Lisboa/Bilbao)</td><td class="mono"><strong>8.000 P</strong></td><td>Apertura reservada con aval de póliza.</td></tr>
      <tr><td class="mono">21:09:44</td><td class="mono">DEL-WL (Gijón/Santander)</td><td class="mono"><strong>9.500 P</strong></td><td>Solicita cláusula de «conservación viva sin descarga».</td></tr>
      <tr><td class="mono">21:14:02</td><td class="mono">PRIV-ARQ (Neguri-Alto)</td><td class="mono"><strong>11.200 P</strong></td><td>Puja condicionada a emisión abierta de la extracción.</td></tr>
      <tr><td class="mono">21:19:37</td><td class="mono">CASA-01 (Lisboa/Bilbao)</td><td class="mono"><strong>12.400 P</strong></td><td>Puja dominante. Equipo de extracción secundario en alerta.</td></tr>
    </tbody>
  </table>

  <div class="doc-box ox" style="margin-top:6mm;">
    <div class="mono" style="color:var(--oxido);font-weight:700;margin-bottom:1.5mm;">NOTA DE CORREDOR (GARABATEADA AL MARGEN)</div>
    <p style="font-style:italic;margin:0;font-size:9.2pt;">«No bajáis solos: Rafa “Cuervo” y las Gaviotas de Hierro compraron bombonas hace una hora. Y una cosa rara: el soplo sobre el Lote Cero no salió de Hesperia —salió de dentro de los túneles.»</p>
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · ACTO I</span><span>PÁGINA 03 / 08</span></div>
</div>

<!-- PÁGINA 4: LIBRO MAYOR Y PISTAS DE QUEMADURA -->
<div class="page">
  <div class="meta"><span>ANEXO A-04 // HOJA DE CONTROL DE MESA (CUADRILLA DEL PILAR 9)</span><span class="tag">IMPRIMIR</span></div>
  <h1>Libro Mayor y Quemadura Neural</h1>
  <div class="rule"></div>

  <h2>Pistas de Quemadura Neural (0–5 Fatiga · 6–9 Ceniza [−2 P / Eco] · 10 Silencio)</h2>
  {quem_rows}

  <h2>Libro Mayor Común — Deuda Pilar 9: 40 P (Plazo: 72 horas)</h2>
  <table>
    <thead><tr><th style="width:28mm">Escena / Día</th><th>Concepto (empuje, patrocinio, gasto o abono)</th><th style="width:20mm">+/− P</th><th style="width:22mm">Saldo</th></tr></thead>
    <tbody>
      <tr><td class="mono">Inicio</td><td>Deuda de alquiler atrasada · Módulo 9-B</td><td class="mono">−40 P</td><td class="mono"><strong>−40 P</strong></td></tr>
      {"".join('<tr><td style="height:7.5mm"></td><td></td><td></td><td></td></tr>' for _ in range(9))}
    </tbody>
  </table>

  <h2>Relojes visibles en mesa</h2>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:2mm;text-align:center;">
    {"".join(f'''<div style="border:.6pt solid var(--regla);background:#FAF8F3;padding:3mm;">
      <svg width="58" height="58" viewBox="0 0 60 60">
        <circle cx="30" cy="30" r="25" fill="#F4F1EA" stroke="#1B1E21" stroke-width="1.5"/>
        {"".join(f'<line x1="30" y1="30" x2="{30+25*__import__("math").cos(__import__("math").radians(90-i*360/seg)):.1f}" y2="{30-25*__import__("math").sin(__import__("math").radians(90-i*360/seg)):.1f}" stroke="#1B1E21" stroke-width="1"/>' for i in range(seg))}
      </svg>
      <div class="mono" style="font-weight:700;color:var(--petroleo-osc);margin-top:1mm;">{tit} ({seg})</div>
    </div>''' for tit, seg in [("EL DESAHUCIO", 6), ("EL CERCO", 8), ("LA MAREA / PRESIÓN", 6)])}
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · HOJA DE MESA</span><span>PÁGINA 04 / 08</span></div>
</div>

<!-- PÁGINA 5: MAPA ESQUEMÁTICO DE TÚNELES (SVG) -->
<div class="page">
  <div class="meta"><span>ANEXO A-05 // ACTO I–II — RED SUBTERRÁNEA MARGEN IZQUIERDA</span><span class="tag">PLANO DE CAMPO</span></div>
  <h1>Túneles de Los Mudos (Bilbao–Gallarta)</h1>
  <div class="rule"></div>
  <p style="font-size:9pt;color:var(--gris);margin:0 0 4mm 0;">Croquis facilitado por el Doctor Basurto (Sestao). Esquema no a escala: las estaciones antiguas del Metro de Bilbao y los colectores enlazan bajo cota con las galerías mineras de la Corta Bodovalle.</p>

  <div style="border:1px solid var(--tinta);background:#FAF8F3;padding:4mm;">
    <svg viewBox="0 0 700 440" width="100%" style="display:block;">
      <!-- Franja de nivel del agua -->
      <rect x="0" y="0" width="700" height="72" fill="#EAE5DA"/>
      <line x1="0" y1="72" x2="700" y2="72" stroke="#2B505E" stroke-width="2" stroke-dasharray="6,4"/>
      <text x="14" y="22" font-family="Mono" font-size="11" fill="#2B505E" font-weight="700">NIVEL DEL AGUA (LA CHATARRA · 0 m)</text>
      <text x="14" y="64" font-family="Mono" font-size="10" fill="#596066">cota de inundación tras la Subida (2055–2068) · sin señal bajo -20 m</text>

      <!-- Pozos de bajada -->
      <line x1="95" y1="72" x2="95" y2="175" stroke="#9E3A26" stroke-width="3" stroke-dasharray="4,3"/>
      <text x="103" y="118" font-family="Mono" font-size="10" fill="#9E3A26" font-weight="700">SUPERPOZO 50 m</text>
      <text x="103" y="132" font-family="Mono" font-size="9" fill="#596066">(vigilado por drones)</text>

      <line x1="330" y1="72" x2="330" y2="195" stroke="#2B505E" stroke-width="2.5" stroke-dasharray="4,3"/>
      <text x="338" y="118" font-family="Mono" font-size="10" fill="#2B505E">Colectores Barakaldo</text>
      <text x="338" y="132" font-family="Mono" font-size="9" fill="#596066">(peaje Cofradía)</text>

      <!-- Línea principal de Metro inundado -->
      <path d="M 95 175 L 210 195 L 330 195 L 460 220 L 560 265" fill="none" stroke="#1C3843" stroke-width="5"/>
      <!-- Ramal a Capilla de las Manos -->
      <path d="M 460 220 L 460 325" fill="none" stroke="#9E3A26" stroke-width="3.5"/>
      <!-- Galerías mineras hacia Gallarta -->
      <path d="M 460 325 L 585 350 L 635 160 L 635 72" fill="none" stroke="#9E3A26" stroke-width="3" stroke-dasharray="7,4"/>

      <!-- Nodos -->
      <circle cx="95" cy="175" r="7" fill="#9E3A26"/>
      <text x="32" y="200" font-family="Mono" font-size="11" fill="#1B1E21" font-weight="700">Zazpikaleak</text>
      <text x="32" y="214" font-family="Mono" font-size="9" fill="#596066">(Casco Viejo)</text>

      <circle cx="210" cy="195" r="6" fill="#2B505E"/>
      <text x="178" y="222" font-family="Mono" font-size="10" fill="#1B1E21">Abando / S. Mamés</text>
      <text x="178" y="236" font-family="Mono" font-size="9" fill="#9E3A26">⚠ sifón marea alta</text>

      <circle cx="330" cy="195" r="6" fill="#2B505E"/>
      <text x="300" y="222" font-family="Mono" font-size="10" fill="#1B1E21">Barakaldo</text>
      <text x="300" y="236" font-family="Mono" font-size="9" fill="#596066">patrulla Cerrados</text>

      <circle cx="460" cy="220" r="9" fill="#9E3A26"/>
      <text x="476" y="214" font-family="Mono" font-size="11.5" fill="#9E3A26" font-weight="700">COCHERA DE SESTAO</text>
      <text x="476" y="228" font-family="Mono" font-size="9.5" fill="#1B1E21">«El Refectorio» (200 Mudos)</text>

      <circle cx="560" cy="265" r="5" fill="#596066"/>
      <text x="515" y="286" font-family="Mono" font-size="9.5" fill="#596066">Portugalete / Kabiezes</text>

      <circle cx="460" cy="325" r="8" fill="#1C3843"/>
      <text x="278" y="328" font-family="Mono" font-size="11" fill="#1C3843" font-weight="700">CAPILLA DE LAS MANOS</text>
      <text x="278" y="342" font-family="Mono" font-size="9" fill="#596066">manos de ocre · Zona Muda</text>

      <circle cx="585" cy="350" r="6" fill="#9E3A26"/>
      <text x="445" y="378" font-family="Mono" font-size="9.5" fill="#9E3A26">Galerías Zona Minera (&gt;50 km · gas)</text>

      <circle cx="635" cy="72" r="8" fill="#9E3A26"/>
      <text x="530" y="36" font-family="Mono" font-size="11" fill="#9E3A26" font-weight="700">CORTA BODOVALLE</text>
      <text x="530" y="50" font-family="Mono" font-size="9" fill="#1B1E21">Gallarta (salida al lago negro)</text>
    </svg>
  </div>

  <div class="term" style="margin-top:4mm;">
    &gt; NOTAS DE SEGURIDAD SUBTERRÁNEA:<br>
    &gt; 1. Apaga luces eléctricas potentes: atraen Pescadores de Datos (drones de búsqueda).<br>
    &gt; 2. Si la llama de la vela azulada parpadea o se apaga, retrocede: bolsa de gas.<br>
    &gt; 3. En territorio mudo, muestra siempre la palma abierta al frente (saludo de paz).
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · ACTO I–II</span><span>PÁGINA 05 / 08</span></div>
</div>

<!-- PÁGINA 6: 12 TARJETAS DE PATROCINIO RECORTABLES -->
<div class="page">
  <div class="meta"><span>ANEXO A-06 // MAZO DE PATROCINIOS (+2 PULSOS POR COMPLICACIÓN)</span><span class="tag">12 CARTAS RECORTABLES</span></div>
  <div class="cards">
    {cards_html}
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · TARJETAS DE PATROCINIO</span><span>PÁGINA 06 / 08</span></div>
</div>

<!-- PÁGINA 7: FRAGMENTO DE LA LISTA TABULA RASA -->
<div class="page">
  <div class="meta"><span>ANEXO A-07 // ACTO III — ARCHIVO LÁZARO (EL MUSEL, GIJÓN)</span><span class="tag">DESCLASIFICADO</span></div>
  <h1>Proyecto Tabula Rasa · Cohorte 2071</h1>
  <div class="rule"></div>
  <div class="mono" style="color:var(--gris);margin-bottom:3mm;">ORIGEN: CLÍNICA DE LA ATALAYA (GETXO) · PATROCINADOR ORIGINAL: HESPERIA MUTUAL · CIERRE Y DISPERSIÓN: MARZO 2080</div>

  <table>
    <thead><tr><th style="width:18mm">Código</th><th style="width:40mm">Nombre registrado</th><th style="width:28mm">Destino 2080</th><th>Estado en Archivo Lázaro</th></tr></thead>
    <tbody>
      <tr><td class="mono">SUJ-04</td><td>Miren Etxebarria</td><td>Campus Laboral</td><td>VIVA · Bloque Sinocéntrico (Granja).</td></tr>
      <tr><td class="mono">SUJ-09</td><td><span class="redacted">XXXXXXXXXXXX</span></td><td>Coleccionista (Bruma)</td><td>AGOTADO / FALLECIDO (2086).</td></tr>
      <tr><td class="mono">SUJ-12</td><td>Jon Ander Zabaleta</td><td>Hesperia Lisboa</td><td>EN SILENCIO CORTICAL DESDE 2089.</td></tr>
      <tr><td class="mono" style="color:var(--oxido);font-weight:700;">SUJ-17</td><td><strong>Maialen Ibarra Sánchez</strong></td><td><strong>EVADIDA (14/03/2080)</strong></td><td>Asistida por enfermero Telmo Garai. Sin implante.</td></tr>
      <tr><td class="mono">SUJ-22</td><td>Daniela Menéndez</td><td>Campus Laboral</td><td>VIVA · En evaluación (hija de R. Menéndez).</td></tr>
      <tr><td class="mono">SUJ-27</td><td><span class="redacted">XXXXXXXXXXXX</span></td><td>Sin registro</td><td>DESAPARECIDO EN LA SUBIDA.</td></tr>
      <tr style="background:#F3E5E0;"><td class="mono" style="color:var(--oxido);font-weight:700;">SUJ-31</td><td><strong>Nico Ruiz-Cabrales</strong></td><td><strong>SIN REGISTRO CIVIL</strong></td><td><strong>Recogido en la Chatarra (2080). Rechazo cortical nativo.</strong></td></tr>
      <tr><td class="mono">SUJ-38</td><td>Aitor Lekube</td><td>Mercado Austral</td><td>PARADERO DESCONOCIDO · Señal inactiva.</td></tr>
    </tbody>
  </table>

  <div class="doc-box pt" style="margin-top:5mm;">
    <div class="mono" style="color:var(--petroleo);font-weight:700;margin-bottom:2mm;">TRANSCRIPCIÓN DE LÁZARO // CINTA DE TESTIMONIO #09 (BÓVEDA EL MUSEL)</div>
    <p style="font-style:italic;font-size:9.5pt;margin:0 0 2mm 0;">«Cuarenta niños sin espejo. Cuarenta voces antes de la copia. Escuchadme bien, porque no sé mentir en voz alta: <strong>la Primera Lectura sólo ocurre una vez</strong>. Si la conectan por hambre, la señal pura envenena el espejo y arden los dos —la niña y la red—.»</p>
    <p style="font-style:italic;font-size:9.5pt;margin:0;">«Pero si alguien habla sin cable y la máquina aprende a escuchar sin morder… entonces, quizá, el espejo deja de repetirse.»</p>
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · ACTO III</span><span>PÁGINA 07 / 08</span></div>
</div>

<!-- PÁGINA 8: CARTAS DE SECRETO PRIVADO (4 RECORTABLES) -->
<div class="page">
  <div class="meta"><span>ANEXO A-08 // SECRETOS PRIVADOS DE LOS PREGENERADOS</span><span class="tag">ENTREGAR DOBLADO</span></div>
  <div class="secrets">
    <div class="sec-card">
      <div>
        <div class="mono" style="color:var(--petroleo);margin-bottom:1.5mm;">SECRETO PRIVADO · PJ-01</div>
        <h3>Gaizka «Tijeras» Arrese</h3>
        <p>Hace tres años <strong>editaste y vendiste el recuerdo de la muerte de tu esposa Aintzane</strong> para pagar las primeras deudas. No sabes qué pasó de verdad ni si fue culpa tuya.</p>
        <p><strong>Hesperia Mutual</strong> tiene la grabación original completa y Delfina Vázquez-Arrieta te la ofrecerá si entregas a Maialen limpia.</p>
      </div>
      <div class="sec-warn">NO ENSEÑAR A LOS DEMÁS JUGADORES</div>
    </div>
    <div class="sec-card">
      <div>
        <div class="mono" style="color:var(--petroleo);margin-bottom:1.5mm;">SECRETO DOBLE · PJ-02</div>
        <h3>Mercedes «Cirio» Arana-Wu</h3>
        <p>Llevas dos correas: <strong>Song Yilan</strong> (Delegación Wen-Lin) instaló una transmisión oculta en tu reimplante y exige informes para proteger a <strong>Wen</strong> en la Granja.</p>
        <p>Además, el <strong>Abad Plomo</strong> prometió readmitirte entre los Mudos —y que Telmo te perdone— si llevas a Maialen a la <em>Dosis</em>.</p>
      </div>
      <div class="sec-warn">NO ENSEÑAR A LOS DEMÁS JUGADORES</div>
    </div>
    <div class="sec-card">
      <div>
        <div class="mono" style="color:var(--petroleo);margin-bottom:1.5mm;">SECRETO OCULTO · PJ-03 (EL DIRECTOR LO REVELA EN JUEGO)</div>
        <h3>Nico «Pichón» Ruiz-Cabrales</h3>
        <p><em>Nota para ti al empezar:</em> no recuerdas nada anterior a los nueve años, cuando <strong>Rosa</strong> te recogió sin papeles en la Chatarra. Tu Tasador siempre ha dado precios raros y tu nuca duele más que la de los demás.</p>
        <p><strong>(Verdad oculta que descubrirás en partida:</strong> eres el Sujeto 31 de Tabula Rasa, hermano de cohorte de Maialen.)</p>
      </div>
      <div class="sec-warn">ENTREGAR SÓLO EL PRIMER PÁRRAFO SI QUIERES MÁXIMA SORPRESA</div>
    </div>
    <div class="sec-card">
      <div>
        <div class="mono" style="color:var(--petroleo);margin-bottom:1.5mm;">SECRETO OPCIONAL · PJ-04 (4.º JUGADOR)</div>
        <h3>Edurne «Carroña» Salgado</h3>
        <p>En 2092 un «accidente» que montaste en un muelle de Sestao por 9 Pulsos se desmandó y <strong>mató a catorce vecinos</strong>.</p>
        <p><strong>Ofelia Basterra</strong> (Cofradía del Casco) guarda el vídeo completo y lo usa para retener a tu hermano <strong>Dani</strong> como fianza.</p>
      </div>
      <div class="sec-warn">NO ENSEÑAR A LOS DEMÁS JUGADORES</div>
    </div>
  </div>
  <div class="foot"><span>LA SANGRE DEL SILICIO · SECRETOS PRIVADOS</span><span>PÁGINA 08 / 08</span></div>
</div>

</body>
</html>
"""

OUT_HTML.write_text(HTML, encoding="utf-8")
chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
if not chrome:
    sys.exit("No se encontró google-chrome/chromium")
cmd = [
    chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
    "--print-to-pdf-no-header", f"--print-to-pdf={OUT_PDF}",
    OUT_HTML.resolve().as_uri(),
]
subprocess.run(cmd, check=True)
print(f"atrezzo.pdf generado: {OUT_PDF} ({OUT_PDF.stat().st_size // 1024} KiB)")
