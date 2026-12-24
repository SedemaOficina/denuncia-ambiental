# -*- coding: utf-8 -*-
"""El acuse en PDF (DEC-139; forma de formato institucional y croquis, DEC-175).

   Sin envio de correos, la persona se lleva su acuse al terminar. Se
   comprueba que el PDF se arme sin bibliotecas externas, que sea un PDF
   valido, que lleve el folio, la fecha, el logotipo y todo lo que la
   persona reviso, con los acentos bien, y que avise que es un prototipo."""
import os, pathlib, sys, subprocess, tempfile
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8">' +
               RUTA.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
EXTERNO = ('ERR_TUNNEL_CONNECTION_FAILED','net::ERR_','Failed to load resource')
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
SALIDA = pathlib.Path(os.environ.get('ACUSE_PDF', tempfile.gettempdir())) 

def pdf_de(pg, escenario):
    datos = pg.evaluate("""(e) => { cargaEscenario(e); guarda('verificacion','si'); irA(6); enviar();
      return construyeAcusePdf().then(u => Array.from(u)); }""", escenario)
    ruta = SALIDA / ('acuse-%s.pdf' % escenario)
    ruta.write_bytes(bytes(datos))
    return ruta

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1200,'height':900}, accept_downloads=True).new_page()
    err = []
    pg.on('console', lambda m: err.append(m.text) if m.type=='error' and not any(x in m.text for x in EXTERNO) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: '+str(e)))
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(700)

    # ---- 1. El acuse ofrece la descarga ----
    ac = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('verificacion','si'); irA(6); enviar();
      const b = [...document.querySelectorAll('#app button')].find(x => x.textContent.includes('Descargar acuse'));
      return {boton: !!b, texto: document.getElementById('app').innerText}; }""")
    afirma(ac['boton'], 'la pantalla final ofrece «Descargar acuse (PDF)»')
    afirma('no te llegarán por correo' in ac['texto'], 'y dice que el número de registro y el acuse no llegan por correo')
    afirma('Consulta del estado: por desarrollar' in ac['texto'], 'la consulta del estado se marca como pendiente: todavía no existe (DEC-164)')
    fx = pg.evaluate("""() => { const f = document.querySelector('.acuse-datos'), d = document.querySelector('.acuse-acciones .btn');
      const cf = getComputedStyle(f), cd = getComputedStyle(d);
      return {etq: [...f.querySelectorAll('.acuse-etq')].map(e => e.innerText.trim().toLowerCase()),
              fondoFicha: cf.backgroundColor, fondoBoton: cd.backgroundColor,
              copiar: [...f.querySelectorAll('.btn-enlace')].map(b => getComputedStyle(b).backgroundColor)}; }""")
    afirma(fx['etq'] == ['número de registro', 'clave de consulta'], 'número de registro y clave van rotulados en una ficha (DEC-191): %s' % fx['etq'])
    afirma(fx['fondoFicha'] != fx['fondoBoton'] and all(c == 'rgba(0, 0, 0, 0)' for c in fx['copiar']),
           'la ficha no se parece al botón de descarga y «Copiar» es un enlace (DEC-162)')
    with pg.expect_download() as d:
        pg.click('text=Descargar acuse (PDF)')
    dl = d.value
    afirma(dl.suggested_filename.startswith('acuse-SEDEMA-') and dl.suggested_filename.endswith('.pdf'),
           'se descarga con el folio en el nombre: %s' % dl.suggested_filename)

    # ---- 2. El PDF es valido y dice lo que tiene que decir ----
    for esc in ('urbano', 'conservacion', 'sin_calle'):
        ruta = pdf_de(pg, esc)
        chk = subprocess.run(['qpdf', '--check', str(ruta)], capture_output=True, text=True)
        afirma(chk.returncode == 0, '%s: el PDF es válido (qpdf)' % esc)
        txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-layout', str(ruta), '-'], capture_output=True, text=True).stdout
        folio = pg.evaluate("() => val('folio')")
        afirma(folio in txt, '%s: lleva el folio %s' % (esc, folio))
        clave = pg.evaluate("() => val('clave_consulta')")
        afirma(clave and clave in txt and 'Clave de consulta' in txt and 'no puede reponerse' in txt,
               '%s: lleva la clave de consulta %s (DEC-151)' % (esc, clave))
        afirma('ACUSE DE RECEPCIÓN DE DENUNCIA AMBIENTAL' in txt and 'Presentada en línea · Recibida el' in txt, '%s: título y fecha de recepción, con acentos correctos' % esc)
        afirma('INFORMACIÓN PARA QUIEN DENUNCIA' in txt and '¿QUÉ SIGUE?' in txt, '%s: apartados en barra, como los formatos oficiales (DEC-175)' % esc)
        afirma('CROQUIS DE UBICACIÓN' in txt and 'Figura 1.' in txt and 'Ver en Google Maps' in txt and 'Ciudad de México' in txt,
               '%s: con punto, lleva croquis de ubicación con simbología y liga (DEC-175)' % esc)
        cruda = ruta.read_bytes().decode('latin-1')
        afirma('/URI (https://www.google.com/maps/search/?api=1&query=' in cruda and '/Subtype /Link' in cruda,
               '%s: «Ver en Google Maps» es un enlace activo en el PDF' % esc)
        # Hasta la Versión 30 el fundamento era un hueco visible; con P-01
        # resuelta se cita el Reglamento Interior, verificado (DEC-232). La
        # batería 37 compara el texto con la pantalla.
        afirma('[Art. __, fracc. __]' not in txt and 'Reglamento Interior del Poder Ejecutivo' in txt,
               '%s: el fundamento cita el Reglamento Interior, sin hueco' % esc)
        afirma('esté disponible' in txt, '%s: el PDF no da por hecha la consulta en línea' % esc)
        afirma('Página 1 de' in txt, '%s: numeración de páginas' % esc)
        afirma('Prototipo de validación interna' in txt and 'no tiene validez oficial' in txt, '%s: advierte que es un prototipo' % esc)
        bloques = pg.evaluate("() => datosDelAcuse().map(b => b.titulo)")
        faltan = [b for b in bloques if b.upper() not in txt]
        afirma(bloques and not faltan, '%s: trae los bloques de la revisión %s (faltan %s)' % (esc, bloques, faltan))
        afirma('Editar' not in txt, '%s: sin los botones de la pantalla' % esc)
        img = subprocess.run(['pdfimages', '-list', str(ruta)], capture_output=True, text=True).stdout
        afirma('jpeg' in img, '%s: incrusta el logotipo institucional' % esc)
        if esc == 'urbano':
            afirma('Estado de México' in txt and 'Nezahualcóyotl' in txt, 'urbano: el domicilio fuera de la Ciudad sale completo')
        if esc == 'conservacion':
            afirma('Denuncia anónima' in txt and 'resultado en el correo que dejaste' in txt,
                   'conservación: la anónima lo dice, y que el resultado se le notifica en el correo (DEC-233)')

    # ---- 2 bis. Sin punto no hay croquis, y se dice que la Secretaría ubicará el lugar ----
    sin = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('lat',''); guarda('lon',''); guarda('verificacion','si'); irA(6); enviar();
      return construyeAcusePdf().then(u => Array.from(u)); }""")
    ruta = SALIDA / 'acuse-sin-punto.pdf'; ruta.write_bytes(bytes(sin))
    afirma(subprocess.run(['qpdf', '--check', str(ruta)], capture_output=True, text=True).returncode == 0, 'sin punto: el PDF es válido')
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-layout', str(ruta), '-'], capture_output=True, text=True).stdout
    afirma('CROQUIS' not in txt and 'ubicará el lugar con la dirección' in txt, 'sin punto: no hay croquis y avisa que la Secretaría ubicará el lugar')

    # ---- 2 ter. El membrete: folio y clave en casillas a la derecha del logotipo ----
    ruta = pdf_de(pg, 'urbano')
    bb = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-bbox', '-f', '1', '-l', '1', str(ruta), '-'], capture_output=True, text=True).stdout
    import re
    pal = [(float(m.group(1)), float(m.group(2)), m.group(3)) for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^<]*)<', bb)]
    fol = [p for p in pal if p[2].startswith('SEDEMA/DEN/')]
    tit = [p for p in pal if p[2] == 'ACUSE']
    afirma(fol and tit and fol[0][0] > 306 and fol[0][1] < tit[0][1], 'el folio va arriba a la derecha, en el membrete, antes del título')

    # ---- 3. Un texto largo se reparte en varias paginas ----
    largo = pg.evaluate("""() => { cargaEscenario('urbano'); guarda('hechos', ('Humo denso y olor a solvente durante toda la tarde. ').repeat(90));
      guarda('verificacion','si'); irA(6); enviar(); return construyeAcusePdf().then(u => Array.from(u)); }""")
    ruta = SALIDA / 'acuse-largo.pdf'; ruta.write_bytes(bytes(largo))
    info = subprocess.run(['pdfinfo', str(ruta)], capture_output=True, text=True).stdout
    pags = int([l for l in info.splitlines() if l.startswith('Pages:')][0].split()[-1])
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(ruta), '-'], capture_output=True, text=True).stdout
    afirma(pags >= 2 and ('Página %d de %d' % (pags, pags)) in txt, 'una descripción larga pasa a otra página y numera «de %d»' % pags)

    afirma(err == [], 'sin errores propios en consola: %s' % err[:2])
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
