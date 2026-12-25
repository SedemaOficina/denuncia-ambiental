# -*- coding: utf-8 -*-
"""La barra de pasos con el estilo del SIGO (DEC-280).

   1. Cada paso dice si está hecho, en curso o pendiente, con palabra, icono
      y color, y el nombre del botón dice lo mismo que se ve.
   2. Quien regresa sigue viendo hechos los pasos que ya completó; el que
      quedó incompleto por un cambio posterior vuelve a «Pendiente».
   3. Empezar otra vez deja todo pendiente.
   4. A 320, 390, 768 y 1280 px la barra no se desborda; en teléfono, el
      título del paso sale abajo, como antes.
   5. El aviso de privacidad no se desplaza de lado en teléfonos angostos."""
import os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina63.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
               RUTA.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
EXTERNO = ('ERR_TUNNEL_CONNECTION_FAILED','net::ERR_','Failed to load resource')
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

ESTADOS = "() => [...document.querySelectorAll('.pasos-estado')].map(e => e.textContent)"
H, C, P = 'Hecho', 'En curso', 'Pendiente'
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1280,'height':900}).new_page()
    err = []
    pg.on('console', lambda m: err.append(m.text) if m.type=='error' and not any(x in m.text for x in EXTERNO) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: '+str(e)))
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(700)

    # ---- 1. Estado con palabra, icono y color ----
    pg.evaluate("() => { cargaEscenario('urbano'); cfg.validar = true; irA(3); }"); pg.wait_for_timeout(300)
    alcanzado = pg.evaluate("() => pasoAlcanzado")
    pg.evaluate("() => { pasoAlcanzado = 0; irA(3); }")
    r = pg.evaluate("""() => [...document.querySelectorAll('#progreso .pasos-btn')].map(b => {
      const c = getComputedStyle(b.querySelector('.pasos-bolita')), v = 'rgb(27, 107, 67)';
      return {est: b.querySelector('.pasos-estado').textContent, nombre: b.getAttribute('aria-label'), relleno: c.backgroundColor === v,
        anillo: c.backgroundImage.includes('conic'), palomita: getComputedStyle(b.querySelector('.pasos-hecho')).display !== 'none',
        linea: getComputedStyle(b.parentElement, '::before').backgroundColor === v}; })""")
    afirma([x['est'] for x in r] == [H, H, C, P, P, P], 'los seis pasos dicen su estado: %s' % [x['est'] for x in r])
    afirma([x['relleno'] and x['palomita'] for x in r] == [True, True, False, False, False, False], 'solo lo hecho lleva círculo verde y palomita')
    afirma([x['anillo'] for x in r] == [False, False, True, False, False, False], 'solo el paso en curso lleva anillo')
    afirma([x['linea'] for x in r] == [False, True, True, False, False, False], 'la línea verde llega hasta el paso en curso')
    afirma(all(x['nombre'].endswith(', ' + x['est']) and x['nombre'].startswith('Paso %d de 6: ' % (i + 1)) for i, x in enumerate(r)), 'el nombre de cada botón dice su paso y su estado')

    # ---- 2. Regresar no borra lo hecho; lo incompleto vuelve a pendiente ----
    pg.evaluate("() => { irA(5); irA(2); }")
    e = pg.evaluate(ESTADOS)
    afirma(alcanzado >= 3 and e == [H, C, H, H, P, P], 'al regresar al paso 2 siguen hechos el 1, el 3 y el 4: %s' % e)
    pg.evaluate("() => { guarda('hechos', ''); irA(1); }")
    e = pg.evaluate(ESTADOS)
    afirma(e == [C, H, P, H, P, P], 'el paso 3 sin la descripción vuelve a «Pendiente»: %s' % e)
    pg.evaluate("() => { guarda('fuera', 'si'); irA(1); }")
    e = pg.evaluate(ESTADOS)
    afirma(e[1] == P, 'el paso 2 con el punto fuera de la Ciudad no se da por hecho: %s' % e)

    # ---- 3. Empezar otra vez ----
    pg.evaluate("() => { irA(0); irA(1); }")
    e = pg.evaluate(ESTADOS)
    afirma(e == [C, P, P, P, P, P], 'desde la portada, todo vuelve a quedar pendiente: %s' % e)

    # ---- 3 bis. Retomar el avance y regresar del límite de envíos ----
    pg.evaluate("() => { cargaEscenario('urbano'); irA(6); irA(2); paso = 0; render(); retomaBorrador(); }")
    e = pg.evaluate(ESTADOS)
    afirma(e[:4] == [H, C, H, H] and e[5] == P, 'al retomar el avance siguen hechos los pasos completos: %s' % e)
    pg.evaluate("() => { cargaEscenario('urbano'); irA(8); irA(5); }")
    e = pg.evaluate(ESTADOS)
    afirma(e[5] == P, 'tras el límite de envíos, la revisión no se da por hecha: %s' % e)

    # ---- 4. Anchos ----
    for ancho in (320, 390, 768, 1280):
        pg.set_viewport_size({'width': ancho, 'height': 800})
        pg.evaluate("() => { cargaEscenario('urbano'); irA(4); }"); pg.wait_for_timeout(200)
        m = pg.evaluate("""() => { const n = document.querySelector('#progreso').getBoundingClientRect(), b = [...document.querySelectorAll('.pasos-bolita')].map(x => x.getBoundingClientRect());
          return {desborde: document.documentElement.scrollWidth > innerWidth, dentro: b.every(x => x.left >= 0 && x.right <= innerWidth), encima: b.some((x, i) => i && x.left < b[i-1].right + 4),
            abajo: getComputedStyle(document.querySelector('#pasoTxt')).display !== 'none'}; }""")
        afirma(not m['desborde'] and m['dentro'] and not m['encima'] and m['abajo'] == (ancho < 760), 'a %d px la barra cabe y sus círculos no se tocan: %s' % (ancho, m))
    # ---- 5. Aviso de privacidad ----
    for ancho in (320, 340, 360, 390):
        pg.set_viewport_size({'width': ancho, 'height': 700})
        sobra = pg.evaluate("() => { abrePrivacidad(); const m = $('modalPriv'), s = m.scrollWidth - m.clientWidth; m.close(); return s; }")
        afirma(sobra <= 0, 'a %d px el aviso de privacidad cabe a lo ancho (sobran %d px)' % (ancho, sobra))
    afirma(err == [], 'sin errores en consola: %s' % err[:2])
    nav.close()
TMP.unlink()
print('\n'.join(notas + fallos)); sys.exit(1 if fallos else 0)
