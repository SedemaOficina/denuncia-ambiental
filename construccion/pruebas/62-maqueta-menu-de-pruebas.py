# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: el menú de pruebas del estándar del
   SIA en lugar de la barra «Ver como» (DEC-279).

   1. El menú es la copia fijada de construccion/terceros/, sin tocar; la
      versión en pantalla es la del documento 22 y la configuración no tiene
      problemas, según la comprobación del propio estándar.
   2. Se pasa por todas las paradas de todos los recorridos con «Siguiente», en
      computadora y en teléfono: cada una abre con su persona y su pantalla,
      con contenido, sin salirse a lo ancho y sin errores en consola.
   3. Cada caso muestra lo que promete: el paso que dice, disponible.
      También si en cada parada se hace el paso antes de «Siguiente», aunque
      dos casos compartan denuncia; y lo hecho se conserva mientras el paso
      del caso todavía se pueda hacer.
   4. El foco se queda en «Siguiente»; al moverse con el menú del sistema, la
      barra sigue a la persona, y también si cierra sesión.
   5. La barra no tapa nada: la barra lateral y el encabezado del expediente
      quedan debajo de ella.
   6. «Empezar de cero» regresa las denuncias; recargar conserva a la persona, y
      una liga abre su pantalla.
   7. Sin los bloques de prueba la página funciona completa, y con la versión 1
      el menú no aparece. Al imprimir no sale."""
import hashlib, os, pathlib, re, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
OTRA = AQUI / '_pagina62.html'
MENU = RAIZ / 'construccion' / 'terceros' / 'menu-de-pruebas-1.3' / 'menu-de-pruebas.js'
DOC22 = RAIZ / 'documentacion' / '22-bosquejo-modulo-de-administracion.md'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')
fuente = MAQUETA.read_text(encoding='utf-8')
# El paso que promete cada caso, como se llama en ACCIONES; None: solo consulta o lista.
PASO = {'nueva': ['turnar'], 'sin_punto': ['turnar'], 'capturada': ['nota', 'ficha'], 'por_recibir': ['recibir', 'devolver'], 'enviada': ['retirar'],
        'papeleta': None, 'conocimiento': ['enterar', 'mensaje'], 'por_decidir': ['decidir'], 'por_asignar': ['asignar'], 'vencida': ['admitir'],
        'admitida': ['programar'], 'visitada': ['iniciar'], 'procedimiento': ['resolver'], 'rebotada': ['notificar', 'sin_notificar'],
        'notificada': ['concluir'], 'lista_vacia': None, 'lista_vencidas': None,
        'unidad': None, 'codigo_listo': None, 'codigo_vencido': None, 'bloqueada': None}

def pagina(nav, ancho=1440, alto=900, html=None):
    pg = nav.new_context(viewport={'width': ancho, 'height': alto}).new_page()
    pg.err = []
    pg.on('console', lambda x: pg.err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: pg.err.append('pageerror: ' + str(e)))
    # Otra versión de la página se abre desde su propio archivo: Firefox no deja interceptar los locales.
    if html: OTRA.write_text(html, encoding='utf-8')
    pg.goto((OTRA if html else MAQUETA).as_uri()); pg.wait_for_timeout(400)
    return pg
def pulsa(pg, accion): pg.locator('[data-accion=%s]' % accion).click(); pg.wait_for_timeout(60)
def menu(pg, *pasos):
    pulsa(pg, 'menu')
    for t in pasos: pg.locator('dialog').get_by_role('button', name=t).first.click()
    pg.wait_for_timeout(80)
def estado(pg): return pg.evaluate("() => MenuPruebas.estado()")

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)

    # ---- 1. La copia, la versión y la configuración ----
    dentro = re.search(r'<script data-tercero="menu-de-pruebas-1\.3">\n(.*?)\n</script>', fuente, re.S)
    afirma(dentro and dentro.group(1) == MENU.read_text(encoding='utf-8').strip(), 'el menú incrustado es la copia fijada, sin cambios')
    version = re.search(r'name="sia-version" content="([\d.]+)"', fuente).group(1)
    afirma(re.search(r'[Vv]ersión:?\*{0,2}\s*' + re.escape(version) + r'(?!\d)', DOC22.read_text(encoding='utf-8')), 'la versión en pantalla, %s, es la del documento 22' % version)
    pg = pagina(nav)
    afirma(pg.locator('.version').inner_text() == 'Versión de prueba ' + version, 'la barra dice la versión')
    afirma('Ver como' not in fuente and 'franja-maqueta' not in fuente, 'no quedan restos de la barra anterior')

    # ---- 2. Todas las paradas ----
    recorridos = pg.evaluate("() => MenuPruebas.recorridos()")
    esperadas = pg.evaluate("() => { const s = new Set(); PERFILES.forEach(p => p.pantallas.forEach(x => s.add(p.rol + ':' + x))); return s.size; }")
    afirma([r['clave'] for r in recorridos] == ['pantallas', 'casos', 'completo', 'entre_areas'] and len(recorridos[0]['paradas']) == esperadas + 7,
           'se recorren las %d pantallas de los perfiles, más Ayuda, Reportar un problema, Mi perfil y las cuatro sin sesión' % esperadas)
    for equipo, w, h in (('computadora', 1440, 900), ('teléfono', 360, 740)):
        p = pagina(nav, w, h); malas = []; n = 0
        for i, r in enumerate(recorridos):
            for j, x in enumerate(r['paradas']):
                if j: pulsa(p, 'siguiente')
                else:
                    menu(p, re.compile('^Elegir qué recorrer')); p.locator('dialog .lista .opcion').nth(i).click(); p.wait_for_timeout(60)
                e = p.evaluate("""() => ({...MenuPruebas.estado(), sobra: document.documentElement.scrollWidth - innerWidth, texto: document.getElementById('pantalla').innerText.trim().length,
                  falta: !!({expediente: '.exp-encabezado', papeleta: '.papeleta'})[location.hash.split('/')[1]] && !document.querySelector(({expediente: '.exp-encabezado', papeleta: '.papeleta'})[location.hash.split('/')[1]]),
                  real: [SESION.autenticada ? perfil.id : 'sin_sesion', paradaDe((location.hash.match(/^#\\/([a-z_]+)/) || [])[1])]})""")
                n += 1
                if (e['persona'], e['pantalla']) != (x['persona'], x['pantalla']) or e['real'] != [x['persona'], x['pantalla']] or e['texto'] < 40 or e['falta'] or e['sobra'] > 0: malas.append((x['nombre'], e))
        afirma(not malas and not p.err, '%s: las %d paradas abren con su persona, con contenido, sin salirse a lo ancho ni errores: %s %s' % (equipo, n, malas[:2], p.err[:2]))

    # ---- 3. Cada caso cumple lo que promete ----
    casos = recorridos[1]['paradas']
    afirma([c['caso'] for c in casos] == list(PASO) and all(c['prueba'] and c['debe'] for c in casos), 'los %d casos dicen qué probar y qué debe pasar' % len(casos))
    menu(pg, re.compile('^Elegir qué recorrer'), re.compile('^Todos los casos'))
    malos = []
    for i, c in enumerate(casos):
        if i: pulsa(pg, 'siguiente')
        if PASO[c['caso']]:
            hay = pg.evaluate("() => accionesDe(DENUNCIAS.find(d => location.hash.endsWith(idDe(d)))).map(a => a.id)")
            if [x for x in PASO[c['caso']] if x not in hay] or (c['caso'] == 'capturada' and hay != PASO['capturada']): malos.append((c['caso'], hay))
        elif c['caso'] == 'papeleta' and not pg.locator('.papeleta').count(): malos.append(c['caso'])
        elif c['caso'] == 'lista_vacia' and 'Nada en esta lista.' not in pg.inner_text('#pantalla'): malos.append(c['caso'])
        elif c['caso'] == 'lista_vencidas' and not pg.evaluate("() => { const f = deLaParte('Pendientes').filter(d => faltan(d) < 0); return f.length > 1; }"): malos.append(c['caso'])
        elif c['caso'] == 'unidad' and not pg.evaluate("() => { const f = [...document.querySelectorAll('.tabla-bandeja tbody .folio')].map(a => DENUNCIAS.find(d => a.href.endsWith(idDe(d)))); return f.length > 1 && f.every(d => asignadaA(d).area === 'DGIVA-07'); }"): malos.append(c['caso'])
        elif c['caso'] in ('codigo_listo', 'codigo_vencido') and pg.evaluate("() => { document.getElementById('x-codigo').value = document.querySelector('.correo-codigo').textContent; creaContrasena(); return location.hash; }") != ('#/entrar' if c['caso'] == 'codigo_listo' else '#/codigo'): malos.append(c['caso'])
        elif c['caso'] == 'bloqueada' and pg.evaluate("() => { entra(); return /5 intentos/.test(document.getElementById('er-x-correo').textContent) && !pideCodigo('coordinacion.dgiva@ejemplo.local'); }") is not True: malos.append(c['caso'])
    afirma(not malos, 'en cada caso está el paso que dice «Qué probar»: %s' % malos)
    e = pg.evaluate("""() => { const f = id => DENUNCIAS.find(d => idDe(d) === id); perfil = porId(PERFILES, 'coordinacion_dgiva');
      return [plazoDe(f('2026-000119-1')).vencido, f('2026-000130-8').tramite.notificacion.resultado, f('2026-000130-8').datos.identificacion, soloConsulta(f('2026-000116-7')), porContestar(f('2026-000117-5')), !f('2026-000104-3').datos.lat]; }""")
    afirma(e == [True, 'rebotado', 'anonima', True, True, True], 'y las denuncias son como dice el nombre del caso: %s' % e)

    # Haciendo cada paso antes de seguir, dos vueltas: ninguna parada se queda sin lo suyo.
    HACE = """(paso) => { const d = DENUNCIAS.find(d => location.hash.endsWith(idDe(d))), a = d && accionesDe(d).find(a => a.id === paso), n = d && d.tramite.historial.length;
      if(!a) return 'no está «' + paso + '»';
      (a.campos ? a.campos(d) : []).forEach(c => { const x = document.getElementById('ac-' + a.id + '-' + c.id);
        x.value = x.tagName === 'SELECT' ? [...x.options].map(o => o.value).filter(Boolean).pop() : c.tipo === 'date' ? HOY.slice(0, 10) : c.tipo === 'punto' ? '19.4314, -99.1308' : 'Texto de prueba'; });
      ejecuta(a.id, idDe(d)); return d.tramite.historial.length > n ? '' : '«' + paso + '» no se pudo hacer'; }"""
    malos = []
    for r in recorridos[1:]:
        menu(pg, re.compile('^Elegir qué recorrer'), re.compile('^' + r['nombre']))
        for vuelta in (0, 1):
            for c in r['paradas']:
                # En la segunda vuelta se hace el otro paso que ofrece el caso, si lo hay.
                pasos = [x for x in PASO[c['caso']] or [] if x != 'ficha']
                if c['caso'] == 'papeleta' and not pg.locator('.papeleta').count(): malos.append((r['clave'], vuelta, 'papeleta'))
                if pasos:
                    mal = pg.evaluate(HACE, pasos[-1 if vuelta else 0])
                    if mal: malos.append((r['clave'], vuelta, c['caso'], mal))
                pulsa(pg, 'siguiente')
    afirma(not malos and not pg.err, 'haciendo el paso de cada parada, las siguientes siguen listas: %s %s' % (malos[:4], pg.err[:2]))
    menu(pg, re.compile('^Ir a un caso'), re.compile('^Nueva, sin turnar'))
    antes = pg.evaluate(HACE, 'nota'); pulsa(pg, 'siguiente'); pulsa(pg, 'anterior')
    afirma(not antes and 'Texto de prueba' in pg.inner_text('#pantalla'), 'lo que se anotó en una denuncia se conserva si el paso del caso todavía se puede hacer: %s' % antes)

    # ---- 4. Foco y seguimiento ----
    pg = pagina(nav); pulsa(pg, 'siguiente')
    foco = pg.evaluate("() => { const a = document.activeElement; return a.shadowRoot ? a.shadowRoot.activeElement.dataset.accion : a.tagName; }")
    afirma(foco == 'siguiente', 'el foco se queda en «Siguiente»: %s' % foco)
    menu(pg, re.compile('^Entrar como otra'), re.compile('DGCORENADR.*'))
    pg.evaluate("() => { location.hash = '#/tablero'; }"); pg.wait_for_timeout(120)
    e = estado(pg)
    afirma(e['persona'] == 'coordinacion_dgcorenadr' and e['pantalla'] == 'coordinacion:tablero' and 'Tablero' in pg.locator('.donde select').evaluate("s => s.selectedOptions[0].text"),
           'al moverse con el menú del sistema la barra dice dónde está: %s' % e)
    pg.locator('.sb [data-accion=salir]').click(); pg.wait_for_timeout(80)
    afirma(estado(pg)['persona'] == 'sin_sesion', 'al cerrar sesión la barra dice «Sin sesión»')
    pg.locator('.sb [data-accion=entrar]').click(); pg.locator('.tarjeta-acceso [type=submit]').click(); pg.wait_for_timeout(80)
    afirma(estado(pg)['persona'] == 'coordinacion_dgcorenadr', 'y al volver a entrar, la persona de antes')
    pg.go_back(); pg.wait_for_timeout(120)
    afirma(not pg.err and pg.locator('#pantalla h2').count() > 0, '«Atrás» del navegador sigue funcionando: %s' % pg.err[:2])

    # ---- 5. La barra no tapa nada ----
    menu(pg, re.compile('^Ir a un caso'), re.compile('^Con el plazo vencido'))
    pg.evaluate("() => irASeccion(4)"); pg.wait_for_timeout(200)
    g = pg.evaluate("""() => { const c = s => document.querySelector(s).getBoundingClientRect(), b = document.querySelector('[data-menu-de-pruebas]').shadowRoot.querySelector('.barra').getBoundingClientRect().bottom;
      return {barra: b, sb: c('.sb').top, pie: c('.sb').bottom - innerHeight, enc: c('.exp-encabezado').top, fin: c('.exp-encabezado').bottom, sec: c('#exp-sec-4 h3').top}; }""")
    afirma(abs(g['sb'] - g['barra']) <= 1 and abs(g['pie']) <= 1 and abs(g['enc'] - g['barra']) <= 1 and g['sec'] >= g['fin'],
           'la barra lateral, el encabezado del expediente y la sección quedan debajo de la barra: %s' % g)

    # ---- 6. De cero, recargar y ligas ----
    menu(pg, re.compile('^Ir a un caso'), re.compile('^Compartida, con un mensaje'))
    pg.evaluate("() => { ejecuta('enterar', '2026-000117-5'); }")
    pg.reload(); pg.wait_for_timeout(400)
    e = estado(pg)
    afirma(e['persona'] == 'coordinacion_dgiva' and '2026-000117-5' in pg.url, 'al recargar sigue la misma persona y la misma denuncia: %s' % e)
    pg.evaluate("() => { ejecuta('enterar', '2026-000117-5'); }")
    pulsa(pg, 'menu'); pg.locator('dialog summary').click(); pg.locator('dialog [data-accion=reiniciar]').click()
    dice = pg.locator('dialog .cuerpo').inner_text(); pg.locator('[data-accion=reiniciar-si]').click(); pg.wait_for_timeout(900)
    r = pg.evaluate("() => [MenuPruebas.estado().pantalla, !!vistaPendiente(DENUNCIAS.find(d => idDe(d) === '2026-000117-5')), bitacora.length]")
    afirma('40 denuncias' in dice and r[:2] == ['coordinacion:inicio', True] and not pg.err, '«Empezar de cero» dice qué se borra y regresa las denuncias: %s %s' % (r, pg.err[:2]))
    liga = nav.new_context().new_page(); liga.goto(MAQUETA.as_uri() + '#/pendientes/vencidas'); liga.wait_for_timeout(400)
    afirma(estado(liga)['pantalla'] == 'coordinacion:pendientes' and 'Vencidas' in liga.inner_text('.titulo-resultados'), 'una liga abre su pantalla y la barra lo dice')
    # Con el visor de evidencia abierto la barra se sigue usando y al avanzar se cierra.
    menu(pg, re.compile('^Ir a un caso'), re.compile('^Nueva, sin turnar'))
    pg.evaluate("() => abreArchivo('2026-000101-9', 0)"); pg.wait_for_timeout(150)
    abierto = pg.evaluate("() => document.getElementById('visor').open"); pulsa(pg, 'siguiente'); pg.wait_for_timeout(150)
    afirma(abierto and not pg.locator('dialog.visor[open]').count() and estado(pg)['caso'] == 'sin_punto', 'con una foto abierta, «Siguiente» se puede usar y la cierra')

    # ---- 7. Sin el menú ----
    sin = fuente[:fuente.index('<!-- SOLO PRUEBAS')] + '</body></html>'
    p = pagina(nav, html=sin); p.evaluate("() => { location.hash = '#/expediente/2026-000101-9'; }"); p.wait_for_timeout(120)
    afirma(not p.err and 'Expediente' in p.inner_text('#pantalla') and p.evaluate("() => !window.MenuPruebas && document.querySelector('.sb').getBoundingClientRect().top === 0"),
           'sin los bloques de prueba la página funciona completa: %s' % p.err[:2])
    p = pagina(nav, html=fuente.replace('name="sia-version" content="' + version, 'name="sia-version" content="1.0'))
    afirma(not p.err and not p.locator('[data-menu-de-pruebas]').count() and p.locator('#pantalla h2').count() == 1, 'con la versión 1 el menú no aparece: %s' % p.err[:2])
    pg.emulate_media(media='print')
    afirma(pg.evaluate("() => ['[data-menu-de-pruebas]', '[data-menu-de-pruebas-nota]'].every(s => [...document.querySelector(s).shadowRoot.querySelectorAll('.barra,.nota')].every(x => getComputedStyle(x).display === 'none')) && getComputedStyle(document.querySelector('.entorno-pruebas')).display === 'none'"),
           'al imprimir no sale ni el menú ni el aviso')
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
