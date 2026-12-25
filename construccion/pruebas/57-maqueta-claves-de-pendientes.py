# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: claves de pendientes de la fase de
   pruebas (DEC-267).

   1. Las claves nacen ocultas; «Mostrar las claves de los
      pendientes», en el menú de pruebas (DEC-279), las enciende, y siguen así
      al recargar.
   2. Cada clave abre ese pendiente en el tablero «Control del proyecto»
      (#p-CLAVE), en otra pestaña.
   3. Cada clave existe en la documentación del proyecto, y cada entrada de la
      tabla CLAVES apunta a una pantalla, sección o lista que existe: no quedan
      claves sueltas ni entradas sin pieza.
   4. Las claves de cada pantalla, de cada sección del expediente y de cada
      lista de Inicio aparecen donde dice la tabla; sin errores en consola.
   5. Las marcadas «Resuelto» en el tablero (RESUELTAS) salen tachadas, con
      «resuelto» para lectores de pantalla y sin dejar de abrir el pendiente;
      cada una es una clave de la tabla."""
import os, pathlib, re, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
DOCS = RAIZ / 'documentacion'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')
TABLERO = 'https://claude.ai/artifact/8qU22KC6qoWEV67bBnH4jq#p-'
VISIBLES = "(sel) => [...document.querySelectorAll(sel + ' .claves-pend a')].filter(a => a.offsetParent).map(a => a.firstChild.nodeValue)"

documentacion = '\n'.join(p.read_text(encoding='utf-8') for p in DOCS.glob('*.md'))

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    ctx = nav.new_context(viewport={'width': 1440, 'height': 900})
    pg = ctx.new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.goto(MAQUETA.as_uri() + '#/expediente/2026-000101-9'); pg.wait_for_timeout(500)
    tabla = pg.evaluate("() => CLAVES")
    piezas = pg.evaluate("() => ({pantallas: PANTALLAS.map(p => p.id), listas: LISTAS_INICIO.map(l => l.nom), secciones: SECCIONES_EXP.length})")

    # ---- 1. Ocultas de inicio; el interruptor las enciende y se recuerda ----
    afirma(pg.evaluate(VISIBLES, '#pantalla') == [] and pg.evaluate("() => document.querySelectorAll('.claves-pend a').length") > 0,
           'las claves existen en el expediente pero nacen ocultas')
    pg.locator('[data-accion=menu]').click(); pg.locator('dialog summary').click(); pg.locator('[data-opcion=pendientes]').check()
    pg.locator('dialog [data-accion=cerrar]').click(); pg.wait_for_timeout(80)
    afirma(len(pg.evaluate(VISIBLES, '#pantalla')) > 0, 'la opción del menú de pruebas las enciende')
    pg.reload(); pg.wait_for_timeout(400)
    afirma(pg.evaluate("() => MenuPruebas.estado().opciones.pendientes === true") and len(pg.evaluate(VISIBLES, '#pantalla')) > 0, 'al recargar la maqueta siguen encendidas')

    # ---- 2. Enlace al pendiente en el tablero ----
    ligas = pg.evaluate("() => [...document.querySelectorAll('.claves-pend a')].map(a => [a.firstChild.nodeValue, a.getAttribute('href'), a.target, a.rel])")
    malas = [l for l in ligas if l[1] != TABLERO + l[0] or l[2] != '_blank' or 'noopener' not in l[3]]
    afirma(not malas, 'cada clave abre su pendiente en el tablero (#p-CLAVE), en otra pestaña: %s' % malas[:2])

    # ---- 3. Claves documentadas y entradas con pieza ----
    todas = sorted({c for grupo in tabla.values() for lista in grupo.values() for c in lista})
    sin_doc = [c for c in todas if not re.search(r'(?<![\w-])' + re.escape(c) + r'(?![\w-])', documentacion)]
    afirma(not sin_doc, 'las %d claves existen en la documentación del proyecto: %s' % (len(todas), sin_doc))
    sueltas = [k for k in tabla['pantalla'] if k not in piezas['pantallas']] + \
              [k for k in tabla['lista'] if k not in piezas['listas']] + \
              [k for k in tabla['seccion'] if not 1 <= int(k) <= piezas['secciones']]
    afirma(not sueltas, 'cada entrada de CLAVES tiene su pantalla, lista o sección: %s' % sueltas)

    # ---- 4. Cada clave, en su pieza ----
    malos = []
    for n, lista in tabla['seccion'].items():
        v = pg.evaluate(VISIBLES, '#exp-sec-' + n)
        if v != lista: malos.append(('sección ' + n, v, lista))
    v = pg.evaluate(VISIBLES, '.exp-encabezado')
    if v != tabla['pantalla'].get('expediente'): malos.append(('expediente', v))
    # Cada pantalla con el primer perfil que la ve.
    perfiles = pg.evaluate("() => PERFILES.map(p => p.id)")
    for idp, lista in tabla['pantalla'].items():
        if idp == 'expediente': continue
        vista = None
        for p in perfiles:
            pg.evaluate("(id) => { cambiaPerfil(id); location.hash = '#/x'; }", p)
            pg.evaluate("(r) => { location.hash = '#/' + r; }", idp); pg.wait_for_timeout(120)
            if pg.evaluate("() => location.hash") == '#/' + idp and pg.evaluate("(r) => document.querySelector('#pantalla h2').textContent === porId(PANTALLAS, r).nom", idp):
                vista = pg.evaluate(VISIBLES, '.encabezado-pagina'); break
        if vista != lista: malos.append((idp, vista, lista))
    for nom, lista in tabla['lista'].items():
        vista = None
        for p in perfiles:
            pg.evaluate("(id) => { cambiaPerfil(id); location.hash = '#/inicio'; }", p); pg.wait_for_timeout(120)
            r = pg.evaluate("""(nom) => { const s = [...document.querySelectorAll('.lista-inicio')].find(x => x.querySelector('h3').textContent.endsWith(' ' + nom));
              return s ? [...s.querySelectorAll('.claves-pend a')].map(a => a.firstChild.nodeValue) : null; }""", nom)
            if r is not None: vista = r; break
        if vista != lista: malos.append((nom, vista, lista))
    afirma(not malos, 'cada pantalla, sección del expediente y lista de Inicio muestra sus claves: %s' % malos[:2])

    # ---- 5. Resueltas, tachadas ----
    resueltas = pg.evaluate("() => RESUELTAS")
    afirma(all(c in todas for c in resueltas), 'cada clave resuelta es una clave de la tabla: %s' % [c for c in resueltas if c not in todas])
    pg.evaluate("() => { RESUELTAS = ['MA-13']; cambiaPerfil(PERFILES[0].id); location.hash = '#/expediente/2026-000101-9'; }"); pg.wait_for_timeout(200)
    r = pg.evaluate("""() => [...document.querySelectorAll('#exp-sec-2 .claves-pend a')].map(a => [a.firstChild.nodeValue, a.className, a.textContent,
      getComputedStyle(a).textDecorationLine, a.getAttribute('href')])""")
    hecha = [x for x in r if x[0] == 'MA-13']; otras = [x for x in r if x[0] != 'MA-13']
    afirma(len(hecha) == 1 and hecha[0][1] == 'resuelta' and hecha[0][2] == 'MA-13 (resuelto)' and hecha[0][3] == 'line-through'
           and hecha[0][4] == TABLERO + 'MA-13' and all(x[1] == '' and x[3] == 'none' for x in otras),
           'una clave resuelta sale tachada, dice «resuelto» a lectores de pantalla y sigue abriendo su pendiente; las demás no: %s' % r)
    afirma(not err, 'sin errores en consola: %s' % err[:2])
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
