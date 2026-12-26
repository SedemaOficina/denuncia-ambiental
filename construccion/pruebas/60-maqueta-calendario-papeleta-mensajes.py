# -*- coding: utf-8 -*-
"""Calendario, papeleta y mensajes de la maqueta de administración (DEC-275).

    1. El calendario de la maqueta es el publicado, copiado aparte en
       «inhabiles.py», y dice de dónde sale cada día.
    2. La fecha límite de cada denuncia es la que da ese calendario.
    3. Administración agrega o habilita un día con su acuerdo: los plazos se
       recalculan, lo dice y queda en la bitácora. Sin datos completos, no.
    4. La papeleta trae el turno, sin datos de quien denuncia, y se imprime
       sola. Solo la abren las coordinaciones que ven la denuncia.
    5. Los mensajes: quién escribe, a quién se avisa, qué falta contestar y que
       no se escribe en lo cerrado ni en lo que no se compartió.
    6. En teléfono, nada se desplaza a lo ancho; sin errores en consola."""
import datetime, json, os, pathlib, re, sys
from inhabiles import INHABILES, es_habil
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
DATOS = RAIZ / 'prototipo' / 'administracion' / 'denuncias-ficticias.json'
CHROMIUM = os.environ.get('CHROMIUM') or None
TIPOGRAFIAS = ('https://fonts.googleapis.com', 'https://fonts.gstatic.com')
from playwright.sync_api import sync_playwright

fallos, notas = [], []
def afirma(cond, texto): (notas if cond else fallos).append(('OK  ' if cond else 'FALLA ') + texto)
datos = json.loads(DATOS.read_text(encoding='utf-8'))
PERSONALES = ('nombre', 'apellido_paterno', 'correo', 'telefono', 'dom_calle')
CIERRAN = ('remitida', 'concluida', 'acumulada', 'sin_materia', 'recomendacion')
def dia(iso): return datetime.date.fromisoformat(iso[:10])
def suma(desde, n):
    d = desde
    while n:
        d += datetime.timedelta(days=1); n -= es_habil(d)
    return d

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1280,'height':900}).new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(500)
    def ve(perfil, h):
        pg.evaluate("([p, h]) => { location.hash = h; cambiaPerfil(p); }", [perfil, h]); pg.wait_for_timeout(80)
    A, B = 'coordinacion_dgiva', 'coordinacion_dgcorenadr'

    # ---- 1. El calendario publicado ----
    cal = pg.evaluate("() => INHABILES")
    de_la_maqueta = {dia(x['de']) + datetime.timedelta(days=n) for x in cal for n in range((dia(x['a']) - dia(x['de'])).days + 1)}
    entre_semana = {d for d in de_la_maqueta if d.weekday() < 5}
    afirma(entre_semana == INHABILES, 'los días inhábiles son los de la fuente: de más %s, de menos %s' % (sorted(entre_semana - INHABILES), sorted(INHABILES - entre_semana)))
    afirma(all('Gaceta Oficial 1790 Bis' in x['fuente'] if '2026-02' <= x['de'] else 'artículo 71' in x['fuente'] for x in cal), 'cada día dice de dónde sale')
    ve('administracion', '#/administracion')
    v = pg.inner_text('#t-calendario')
    afirma(pg.locator('#t-calendario tbody tr').count() == len(cal) and 'visitas de verificación' in v and '2027' in pg.inner_text('#pantalla'),
           'administración los ve todos, con el aviso de las visitas y lo que falta de 2027')

    # ---- 2. La fecha límite ----
    limites = pg.evaluate("() => DENUNCIAS.map(d => { const p = plazoDe(d); return [idDe(d), recepcion(d), p && p.total, limiteDe(d), p && p.vencido]; })")
    hoy = dia(pg.evaluate("() => HOY"))
    malos = [l for l in limites if l[2] and (dia(l[3]) != suma(dia(l[1]), l[2]) or l[4] != (hoy > dia(l[3])))]
    sin = [l for l in limites if not l[2] and l[3]]
    afirma(not malos and not sin and sum(1 for l in limites if l[2]) > 20, 'cada fecha límite cuadra con el calendario y con el semáforo: %s' % (malos + sin)[:2])
    ve(A, '#/pendientes')
    afirma('Fecha límite: ' in pg.inner_text('#pantalla tbody tr >> nth=0'), 'la tabla de pendientes dice la fecha límite')

    # ---- 3. Un cambio al calendario ----
    ve('administracion', '#/administracion')
    def cambia(fecha, tipo, fuente):
        pg.fill('#k-fecha', fecha); pg.select_option('#k-tipo', tipo); pg.fill('#k-fuente', fuente)
        pg.click('button:has-text("Guardar el cambio")'); pg.wait_for_timeout(60)
        return pg.evaluate("() => [document.getElementById('error-calendario').textContent, document.getElementById('aviso-calendario').textContent, document.activeElement.id, cambiosCalendario.length]")
    abierta = next(l for l in limites if l[2] and dia(l[3]) > hoy + datetime.timedelta(days=5))
    nuevo = suma(hoy, 1)
    r = cambia(nuevo.isoformat(), 'inhabil', '')
    afirma('Acuerdo que lo sustenta' in r[0] and r[2] == 'k-fuente' and r[3] == 0, 'sin el acuerdo no se cambia: %s' % r)
    r = cambia('2026-11-16', 'inhabil', 'Acuerdo de prueba')
    afirma('ya es inhábil' in r[0] and r[3] == 0, 'un día inhábil no se declara otra vez: %s' % r)
    r = cambia(nuevo.isoformat(), 'inhabil', 'Acuerdo de prueba')
    despues = pg.evaluate("(i) => limiteDe(DENUNCIAS.find(d => idDe(d) === i))", abierta[0])
    n = re.search(r'fecha límite de (\d+)', r[1])
    afirma(n and int(n.group(1)) > 5 and r[2] == 'aviso-calendario' and dia(despues) == suma(dia(abierta[1]), abierta[2] + 1), 'un inhábil nuevo recorre las fechas límite y lo dice: %s' % r[1])
    afirma(pg.evaluate("() => bitacora.some(b => b.que.startsWith('Declara inhábil el') && b.que.includes('Acuerdo de prueba'))"), 'queda en la bitácora con su acuerdo')
    r = cambia(nuevo.isoformat(), 'habil', 'Otro acuerdo de prueba')
    afirma(r[3] == 2 and pg.evaluate("(i) => limiteDe(DENUNCIAS.find(d => idDe(d) === i))", abierta[0]) == abierta[3], 'y se puede habilitar: las fechas vuelven')

    # ---- 4. La papeleta ----
    # Una por cada turno en pie: el de atención, si alguien la atiende, y los de conocimiento.
    malos, vistas = [], 0
    for x in datos:
        t = x['tramite']; ident = x['datos']['folio'].replace('SEDEMA/DEN/', '').replace('/', '-')
        personales = [x['datos'][k] for k in PERSONALES if x['datos'].get(k)]
        for perfil, area in ((A, 'DGIVA'), (B, 'DGCORENADR')):
            suya = t['area_actual'] in ('', area) or any(area in (k['area'], k['origen']) for k in t['turnos'])
            for n, k in enumerate(t['turnos'], 1):
                debe = suya and (k['tipo'] == 'conocimiento' or (k['estado'] in ('por_recibir', 'recibido') and not t['por_resolver']))
                ve(perfil, '#/papeleta/%s-%d' % (ident, n)); vistas += 1
                hay = pg.locator('.papeleta').count(); v = pg.inner_text('#pantalla')
                if hay != debe or (hay and (x['datos']['folio'] not in v or 'Recibe en la ' + k['area'] not in v or {'atencion': 'Para atención'}.get(k['tipo'], 'Para conocimiento') not in v
                                            or any(re.search(r'\b%s\b' % re.escape(p), v) for p in personales))): malos.append((ident, n, perfil, hay, debe))
    afirma(not malos and vistas > 40, 'cada turno en pie tiene su papeleta, con folio y área y sin datos de quien denuncia, y solo la abre quien ve la denuncia (%d): %s' % (vistas, malos[:2]))
    def ligas(perfil, ident): ve(perfil, '#/expediente/2026-' + ident); return pg.locator('a:has-text("Papeleta para")').all_inner_texts()
    r = ligas(A, '000103-5'), ligas(A, '000111-8'), ligas(B, '000117-5')
    afirma(r == ([], [], ['Papeleta para atención', 'Papeleta para conocimiento']), 'el expediente ofrece las de sus turnos, y ninguna si no se ha turnado o espera a la Oficina de la Secretaría: %s' % (r,))
    pg.evaluate("() => { DENUNCIAS.find(d => idDe(d) === '2026-000117-5').tramite.turnos.slice(-1)[0].motivo = 'Motivo de prueba muy largo. '.repeat(22).slice(0, 600); }")
    pg.click('a:has-text("Papeleta para conocimiento")'); pg.wait_for_timeout(80)
    pg.evaluate("() => { window.print = () => { window.impresa = true; }; }"); pg.click('button:has-text("Imprimir")')
    pg.emulate_media(media='print')
    r = pg.evaluate("() => ({barra: getComputedStyle(document.querySelector('.sb')).display, boton: document.querySelector('.no-imprime').offsetHeight, hoja: document.querySelector('.papeleta').offsetHeight, impresa: window.impresa, bitacora: bitacora.some(b => b.que === 'Imprime la papeleta de SEDEMA/DEN/2026/000117-5')})")
    # Solo Chromium arma el PDF; en otro motor se revisa lo demás.
    paginas = len(re.findall(rb'/Type\s*/Page\b', pg.pdf(prefer_css_page_size=True))) if nav.browser_type.name == 'chromium' else None
    pg.emulate_media(media='screen')
    afirma(r['barra'] == 'none' and r['boton'] == 0 and r['hoja'] > 0 and r['impresa'] and r['bitacora'] and paginas in (1, None),
           'sale sin menú ni botones, %s, y queda en la bitácora: %s' % ('en una hoja aunque el motivo use los 600 caracteres' if paginas else 'sin contar sus hojas en este navegador', r))
    ve('atencion_dgiva', '#/papeleta/2026-000117-5-1')
    afirma(pg.locator('.papeleta').count() == 0, 'los demás perfiles no la abren')

    # ---- 5. Los mensajes ----
    caso = '000117-5'
    def por_contestar(perfil):
        ve(perfil, '#/pendientes/por_contestar'); return caso in pg.inner_text('#pantalla table') if pg.locator('#pantalla table').count() else False
    def escribe(perfil, texto):
        ve(perfil, '#/expediente/2026-' + caso)
        pg.click('#accion-mensaje summary')
        if texto: pg.fill('#ac-mensaje-texto', texto)
        pg.click('#accion-mensaje button'); pg.wait_for_timeout(60)
        return pg.evaluate("() => [(document.getElementById('aviso-enterados') || {}).textContent || '', document.getElementById('er-ac-mensaje-texto') ? document.getElementById('er-ac-mensaje-texto').textContent : '']")
    x = next(d for d in datos if d['datos']['folio'].endswith(caso))
    de = x['tramite']['mensajes'][-1]['de']
    quien, otra = (A, B) if de == 'DGIVA' else (B, A)
    afirma(por_contestar(otra) and not por_contestar(quien), 'el mensaje de la %s falta que lo conteste la otra área, y solo ella' % de)
    r = escribe(otra, '')
    afirma('Escribe este dato' in r[1] and por_contestar(otra), 'un mensaje vacío no se manda: %s' % r)
    r = escribe(otra, 'Respuesta de prueba')
    afirma(('(%s)' % de) in r[0] and not por_contestar(otra) and por_contestar(quien), 'al contestar se avisa a la %s y le toca a ella: %s' % (de, r[0]))
    ve(quien, '#/expediente/2026-' + caso)
    b = pg.locator('#accion-mensaje summary').get_attribute('class'), 'También te toca contestar' in pg.inner_text('.exp-sigue') or 'Te toca: contestar' in pg.inner_text('.exp-sigue')
    ve(quien, '#/pendientes/por_contestar')
    afirma('boton-principal' in b[0] and b[1] and 'contestar el mensaje' in pg.inner_text('#pantalla tbody').lower(), 'a quien le toca contestar se lo dicen la lista y el expediente, con el botón destacado: %s' % (b,))
    ve(quien, '#/avisos'); aviso = 'Mensaje' in pg.inner_text('#pantalla') and caso in pg.inner_text('#pantalla')
    ve(quien, '#/expediente/2026-' + caso)
    v = pg.evaluate("() => [document.querySelectorAll('.mensajes li').length, document.querySelector('.mensajes').innerText, document.querySelector('#pantalla').innerText.split('Respuesta de prueba').length - 1]")
    afirma(aviso and v[0] == 2 and 'Respuesta de prueba' in v[1] and v[2] >= 2, 'el hilo se ve en el expediente y queda en las actuaciones')
    r = pg.evaluate("""(cierran) => { const mal = []; [['DGIVA', 'coordinacion_dgiva'], ['DGCORENADR', 'coordinacion_dgcorenadr'], ['DGIVA', 'atencion_dgiva'], ['', 'directivos']].forEach(([area, id]) => {
        cambiaPerfil(id); visibles().forEach(d => { const puede = accionesDe(d).some(a => a.id === 'mensaje'), t = d.tramite,
          debe = perfil.rol === 'coordinacion' && !cierran.includes(t.estado) && t.turnos.some(k => k.area !== t.turnos[0].origen);
          if(puede !== debe) mal.push([id, idDe(d)]); }); }); return mal; }""", list(CIERRAN))
    afirma(r == [], 'solo escriben las coordinaciones, en lo que compartieron y sigue abierto: %s' % r[:2])

    # ---- 6. Teléfono ----
    tel = nav.new_context(viewport={'width':360,'height':760}).new_page()
    tel.goto(MAQUETA.as_uri()); tel.wait_for_timeout(400)
    anchos = {}
    for p, h in (('administracion', '#/administracion'), (B, '#/papeleta/2026-000117-5-1'), (A, '#/pendientes/por_contestar'), (B, '#/expediente/2026-000117-5')):
        tel.evaluate("([p, h]) => { location.hash = h; cambiaPerfil(p); }", [p, h]); tel.wait_for_timeout(150)
        anchos[p + h] = tel.evaluate("() => document.documentElement.scrollWidth - innerWidth")
    afirma(max(anchos.values()) <= 0, 'a 360 px nada se desplaza a lo ancho: %s' % anchos)
    afirma(err == [], 'sin errores en consola: %s' % err[:2])
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
