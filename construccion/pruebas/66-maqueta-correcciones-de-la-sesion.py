# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración 0.33: lo que se corrigió antes de la
   sesión con las áreas (DEC-284).

   1. Una búsqueda por folio que coincide con varias denuncias no abre ninguna:
      las lista, con tope, y cada una se abre desde ahí.
   2. Un paso que se regresó deja de contar en el tablero, y si se repite
      cuenta con su nueva fecha; los anteriores no se tocan.
   3. Un punto fuera de la Ciudad no se acepta al turnar, aunque caiga en el
      rectángulo que la contiene; el cruce es el del formulario.
   4. Género y edad: ninguna cifra oculta se obtiene restando ni conociendo la
      regla; con cualquier filtro no se muestran, tampoco en la descarga, y
      ningún paso del trámite las mueve.
   5. Un folio ajeno y uno que no existe dan el mismo mensaje, en todos los
      perfiles.
   6. A 320 px ningún expediente se sale de la pantalla."""
import csv, io, os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
PROTOTIPO = RAIZ / 'prototipo' / 'prototipo-denuncia-ambiental-sedema.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1280,'height':900}, accept_downloads=True).new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.goto(MAQUETA.as_uri() + '#/bandeja'); pg.wait_for_timeout(500)
    def ve(perfil, hash_):
        pg.evaluate("([p, h]) => { cambiaPerfil(p); location.hash = h; }", [perfil, hash_]); pg.wait_for_timeout(150)

    # ---- 1. Buscar por folio ----
    malos, vistos = [], {}
    for perfil in ('coordinacion_dgiva', 'directivos'):
        for q in ('2026', '2025', '0001', '000', '000101', '000101-9', 'SEDEMA/DEN/2026', 'sedema'):
            ve(perfil, '#/busqueda')
            pg.fill('#f-folio', q); pg.press('#f-folio', 'Enter'); pg.wait_for_timeout(100)
            r = pg.evaluate("""q => ({n: visibles().filter(d => ('/' + d.datos.folio).toLowerCase().includes('/' + q.toLowerCase())).length, hash: location.hash,
              aviso: (document.getElementById('aviso-folio') || {}).textContent, ligas: [...document.querySelectorAll('#lista-folio a')].map(a => a.textContent)})""", q)
            bien = (r['hash'].startswith('#/expediente/') if r['n'] == 1 else
                    r['hash'] == '#/busqueda' and str(r['n']) in r['aviso'] and len(r['ligas']) == min(r['n'], 10) and all('/' + q.lower() in '/' + x.lower() for x in r['ligas']))
            vistos[q] = r['n']
            if not bien: malos.append((perfil, q, r))
    afirma(not malos and vistos['2026'] > 10 and 1 < vistos['2025'] <= 10 and vistos['000101'] == 1, 'con varias coincidencias se listan y no se abre ninguna; con una, se abre: %s %s' % (vistos, malos[:1]))
    ve('directivos', '#/busqueda'); pg.fill('#f-folio', '2025'); pg.click('text=Abrir el expediente')
    folio = pg.inner_text('#lista-folio a >> nth=1'); pg.click('#lista-folio a >> nth=1'); pg.wait_for_timeout(150)
    afirma(folio in pg.inner_text('#pantalla h2'), 'y de la lista se abre la que se elige: %s' % folio)
    ve('directivos', '#/busqueda'); pg.fill('#f-folio', '2025'); pg.click('text=Abrir el expediente'); pg.fill('#f-folio', '999999'); pg.click('text=Abrir el expediente')
    afirma(pg.locator('#lista-folio a').count() == 0 and 'ninguna denuncia con ese folio' in pg.inner_text('#aviso-folio'), 'la lista anterior no se queda si la búsqueda siguiente no encuentra nada')

    # ---- 2. Un paso regresado no cuenta ----
    ve('coordinacion_dgcorenadr', '#/tablero')
    REMITIDAS = """() => { const s = [...document.querySelectorAll('.indicador')].find(x => x.querySelector('h4').textContent.startsWith('Remitidas'));
      return [+s.querySelector('dd').textContent, propias().filter(d => d.tramite.estado === 'remitida').length]; }"""
    antes = pg.evaluate(REMITIDAS)
    remitida = pg.evaluate("() => idDe(propias().find(d => d.tramite.estado === 'remitida'))")
    ve('coordinacion_dgcorenadr', '#/expediente/' + remitida)
    pg.evaluate("id => { document.getElementById('ac-regresar-motivo').value = 'Motivo de prueba'; ejecuta('regresar', id); }", remitida)
    ve('coordinacion_dgcorenadr', '#/tablero'); despues = pg.evaluate(REMITIDAS)
    afirma(antes[0] == antes[1] > 0 and despues == [antes[0] - 1] * 2, 'al regresar una remitida, el tablero la descuenta y coincide con la lista: %s y %s' % (antes, despues))
    r = pg.evaluate("""() => { const d = {tramite:{historial:[{estado:'recibida', fecha:'2026-01-01'}, {estado:'turnada', fecha:'2026-01-02'}, {estado:'remitida', fecha:'2026-01-03'},
      {estado:'turnada', fecha:'2026-01-04', regresa:true}]}}, a = [fechaDe(d, 'turnada'), fechaDe(d, 'remitida'), primeraValoracion(d)];
      d.tramite.historial.push({estado:'remitida', fecha:'2026-01-09'}); return a.concat(fechaDe(d, 'remitida'), primeraValoracion(d)); }""")
    afirma(r == ['2026-01-02', '', '', '2026-01-09', '2026-01-09'], 'el paso repetido cuenta con su nueva fecha, y el que no se regresó conserva la suya: %s' % r)

    # El returno sigue vigente cuando se regresa lo que vino después, aunque la
    # denuncia haya pasado dos veces por «en análisis» (revisión de la 0.33).
    r = pg.evaluate('''() => { const d = DENUNCIAS.find(x => idDe(x) === '2026-000116-7'), pon = (id, v) => { document.getElementById(id).value = v; };
      const cuenta = () => { cambiaPerfil('directivos'); const c = propias(); return [c.filter(x => fechaDe(x, 'returnada')).length, c.filter(primeraValoracion).length]; };
      const hace = (p, a, llena) => { cambiaPerfil(p); pintaExpediente(idDe(d)); if(llena) llena(); ejecuta(a, idDe(d)); };
      const elige = id => { const s = document.getElementById(id); s.value = s.options[1].value; };
      const antes = cuenta(), estados = [];
      hace('coordinacion_dgcorenadr', 'recibir'); hace('coordinacion_dgcorenadr', 'asignar', () => elige('ac-asignar-persona')); estados.push(d.tramite.estado);
      hace('atencion_dgcorenadr', 'admitir', () => document.querySelectorAll('[id^="ac-admitir-"]').forEach(e => { e.value = d.datos.materia; })); estados.push(d.tramite.estado);
      hace('coordinacion_dgcorenadr', 'regresar', () => pon('ac-regresar-motivo', 'Motivo de prueba')); estados.push(d.tramite.estado);
      return {antes, despues: cuenta(), estados}; }''')
    afirma(r['estados'] == ['en_analisis', 'admitida', 'en_analisis'] and r['antes'] == r['despues'] and r['antes'][0] > 0, 'regresar una admisión no borra el returno que la precedió: %s' % r)

    # ---- 3. El punto dentro de la Ciudad ----
    PUNTOS = {'19.4785, -99.2396': False, '19.3600, -99.3500': False, '19.6000, -99.2000': False, '10, 10': False, '19.43': False, 'aquí': False, '19.43, ': False,
              '19.4326, -99.1332': True, '19.2100, -98.9950': True, '19.3068, -99.3110': True}
    r = pg.evaluate("ps => ps.map(enLaCiudad)", list(PUNTOS))
    afirma(r == list(PUNTOS.values()), 'Naucalpan, Huixquilucan y lo que no es un punto se rechazan; el Centro, Milpa Alta y el Desierto de los Leones, no: %s' % r)
    formulario = nav.new_page(); formulario.goto(PROTOTIPO.as_uri()); formulario.wait_for_timeout(500)
    rejilla = [[19.05 + i * 0.0137, -99.36 + j * 0.0107] for i in range(40) for j in range(40)]
    a = pg.evaluate("ps => ps.map(p => enLaCiudad(p.join(', ')))", rejilla)
    b = formulario.evaluate("ps => ps.map(p => !consultaCapas(p[0], p[1]).fuera)", rejilla); formulario.close()
    afirma(a == b and 200 < sum(a) < 1400, 'en una rejilla de %d puntos la maqueta y el formulario deciden lo mismo: %d dentro' % (len(a), sum(a)))
    sin_punto = pg.evaluate("() => idDe(DENUNCIAS.find(d => d.tramite.estado === 'por_ubicar'))")
    ve('coordinacion_dgiva', '#/expediente/' + sin_punto)
    TURNA = """([id, p]) => { document.getElementById('ac-turnar-punto').value = p; document.getElementById('ac-turnar-area').value = 'DGIVA'; ejecuta('turnar', id);
      return [DENUNCIAS.find(d => idDe(d) === id).tramite.estado, (document.getElementById('er-ac-turnar-punto') || {}).textContent]; }"""
    r = pg.evaluate(TURNA, [sin_punto, '19.4785, -99.2396'])
    afirma(r[0] == 'por_ubicar' and 'dentro de la Ciudad' in r[1], 'con un punto en Naucalpan no se turna y se dice por qué: %s' % r)

    # ---- 4. Género y edad ----
    # Se arman todos los repartos posibles de hasta 20 personas en los cinco
    # renglones de género y en los seis de edad, y se agrupan por lo que se ve:
    # total y cifras a la vista. En cada grupo, un renglón oculto debe poder
    # valer más de una cosa; así ni restando ni conociendo la regla se sabe.
    for renglones in (5, 6):
        r = pg.evaluate("""renglones => { let repartos = 0, bajas = 0; const sabidos = [];
          for(let t = 1; t <= 20; t++){
            const grupos = {};
            const arma = (resto, faltan, v) => { if(faltan > 1){ for(let i = 0; i <= resto; i++) arma(resto - i, faltan - 1, v.concat(i)); return; }
              v = v.concat(resto); repartos++;
              const f = protege(v.map((n, i) => ({etq:'r' + i, n})), MINIMO_AGREGADO), k = f.map(x => x.oculta ? '?' : x.n).join();
              if(f.some(x => !x.oculta && x.n > 0 && x.n < MINIMO_AGREGADO)) bajas++;
              const g = grupos[k] = grupos[k] || v.map(() => new Set()); v.forEach((n, i) => g[i].add(n)); };
            arma(t, renglones, []);
            Object.keys(grupos).forEach(k => k.split(',').forEach((x, i) => { if(x === '?' && grupos[k][i].size < 2) sabidos.push(t + ':' + k); }));
          }
          return {repartos, bajas, n: sabidos.length, sabidos: sabidos.slice(0, 5)}; }""", renglones)
        afirma(r['bajas'] == 0 and r['n'] == 0 and r['repartos'] > 50000, 'en %d repartos de %d renglones, ninguna cifra menor a la vista ni oculta que se pueda deducir: %s' % (r['repartos'], renglones, r['sabidos']))
    def baja():
        # Sin cambiar de perfil: eso quita los filtros.
        pg.evaluate("() => { location.hash = '#/busqueda'; }"); pg.wait_for_timeout(150)
        with pg.expect_download() as d: pg.click('text=Descargar los indicadores (CSV)')
        return list(csv.reader(io.StringIO(pathlib.Path(d.value.path()).read_bytes().decode('utf-8-sig'))))
    def tarjetas():
        return pg.evaluate("""() => Object.fromEntries([...document.querySelectorAll('.indicador')].filter(s => ['Género', 'Rango de edad'].includes(s.querySelector('h4').textContent))
          .map(s => [s.querySelector('h4').textContent, [...s.querySelectorAll('tr')].map(t => [t.querySelector('th').textContent, t.querySelector('.num').textContent])]))""")
    ve('directivos', '#/tablero'); sin = tarjetas(); filas = baja()
    iguales = all([[f[2], f[3]] for f in filas if f[1] == t] == sin[t] for t in sin)
    ocultas = [x[0] for t in sin for x in sin[t] if x[1] == 'No se muestra']
    afirma(len(sin) == 2 and all(sin.values()) and iguales and len(ocultas) > 1, 'sin filtros se ven, y la descarga dice lo mismo: ocultas %s' % ocultas)
    # Ningún paso mueve esas cifras: si no, returnar una y retirar el envío
    # diría el dato de esa persona.
    r = pg.evaluate('''() => { const malos = []; let n = 0;
      const lee = () => PERFILES.filter(p => p.pantallas.includes('tablero')).map(p => { cambiaPerfil(p.id); const x = document.createElement('div'); x.innerHTML = grupoCanal(conjuntoTablero());
        return [...x.querySelectorAll('.indicador')].slice(-2).map(s => s.textContent).join(); }).join();
      const antes = lee(), guarda = DENUNCIAS.map(d => JSON.stringify(d.tramite));
      DENUNCIAS.forEach((d, i) => { const otra = otraArea(d.tramite.area_actual); d.tramite.area_actual = otra; n++; if(lee() !== antes) malos.push(idDe(d)); d.tramite = JSON.parse(guarda[i]); });
      return {n, malos, corte: /Corte del \\d+ \\w+ \\d{4}, \\d+ denuncias/.test(antes)}; }''')
    afirma(r['n'] == 40 and not r['malos'] and r['corte'], 'pasar cualquier denuncia a la otra área no mueve género ni edad en ningún perfil, y se dice la fecha del corte: %s' % r)
    ve('directivos', '#/tablero')
    opciones = pg.evaluate("() => [...document.querySelectorAll('#pantalla .filtros select')].map(s => [s.id, [...s.options].map(o => o.value).filter(v => v !== '*')])")
    malos = []
    for id_, valores in opciones:
        for v in valores:
            pg.select_option('#' + id_, v)
            if any(tarjetas().values()): malos.append((id_, v))
        pg.select_option('#' + id_, '*')
    afirma(not malos and len(opciones) == 6 and tarjetas() == sin, 'con cualquiera de los %d filtros no se ven, y al quitarlo regresan: %s' % (sum(len(v) for _, v in opciones), malos[:3]))
    pg.select_option('#f-alcaldia', 'Milpa Alta'); filas = [f for f in baja() if f[1] in ('Género', 'Rango de edad')]
    afirma([f[2] for f in filas] == ['Aviso', 'Aviso'] and all('sin filtros' in f[3] for f in filas), 'con filtros, la descarga trae solo el aviso: %s' % filas)
    pg.evaluate("() => { tablero.filtros = {}; }")

    # Se pinta sin cambiar la dirección: Safari admite cien cambios en diez segundos.
    # ---- 5. Folio ajeno y folio inexistente ----
    malos = pg.evaluate("""() => { const malos = [], lee = f => { pintaExpediente(f); return document.getElementById('pantalla').textContent.split(f).join('X'); };
      PERFILES.filter(p => p.pantallas.includes('expediente')).forEach(p => { cambiaPerfil(p.id); const nadie = lee('2026-999999-0'), v = visibles();
        DENUNCIAS.filter(d => !v.includes(d)).forEach(d => { if(lee(idDe(d)) !== nadie) malos.push(p.id + ' ' + idDe(d)); }); }); return malos; }""")
    afirma(malos == [], 'abrir una denuncia ajena dice lo mismo que un folio que no existe: %s' % malos[:3])
    afirma(err == [], 'sin errores en consola: %s' % err[:2])

    # ---- 6. A 320 px ----
    tel = nav.new_context(viewport={'width':320,'height':640}).new_page()
    tel.goto(MAQUETA.as_uri() + '#/bandeja'); tel.wait_for_timeout(400)
    r = tel.evaluate("""() => { const malos = []; let n = 0; PERFILES.filter(p => p.pantallas.includes('expediente')).forEach(p => { cambiaPerfil(p.id);
      visibles().forEach(d => { pintaExpediente(idDe(d)); document.querySelectorAll('#pantalla details').forEach(x => { if(!x.name) x.open = true; });
        n++; const x = document.documentElement.scrollWidth - document.documentElement.clientWidth; if(x > 0) malos.push([p.id, idDe(d), x]); }); }); return [n, malos]; }""")
    afirma(r[0] > 100 and r[1] == [], 'a 320 px ninguno de los %d expedientes se sale de la pantalla: %s' % (r[0], r[1][:3]))
    tel.evaluate("() => { cambiaPerfil('directivos'); location.hash = '#/busqueda'; }"); tel.wait_for_timeout(150)
    tel.fill('#f-folio', '2026'); tel.press('#f-folio', 'Enter'); tel.wait_for_timeout(100)
    afirma(tel.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth") <= 0, 'ni la lista de folios que coinciden')
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
