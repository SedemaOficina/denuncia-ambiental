# -*- coding: utf-8 -*-
"""El formulario en Firefox y en WebKit, el motor de Safari (DEC-281).

   Hasta la «Versión 42» todo se había probado en Chromium. Aquí se recorre
   en los otros dos motores, con toques de teléfono y con clics de escritorio:
   1. Tocar una opción de las listas con búsqueda la elige: colonia del lugar,
      colonia del domicilio y autoridad señalada. En WebKit, con toque, la
      lista se quedaba abierta y no elegía nada. Con la lista abierta, Tab pasa
      al campo siguiente y no se pierde en ella.
   2. La fecha vacía muestra su marcador y, en Firefox, también el icono del
      calendario, que desaparecía.
   2 bis. Elegir un nombre largo en una lista no ensancha la página (N-01, DEC-283).
   3. Un caso completo llega al acuse y descarga el PDF, sin errores ni
      desplazamiento de lado.
   4. El PDF sigue disponible mientras Safari pregunta si se descarga.
   5. En Chromium, la barra de desplazamiento de la lista se puede arrastrar.

   No sustituye la prueba en un iPhone: WebKit de Playwright no trae el
   selector de fecha, el teclado ni la hoja de descarga del teléfono. Un motor
   que no esté instalado se omite con una nota:
   python -m playwright install firefox webkit"""
import io, os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
TMP  = AQUI / '_pagina64.html'
from PIL import Image
from playwright.sync_api import sync_playwright
TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
               RUTA.read_text(encoding='utf-8') + '</body></html>', encoding='utf-8')
fallos, notas, omitidos = [], [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

ANCHO = "() => document.documentElement.scrollWidth - innerWidth"
def oscuros(png, desde, hasta):
    """Puntos oscuros entre dos fracciones del ancho del campo, sin su borde."""
    im = Image.open(io.BytesIO(png)).convert('L'); w, h = im.size
    return sum(1 for v in im.crop((int(w*desde), 6, int(w*hasta), h-6)).tobytes() if v < 150)

with sync_playwright() as pw:
    for motor in ('firefox', 'webkit'):
        if not os.path.exists(getattr(pw, motor).executable_path):
            omitidos.append(motor); continue
        nav = getattr(pw, motor).launch()
        for nom, ctx in (('teléfono', dict(viewport={'width':390,'height':800}, has_touch=True)), ('escritorio', dict(viewport={'width':1280,'height':900}))):
            t = '%s, %s: ' % (motor, nom)
            pg = nav.new_context(accept_downloads=True, **ctx).new_page()
            err = []
            pg.on('pageerror', lambda e: err.append(str(e)))
            pg.goto(TMP.as_uri()); pg.wait_for_timeout(500)
            def toca(sel):
                c = pg.locator(sel).first
                c.tap() if nom == 'teléfono' else c.click()
                pg.wait_for_timeout(150)

            # ---- 1. Listas con búsqueda ----
            pg.evaluate("() => { guarda('materia','residuos'); guarda('tiene_direccion','si'); guarda('alcaldia_dir','Cuauhtémoc'); irA(2); }")
            toca('#f_colonia'); pg.locator('#f_colonia').press_sequentially('centro'); toca('#lista_colonia li')
            r = pg.evaluate("() => [val('colonia'), !!val('colonia_cve'), $('lista_colonia').hidden]")
            afirma(r == ['Centro I', True, True], t + 'elegir la colonia de la lista la guarda y cierra la lista: %s' % r)
            pg.locator('#f_colonia').fill('centro'); pg.keyboard.press('Tab'); pg.wait_for_timeout(150)
            r = pg.evaluate("() => [document.activeElement.id, $('lista_colonia').hidden]")
            afirma(r == ['f_cp', True], t + 'con la lista abierta, Tab pasa al código postal: %s' % r)
            pg.evaluate("() => { guarda('identificacion','nombre'); guarda('dom_alcaldia','Tlalpan'); irA(5); }")
            toca('#f_dom_colonia'); pg.locator('#f_dom_colonia').press_sequentially('la joya'); toca('#lista_dom_colonia li')
            r = pg.evaluate("() => [val('dom_colonia'), $('lista_dom_colonia').hidden]")
            afirma(r[0].startswith('La Joya') and r[1], t + 'y la del domicilio: %s' % r)
            pg.evaluate("() => { guarda('tipo_denunciado','gobierno'); guarda('autoridad_nivel','alcaldia'); irA(3); }")
            toca('#f_autoridad_denunciada'); toca('#lista_autoridad_denunciada li')
            r = pg.evaluate("() => [val('autoridad_denunciada'), $('lista_autoridad_denunciada').hidden]")
            afirma(bool(r[0]) and r[1], t + 'y la de la autoridad señalada: %s' % r)

            # ---- 2. Fecha vacía ----
            pg.evaluate("() => { guarda('conoce_fecha','si'); guarda('fecha_hecho',''); render(); }"); pg.wait_for_timeout(200)
            caja = pg.locator('.caja-fecha').first; caja.scroll_into_view_if_needed()
            afirma(pg.locator('.marcador-fecha').first.is_visible(), t + 'la fecha vacía muestra su marcador')
            pg.evaluate("() => { document.querySelector('.marcador-fecha').hidden = true; document.querySelector('.marcador-fecha').textContent = ''; }")
            foto = caja.screenshot()
            afirma(oscuros(foto, .03, .5) == 0, t + 'y el del navegador no se le encima')
            if motor == 'firefox':
                afirma(oscuros(foto, .8, .97) > 0, t + 'el icono del calendario se ve aunque la fecha esté vacía')

            # ---- 2 bis. La lista con un nombre largo no saca la página de la pantalla (N-01) ----
            pg.evaluate("() => { guarda('es_estab','si'); render(); }")
            sobran = pg.evaluate("(ancho) => { const s = $('f_tipo_estab'); return [...s.options].map((o, i) => { s.selectedIndex = i; return eval('('+ancho+')')(); }).reduce((a, b) => Math.max(a, b)); }", ANCHO)
            afirma(sobran <= 1, t + 'ningún tipo de establecimiento, elegido, ensancha la página (sobran %d px)' % sobran)

            # ---- 3. Caso completo ----
            for paso in range(2, 7):
                pg.evaluate("p => { if(p === 2) cargaEscenario('urbano'); irA(p); }", paso); pg.wait_for_timeout(200)
                sobra = pg.evaluate(ANCHO)
                afirma(sobra <= 1, t + 'el paso %d cabe a lo ancho (sobran %d px)' % (paso, sobra))
            toca('label[for="chkHumano"]'); toca('[data-clic="enviar"]')
            afirma(pg.evaluate('() => paso') == 7, t + 'un caso completo llega al acuse')

            # ---- 4. Descarga ----
            pg.evaluate("() => { window.vence = []; const f = window.setTimeout; window.setTimeout = (g, ms) => { if(String(g).includes('revokeObjectURL')) vence.push(ms); return f(g, ms); }; }")
            with pg.expect_download() as baja: toca('[data-clic="descargaAcuse"]')
            pdf = pathlib.Path(baja.value.path()).read_bytes()
            afirma(pdf[:5] == b'%PDF-' and baja.value.suggested_filename.endswith('.pdf'), t + 'y descarga el PDF: %s' % baja.value.suggested_filename)
            pg.wait_for_timeout(200)
            r = pg.evaluate('() => vence'); afirma(r and min(r) >= 40000, t + 'que sigue disponible al menos 40 segundos: %s' % r)
            afirma(err == [], t + 'sin errores: %s' % err[:2])
        nav.close()

    # ---- 5. Barra de desplazamiento de la lista, con ratón ----
    # Solo en Chromium y con sus barras a la vista: Playwright las esconde, y en
    # los otros dos motores salen superpuestas.
    nav = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'), ignore_default_args=['--hide-scrollbars'])
    pg = nav.new_context(viewport={'width':1280,'height':900}).new_page()
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(500)
    pg.evaluate("() => { guarda('materia','residuos'); guarda('tiene_direccion','si'); guarda('alcaldia_dir','Cuauhtémoc'); irA(2); }")
    pg.locator('#f_colonia').click(); pg.locator('#f_colonia').press_sequentially('san'); pg.wait_for_timeout(150)
    c = pg.locator('#lista_colonia').bounding_box(); x, y = c['x'] + c['width'] - 6, c['y'] + 20
    pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move(x, y + 45, steps=5); pg.wait_for_timeout(150)
    r = pg.evaluate("() => [$('lista_colonia').hidden, $('lista_colonia').scrollTop, document.activeElement.id]"); pg.mouse.up()
    afirma(r[0] is False and r[1] > 0 and r[2] == 'f_colonia', 'chromium, escritorio: arrastrar la barra de la lista la mueve sin cerrarla: %s' % r)
    nav.close()
TMP.unlink()
print('\n'.join(notas + ['NOTA  %s no está instalado: se omite' % m for m in omitidos] + fallos)); sys.exit(1 if fallos else 0)
