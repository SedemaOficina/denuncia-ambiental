# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: resumen de la mañana, entrar y
   recuperar el acceso, reportar un problema y el tablero por unidad (DEC-282).

   1. Resumen: las cifras son las de «Pendientes» en cada perfil que lo recibe;
      no lleva datos de quien denuncia ni de la persona señalada; tope de 20;
      sin pendientes o en día inhábil no sale.
   2. Acceso: dice lo mismo exista o no la cuenta; el código es de un uso, el
      nuevo anula al anterior y vence; cinco intentos fallidos detienen la
      entrada y crear la contraseña la abre; quien fue invitado activa su
      cuenta; ninguna contraseña se puede escribir.
   3. Reportes: tres preguntas, con los folios de lo último que se abrió; la
      bandeja pone primero a quien no puede seguir; la respuesta llega a Ayuda.
   4. Por unidad: cada denuncia abierta del área cuenta en un solo renglón; la
      coordinación ve solo su dirección general.
   5. Al volver una denuncia a su estado de ejemplo se van los avisos de lo
      que ya no pasó. Sin errores, sin red y sin desplazamiento a 360 px; los
      controles miden 44 px."""
import os, pathlib, sys
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
MAQUETA = AQUI.parent.parent / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    def pagina(ancho=1440):
        pg = nav.new_context(viewport={'width': ancho, 'height': 900}).new_page(); pg.err, pg.red = [], []
        pg.on('console', lambda x: pg.err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
        pg.on('pageerror', lambda e: pg.err.append('pageerror: ' + str(e)))
        pg.on('request', lambda q: pg.red.append(q.url) if q.url.startswith('http') and not q.url.startswith(TIPOGRAFIAS) else None)
        pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(400)
        return pg
    def ve(pg, perfil, ruta):
        pg.evaluate("([p, r]) => { SESION.autenticada = p !== ''; history.replaceState(null, '', '#/' + r); cambiaPerfil(p || perfil.id); }", [perfil, ruta]); pg.wait_for_timeout(60)
    pg = pagina()

    # ---- 1. Resumen ----
    malos = []
    for p in pg.evaluate("() => PERFILES.filter(p => p.pantallas.includes('pendientes')).map(p => p.id)"):
        ve(pg, p, 'resumen')
        r = pg.evaluate("""() => { const t = deLaParte('Pendientes'), txt = document.querySelector('.correo').innerText.toLowerCase();
          const datos = t.flatMap(d => ['nombre', 'apellido_paterno', 'correo', 'telefono', 'calle', 'resp_nombre', 'empresa', 'nombre_responsable', 'hechos', 'descripcion'].map(k => d.datos[k])).filter(x => x && String(x).length > 4);
          return {cifras: [...document.querySelectorAll('.correo-cifras strong')].map(x => +x.textContent), esperadas: [t.length, vencidasEn(t), t.filter(d => faltan(d) >= 0 && faltan(d) <= AVISO_VENCE).length],
            renglones: document.querySelectorAll('.correo-lista li').length, total: Math.min(20, t.length), fuga: datos.filter(x => txt.replace(cuentaActiva().correo, '').includes(String(x).toLowerCase())),
            tope: txt.includes('20 más urgentes'), para: txt.includes(cuentaActiva().correo)}; }""")
        if r['cifras'] != r['esperadas'] or r['renglones'] != r['total'] or r['fuga'] or not r['para'] or r['tope'] != (r['esperadas'][0] > 20): malos.append((p, r))
    afirma(not malos, 'en cada perfil el resumen trae las cifras de «Pendientes», hasta 20 renglones y ningún dato personal: %s' % malos[:1])
    r = pg.evaluate("""() => { perfil = porId(PERFILES, 'directivos'); const d = DENUNCIAS.find(d => d.tramite.por_resolver); d.tramite.por_resolver = false; pintaResumen(); const a = document.getElementById('pantalla').innerText;
      d.tramite.por_resolver = true; cambiosCalendario.push({fecha: HOY.slice(0, 10), habil: false}); pintaResumen(); const b = document.getElementById('pantalla').innerText; cambiosCalendario.pop(); return [a, b]; }""")
    afirma('no tiene pendientes' in r[0] and 'Hoy es inhábil' in r[1], 'sin pendientes o en día inhábil, el correo no sale')
    ve(pg, 'coordinacion_dgiva', 'pendientes'); pg.click('.conteo a'); pg.wait_for_timeout(80)
    afirma(pg.inner_text('#pantalla h2') == 'Resumen de la mañana', 'se llega desde «Pendientes»')
    ve(pg, 'capturista_dgiva', 'resumen')
    afirma(pg.inner_text('#pantalla h2') == 'Inicio', 'quien captura no tiene pendientes ni resumen')

    # ---- 2. Acceso ----
    def pide(correo):
        ve(pg, '', 'olvide'); pg.fill('#x-correo', correo); pg.click('form [type=submit]'); pg.wait_for_timeout(60)
        return pg.inner_text('#aviso-hecho') if pg.locator('#aviso-hecho').count() else pg.inner_text('#er-x-correo')
    def crea(codigo, correo=None):
        if correo: pg.fill('#x-correo', correo)
        pg.fill('#x-codigo', codigo); pg.click('form [type=submit]'); pg.wait_for_timeout(60)
        return pg.inner_text('#pantalla h2') if pg.locator('#aviso-hecho').count() and 'guardada' in pg.inner_text('#aviso-hecho') else pg.inner_text('#er-x-codigo')
    def entra(correo):
        ve(pg, '', 'entrar'); pg.fill('#x-correo', correo); pg.click('form [type=submit]'); pg.wait_for_timeout(60)
        return pg.evaluate("() => SESION.autenticada ? perfil.id : document.getElementById('er-x-correo').textContent")
    a, sin = pide('nadie@ejemplo.local'), pg.locator('.correo').count()
    A = 'atencion.a.dgiva@ejemplo.local'
    b = pide(A)
    afirma(a == b and a.startswith('Si ese correo tiene cuenta') and sin == 0 and pg.locator('.correo').count() == 1, 'dice lo mismo exista o no la cuenta, y solo a la que existe le llega el correo: %s' % a)
    uno = pg.inner_text('.correo-codigo')
    afirma('Espera un minuto' in pide(A) and 'Espera un minuto' in pide('nadie@ejemplo.local'), 'otro código, después de un minuto; también para un correo sin cuenta')
    pg.evaluate("() => { ACCESO.pedidos = {}; }"); pide(A); dos = pg.inner_text('.correo-codigo')
    afirma(uno != dos and 'no es correcto' in crea(uno), 'el código nuevo anula al anterior')
    igual = crea('000000', 'nadie@ejemplo.local')
    afirma(igual == crea('000001', A) and 'no es correcto' in igual and '6 números' in crea('12'), 'el error del código es el mismo sin cuenta; con menos números, lo dice')
    pg.fill('#x-correo', A); afirma(crea(dos) == 'Inicia sesión' and pg.locator('.correo').count() == 1, 'con el código se crea la contraseña y se avisa por correo que cambió')
    pg.evaluate("() => { location.hash = '#/codigo'; }"); pg.wait_for_timeout(100)
    afirma('ya se usó' in crea(dos, A), 'el código es de un solo uso')
    pg.evaluate("() => { ACCESO.pedidos = {}; }"); pide(A); c = pg.inner_text('.correo-codigo')
    for _ in range(5): crea('000000')
    afirma('no es correcto' in crea(c), 'cinco códigos equivocados anulan el bueno')
    ve(pg, '', 'codigo')
    afirma(pg.inner_text('.correo-codigo') == c, 'el correo de ejemplo sigue mostrando su código, aunque ya no sirva')
    pg.evaluate("(c) => { ACCESO.pedidos[c] = [1, 2, 3, 4, 5].map(i => Date.now() - i * 6e5).reverse(); }", A)
    afirma('5 códigos en la última hora' in pide(A), 'hasta cinco códigos por hora')
    r = [entra('nadie@ejemplo.local') for _ in range(6)]
    afirma(len(set(r[:4])) == 1 and 'no son correctos' in r[0] and '5 intentos' in r[4] and r[4] == r[5], 'cinco intentos fallidos detienen la entrada: %s' % r[4])
    pg.evaluate("(c) => { ACCESO.fallos[c] = 5; ACCESO.pedidos = {}; }", A); antes = entra(A); pide(A); crea(pg.inner_text('.correo-codigo'))
    afirma('5 intentos' in antes and entra(A) == 'atencion_dgiva', 'crear la contraseña quita el bloqueo')
    pg.evaluate("() => { SESION.autenticada = false; }"); pg.evaluate("() => { location.hash = '#/expediente/2026-000119-1'; }"); pg.wait_for_timeout(100)
    antes = pg.inner_text('#pantalla'); pg.fill('#x-correo', A); pg.click('form [type=submit]'); pg.wait_for_timeout(100)
    afirma('000119' not in antes and '000119-1' in pg.inner_text('#pantalla h2'), 'sin sesión, una liga pide entrar y no enseña nada; al entrar, sigue a donde iba')
    ve(pg, 'coordinacion_dgiva', 'personal')
    pg.evaluate("""() => { abreForma({area:''}); const v = {nombre:'Fulana de Tal', area:'DGIVA-06', cargo:'Prueba', correo:'fulana@ejemplo.local', perfil:'atencion'};
      Object.keys(v).forEach(k => { document.getElementById('a-' + k).value = v[k]; }); altaPersonal(); cierraSesion(); }""")
    sin = entra('fulana@ejemplo.local')
    ve(pg, '', 'codigo'); t = pg.inner_text('.correo'); fin = crea(pg.inner_text('.correo-codigo'))
    afirma('no son correctos' in sin and '72 horas' in t and fin == 'Inicia sesión' and pg.evaluate("() => PERSONAL.slice(-1)[0].cuenta") == 'activa', 'quien fue invitado crea su contraseña con el código de la invitación y su cuenta queda activa')
    libres = pg.evaluate("""() => ['entrar', 'olvide', 'codigo'].flatMap(x => { pintaAcceso(x); return [...document.querySelectorAll('#pantalla input[type=password]')].filter(i => !i.readOnly).map(i => i.id); })""")
    afirma(libres == [], 'en la maqueta ninguna contraseña se puede escribir: %s' % libres)

    # ---- 3. Reportes ----
    pg = pagina(); ve(pg, 'coordinacion_dgiva', 'expediente/2026-000101-9')
    afirma('1' in pg.inner_text('.sb-item[href="#/ayuda"]'), 'una respuesta sin leer se cuenta en Ayuda')
    pg.evaluate("() => { location.hash = '#/ayuda'; }"); pg.wait_for_timeout(100)
    t = pg.inner_text('#pantalla')
    afirma('Respuesta:' in t and '1' not in pg.inner_text('.sb-item[href="#/ayuda"]'), 'ahí se lee, y deja de contarse')
    pg.click('#pantalla a[href="#/reportar"]'); pg.wait_for_timeout(100)
    afirma(pg.input_value('#r-pantalla') == 'Expediente · SEDEMA/DEN/2026/000101-9', 'propone la última pantalla abierta, con su folio')
    pg.click('form [type=submit]')
    afirma(pg.evaluate("() => [document.activeElement.id, document.querySelectorAll('.error-campo:not(:empty)').length]") == ['r-que', 2], 'vacío dice qué falta y lleva el foco al primero')
    pg.fill('#r-que', '<b>No</b> abre la foto'); pg.select_option('#r-sigue', 'no'); pg.click('form [type=submit]'); pg.wait_for_timeout(100)
    afirma('Se envió el reporte 4' in pg.inner_text('#aviso-hecho') and '<b>No</b> abre' in pg.inner_text('#pantalla') and pg.evaluate("() => document.activeElement.id") == 'aviso-hecho', 'enviado, se dice y queda en «Mis reportes»')
    pg.evaluate("() => cambiaPerfil('capturista_dgiva')"); pg.evaluate("() => { location.hash = '#/reportar'; }"); pg.wait_for_timeout(100)
    afirma('000101-9' not in pg.inner_text('#pantalla'), 'otra persona no ve lo que abrió la anterior')
    ve(pg, 'administracion', 'problemas')
    r = pg.evaluate("() => [...document.querySelectorAll('.lista-avisos .renglon-cabeza strong')].map(x => x.textContent[0])")
    afirma(r[:3] == ['3', '4', '2'] and pg.evaluate("() => problemasNuevos()") == 2, 'primero, quien no puede seguir trabajando: %s' % r)
    pg.evaluate("() => revisaProblema(4)"); pg.locator('#p-4').evaluate("x => { x.closest('details').open = true; }")
    pg.evaluate("() => resuelveProblema(4)"); vacio = pg.inner_text('#er-p-4')
    pg.fill('#p-4', 'Ya abre.'); pg.evaluate("() => resuelveProblema(4)")
    r = pg.evaluate("() => { const x = problemas[3]; pasaProblema(4, 'nuevo', ''); return [x.pasos.map(p => p.estado), x.leida]; }")
    afirma('Escribe la respuesta' in vacio and r == [['nuevo', 'en_revision', 'resuelto'], False], 'se resuelve con respuesta, cada paso queda y lo resuelto ya no cambia: %s' % r)
    ve(pg, 'coordinacion_dgiva', 'problemas')
    afirma(pg.inner_text('#pantalla h2') == 'Inicio', 'la bandeja de reportes es solo de administración')

    # ---- 4. Por unidad ----
    malos = []
    for p in ('coordinacion_dgiva', 'coordinacion_dgcorenadr', 'directivos'):
        ve(pg, p, 'unidades')
        r = pg.evaluate("""() => { const dgs = perfil.area ? [perfil.area] : ['DGIVA', 'DGCORENADR'], ab = propias().filter(d => !cerrada(d) && d.tramite.area_actual), f = dgs.flatMap(porUnidad);
          return {tablas: document.querySelectorAll('#pantalla .tabla-chica').length === dgs.length, abiertas: f.reduce((s, x) => s + x.abiertas.length, 0) === ab.length, vencidas: f.reduce((s, x) => s + x.vencidas, 0) === vencidasEn(ab),
            una: new Set(f.flatMap(x => x.abiertas)).size === ab.length, asuntos: f.reduce((s, x) => s + x.asuntos, 0) === propias().filter(d => d.tramite.area_actual).length}; }""")
        if not all(r.values()): malos.append((p, r))
    afirma(not malos, 'cada denuncia del área cuenta en un solo renglón y las cifras suman las de su dirección general: %s' % malos)
    ve(pg, 'coordinacion_dgcorenadr', 'unidades')
    n = pg.evaluate("() => porUnidad('DGCORENADR').slice(-1)[0].vencidas")
    afirma(n > 0 and 'Ninguna unidad; %d sin persona asignada' % n in pg.inner_text('#pantalla'), 'si lo vencido no tiene persona asignada, la ficha lo dice: %s' % n)
    ve(pg, 'coordinacion_dgcorenadr', 'unidades/DGIVA-07')
    afirma(not pg.locator('#pantalla .tabla-bandeja').count() and 'DGIVA-07' not in pg.content().split('id="pantalla"')[1].split('<script')[0], 'la coordinación no abre una unidad de la otra dirección general')
    ve(pg, 'coordinacion_dgiva', 'unidades'); pg.click('.liga-unidad >> nth=0'); pg.wait_for_timeout(100)
    n = pg.evaluate("() => [document.querySelectorAll('.tabla-bandeja tbody tr').length, +document.querySelector('.liga-unidad[aria-current]').closest('tr').cells[3].textContent, document.activeElement.className]")
    afirma(n[0] == n[1] > 0 and n[2] == 'titulo-resultados', 'al elegir una unidad se listan sus abiertas, con el foco en su título: %s' % n)
    antes = pg.evaluate("() => porUnidad('DGIVA').reduce((s, x) => s + x.asuntos, 0)"); pg.select_option('#f-anio', '2025')
    r = pg.evaluate("() => [porUnidad('DGIVA').reduce((s, x) => s + x.asuntos, 0), document.activeElement.id]")
    esperadas = pg.evaluate("() => propias().filter(d => d.tramite.area_actual && recepcion(d).startsWith('2025')).length")
    afirma(r == [esperadas, 'f-anio'] and antes > esperadas > 0, 'el año cambia los asuntos del periodo: %s de %s' % (r, antes))

    # ---- 5. Avisos al restaurar, red, consola, teléfono y tamaños ----
    q = pagina()
    r = q.evaluate("""() => { const id = '2026-000106-8', de = () => avisos.filter(x => x.id === id).length, a = de(); perfil = porId(PERFILES, 'coordinacion_dgiva');
      const d = DENUNCIAS.find(d => idDe(d) === id); location.hash = '#/expediente/' + id; pintaExpediente(id);
      document.getElementById('ac-asignar-' + porId(accionesDe(d), 'asignar').campos(d)[0].id).selectedIndex = 1; ejecuta('asignar', id); return [a, de()]; }""")
    q.locator('[data-accion=menu]').click(); q.locator('dialog').get_by_role('button', name='Ir a un caso').first.click(); q.locator('dialog').get_by_role('button', name='Recibida, sin persona asignada').first.click(); q.wait_for_timeout(100)
    r.append(q.evaluate("() => avisos.filter(x => x.id === '2026-000106-8').length"))
    afirma(r[1] == r[0] + 1 and r[2] == r[0], 'al volver la denuncia a como empezó se va el aviso de lo que se había hecho: %s' % r)
    tel = pagina(360); malos = []
    for p, ruta in [('coordinacion_dgiva', x) for x in ('resumen', 'unidades/DGIVA-07', 'ayuda', 'reportar')] + [('administracion', 'problemas')] + [('', x) for x in ('entrar', 'olvide', 'codigo', 'ayuda')]:
        ve(tel, p, ruta)
        r = tel.evaluate("""() => { document.querySelectorAll('#pantalla details').forEach(d => { d.open = true; });
          return [document.documentElement.scrollWidth - innerWidth, [...document.querySelectorAll('#pantalla button, #pantalla input, #pantalla select, #pantalla textarea, #pantalla summary, #pantalla .boton, #pantalla .ligas-acceso a, #pantalla .liga-unidad, #pantalla .correo-lista a')].filter(e => e.offsetHeight && e.getBoundingClientRect().height < 43.5).map(e => e.outerHTML.slice(0, 60)),
            [...document.querySelectorAll('#pantalla input, #pantalla select, #pantalla textarea')].filter(e => !e.labels.length).length]; }""")
        if r[0] > 0 or r[1] or r[2]: malos.append((ruta, r))
    afirma(not malos, 'a 360 px nada se sale a lo ancho, los controles miden 44 px y todos tienen etiqueta: %s' % malos[:3])
    todos = [pg, q, tel]
    afirma(not any(x.err for x in todos) and not any(x.red for x in todos), 'sin errores en consola y sin pedir nada a internet: %s' % [x.err[:2] + x.red[:2] for x in todos])
    visible = pg.evaluate("""() => PERFILES.concat({id: ''}).flatMap(p => { SESION.autenticada = !!p.id; if(p.id) perfil = p; return PANTALLAS.filter(x => permitida(x.id) && x.id !== 'expediente' && x.id !== 'papeleta').filter(x => { pintaPantalla(x.id, ''); return /SIGO/.test(document.getElementById('pantalla').innerText); }).map(x => p.id + ':' + x.id); })""")
    afirma(visible == [], 'en pantalla se habla del módulo de denuncias, no de otro sistema: %s' % visible)
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
