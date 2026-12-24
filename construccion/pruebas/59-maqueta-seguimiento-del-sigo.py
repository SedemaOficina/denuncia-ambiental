# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: lo que se tomó del SIGO para dar
   seguimiento a una denuncia (DEC-274).

   1. La página abre en la coordinación de la DGIVA, con las acciones del
      expediente arriba, antes de sus secciones.
   2. En la barra, «Pendientes» y «Seguimiento» traen las listas de Inicio, y
      cada número es el de su lista en Inicio y en su pantalla.
   3. «Pendientes» va por urgencia y su semáforo dice lo que resulta de
      contar los días aquí, aparte de la maqueta.
   4. Cada paso avisa a quien dice la tabla, nunca a quien lo hizo; abrir el
      expediente deja leído el aviso. El que se retira o se devuelve también
      avisa, y la Oficina de la Secretaría se entera cuando le toca decidir.
   5. Las etapas y la ruta corresponden al turno.
   6. En teléfono, nada se desplaza a lo ancho; sin errores en consola."""
import datetime, json, os, pathlib, re, sys
from inhabiles import es_habil
from personal_maqueta import con_nombres
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
DATOS = RAIZ / 'prototipo' / 'administracion' / 'denuncias-ficticias.json'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
# Lo único que la maqueta pide a internet son las tipografías; si no cargan, no
# es un error de la maqueta. Chrome no pone la dirección en el texto del aviso:
# se lee de su ubicación.
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')
CIERRAN = {'remitida', 'concluida', 'acumulada', 'sin_materia', 'recomendacion'}
datos = con_nombres(json.loads(DATOS.read_text(encoding='utf-8')), MAQUETA)


def dia(iso): return datetime.date(int(iso[:4]), int(iso[5:7]), int(iso[8:10]))
def habiles(desde, hasta):
    d, n = dia(desde), 0
    while d < dia(hasta):
        d += datetime.timedelta(days=1); n += es_habil(d)
    return n
ESTUDIO = ('turnada', 'en_analisis', 'returnada')
def restan(x, hoy):
    t, d = x['tramite'], x['datos']; e = t['estado']
    total = 3 if e in ('recibida', 'por_ubicar') else (5 if d.get('remite_a') and not t['por_resolver'] else 10) if e in ESTUDIO \
        else {'DGIVA': 93, 'DGCORENADR': 90}[t['area_actual']] if e in ('admitida', 'visita_programada', 'visita_practicada', 'en_procedimiento') else None
    return None if total is None else total - habiles(d.get('fecha_recepcion_original') or d['fecha_acuse'], hoy)
def dice(n):
    if n is None: return ('Sin plazo fijado', 'Sin plazo: el trámite se cerró')
    dd = '%d día%s hábil%s' % (abs(n), '' if abs(n) == 1 else 's', '' if abs(n) == 1 else 'es')
    return ('Vencida hace ' + dd,) if n < 0 else ('Vence hoy',) if n == 0 else ('Vence en ' + dd,)

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1440,'height':900}).new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(500)
    # La dirección va antes que el perfil: si no, el nuevo perfil abriría primero
    # el expediente anterior y dejaría leído su aviso.
    def ve(perfil, h):
        pg.evaluate("([p, h]) => { document.getElementById('perfil').value = p; location.hash = h; cambiaPerfil(p); }", [perfil, h]); pg.wait_for_timeout(60)
    cat = pg.evaluate("() => ({hoy: HOY, perfiles: PERFILES.filter(p => p.pantallas.includes('pendientes')).map(p => p.id)})")

    # ---- 1. Abre en quien turna, con los botones arriba ----
    r = pg.evaluate("() => [perfil.id, document.getElementById('perfil').value]")
    afirma(r == ['coordinacion_dgiva'] * 2, 'la página abre en la coordinación de la DGIVA: %s' % r)
    ve('coordinacion_dgiva', '#/expediente/2026-000103-5')
    r = pg.evaluate("() => [document.querySelector('#accion-turnar summary').getBoundingClientRect().bottom, document.querySelector('.exp-cuerpo').getBoundingClientRect().top, innerHeight]")
    afirma(r[0] < r[2] and r[0] < r[1], '«Turnar» se ve sin desplazarse y antes de las secciones: %s' % r)

    # ---- 2. Barra, Inicio y pantallas, con el mismo número ----
    malos, listas = [], 0
    for p in cat['perfiles']:
        ve(p, '#/inicio')
        inicio = pg.evaluate("() => [...document.querySelectorAll('.lista-inicio')].map(s => [s.querySelector('h3').textContent.replace(/^\\d+\\s*/, ''), +s.querySelector('.cuenta-inicio').textContent])")
        barra = pg.evaluate("""() => Object.fromEntries(['pendientes', 'seguimiento'].map(k => [k, [...document.querySelectorAll('#sb-sub-' + k + ' .sb-sub')].map(a =>
          [a.querySelector('.sb-texto').textContent, a.getAttribute('href'), parseInt((a.querySelector('.sb-insignia') || {textContent: '0'}).textContent)])]))""")
        for k, subs in barra.items():
            if subs[0][0] != 'Todas, por urgencia': malos.append((p, k, subs[0]))
            for nom, ruta, n in subs:
                ve(p, ruta); listas += 1
                v = pg.evaluate("() => [document.querySelectorAll('#pantalla tbody tr').length, document.querySelector('.titulo-resultados').textContent, document.querySelector('.sb-sub[aria-current=page]').getAttribute('href')]")
                if v != [v[0], nom, ruta] or (k == 'pendientes' and v[0] != n) or (inicio and nom != 'Todas, por urgencia' and [nom, v[0]] not in inicio): malos.append((p, nom, n, v))
        if inicio and [i[0] for i in inicio] != [s[0] for k in ('pendientes', 'seguimiento') for s in barra[k][1:]]: malos.append((p, 'listas', inicio))
    afirma(not malos and listas > 40, 'las %d listas de la barra son las de Inicio, con el mismo número en los tres lugares: %s' % (listas, malos[:2]))

    ve('coordinacion_dgiva', '#/pendientes')
    pg.locator('#pantalla tbody a').last.click(); pg.wait_for_timeout(100)
    r = pg.evaluate("() => [scrollY, document.activeElement.tagName, location.hash.includes('expediente')]")
    afirma(r == [0, 'H2', True], 'al abrir una denuncia del final de la lista, el expediente empieza por arriba: %s' % r)

    # ---- 3. Urgencia y semáforo ----
    por_folio = {x['datos']['folio']: x for x in datos}
    malos, vistos = [], set()
    for p in cat['perfiles']:
        for h in ('#/pendientes', '#/seguimiento'):
            ve(p, h)
            filas = pg.evaluate("() => [...document.querySelectorAll('#pantalla tbody tr')].map(tr => [tr.querySelector('.folio').textContent, tr.querySelector('.sem').textContent])")
            ns = [restan(por_folio[f], cat['hoy']) for f, _ in filas]
            malos += [(p, f, s, n) for (f, s), n in zip(filas, ns) if s not in dice(n)]
            orden = [9999 if n is None else n for n in ns]
            if orden != sorted(orden): malos.append((p, h, orden))
            vistos |= {s.split()[0] + ' ' + s.split()[1] for _, s in filas}
    afirma(not malos and {'Vencida hace', 'Vence en', 'Vence hoy'} <= vistos, 'va de lo más vencido a lo que no tiene plazo, y el semáforo lo dice con palabras: %s' % malos[:2])

    # ---- 4. Avisos ----
    def nuevos(perfil):
        ve(perfil, '#/avisos')
        return pg.evaluate("() => [...document.querySelectorAll('.aviso-nuevo')].map(li => [li.querySelector('strong').textContent, (li.innerText.match(/\\d{6}-\\d/) || [''])[0]])")
    def hace(perfil, corto, accion, **campos):
        ve(perfil, '#/expediente/2026-' + corto)
        if not campos: pg.locator('.accion-directa', has_text=accion).click()
        else:
            caja = pg.locator('#accion-' + accion); caja.locator('summary').click()
            for k, v in campos.items():
                c = caja.locator('#ac-%s-%s' % (accion, k))
                if c.evaluate("e => e.tagName") == 'SELECT': c.select_option(v)
                else: c.fill(v)
            caja.locator('button').click()
        pg.wait_for_timeout(60)
        return pg.inner_text('#aviso-enterados')
    caso, A, B = '000103-5', 'coordinacion_dgiva', 'coordinacion_dgcorenadr'
    r = hace(A, caso, 'turnar', area='DGCORENADR', motivo='Motivo de prueba')
    afirma('Coordinación de prueba (DGCORENADR)' in r and '(DGIVA)' not in r and ['Turnada', caso] in nuevos(B) and ['Turnada', caso] not in nuevos(A),
           'al turnar se avisa a la coordinación que recibe y no a quien turnó: %s' % r)
    n = pg.evaluate("(b) => { cambiaPerfil(b); return +document.querySelector('.sb-item[href=\"#/avisos\"] .sb-insignia').firstChild.textContent; }", B)
    ve(B, '#/expediente/2026-' + caso)
    m = pg.evaluate("() => sinLeer()")
    afirma(m == n - 1 and ['Turnada', caso] not in nuevos(B), 'abrir el expediente deja leído su aviso y baja el número de la barra: de %d a %d' % (n, m))
    r = hace(A, caso, 'retirar', motivo='Motivo de prueba')
    afirma('(DGCORENADR)' in r and any(x[1] == caso for x in nuevos(B)) and 'ya no la ve' in pg.inner_text('#pantalla'), 'si se retira el envío, la otra área se entera y su aviso ya no abre el expediente')
    hace(A, caso, 'turnar', area='DGIVA', motivo='')
    afirma('No hay a quién más avisar' in pg.inner_text('#aviso-enterados'), 'turnarla a la propia área no avisa a nadie')
    r = hace(A, caso, 'asignar', persona='atencion.a.dgiva@ejemplo.local')
    afirma('Persona de atención A (DGIVA)' in r and any(x[1] == caso for x in nuevos('atencion_dgiva')), 'al asignar se avisa a la persona: %s' % r)
    hace(A, caso, 'returnar', motivo='Motivo de prueba')
    r = pg.inner_text('#aviso-enterados')
    afirma('(DGCORENADR)' in r and 'Persona de atención A (DGIVA)' in r, 'al returnar se enteran la otra coordinación y la persona que la tenía: %s' % r)
    ve(B, '#/expediente/2026-' + caso)
    r = [pg.get_attribute('#accion-devolver summary', 'class'), pg.get_attribute('.accion-directa', 'class')]
    afirma('boton-mal' in r[0] and 'boton-ok' in r[1], 'confirmar va en verde y devolver en rojo: %s' % r)
    hace(B, caso, 'devolver', motivo='Motivo de prueba'); hace(A, caso, 'Confirmar de recibido')
    r = hace(A, caso, 'devolver', motivo='Motivo de prueba')
    afirma('Directivo de prueba' in r and any(x[1] == caso for x in nuevos('directivos')), 'cuando las dos la devuelven se entera la Oficina de la Secretaría: %s' % r)
    ve('directivos', '#/expediente/2026-' + caso)
    pasos = pg.evaluate("() => [...document.querySelectorAll('.pasos li')].map(l => l.className)")
    afirma('Te toca: decidir' in pg.inner_text('.exp-sigue h3') and pasos[2] == 'paso-atorado', 'y su expediente le dice que le toca decidir, con la etapa atorada: %s' % pasos)
    r = hace('directivos', caso, 'decidir', area='DGCORENADR', motivo='Motivo de prueba')
    afirma('(DGIVA)' in r and '(DGCORENADR)' in r, 'la decisión llega a las dos coordinaciones: %s' % r)
    remitida = next(x['datos']['folio'][-8:] for x in datos if x['tramite']['estado'] == 'en_analisis' and x['tramite']['area_actual'] == 'DGIVA' and x['tramite']['asignado'])
    r = hace(A, remitida, 'cerrar', motivo='Motivo de prueba')
    afirma('Persona de atención' in r and 'Por notificar' in r, 'un cierre avisa a la persona asignada y recuerda que falta notificar a quien denunció: %s' % r)
    sin = pg.evaluate("() => ACCIONES.filter(a => !a.describe && !a.avisa).map(a => a.id).concat(ACCIONES.flatMap(a => a.avisa || []).filter(k => !porId(DESTINOS, k)))")
    afirma(not sin, 'todo paso que se ejecuta dice a quién avisa: %s' % sin)

    # ---- 5. Etapas y ruta ----
    malos = []
    for x in datos:
        t = x['tramite']; area = t['area_actual'] or 'DGIVA'
        ident = x['datos']['folio'].replace('SEDEMA/DEN/', '').replace('/', '-')
        if ident.endswith(caso) or ident.endswith(remitida): continue
        ve('coordinacion_' + area.lower(), '#/expediente/' + ident)
        v = pg.evaluate("() => ({hechos: [...document.querySelectorAll('.pasos li')].map(l => l.className === 'paso-hecho'), fin: document.querySelector('.ruta-fin').textContent})")
        n = v['hechos'].index(False) if False in v['hechos'] else 7
        fin = t['asignado'] or ('Oficina de la Secretaría' if t['por_resolver'] else t['turnos'] and t['area_actual'])
        if any(v['hechos'][n:]) or (t['estado'] == 'concluida') and n != 7 or (t['estado'] in ('recibida', 'por_ubicar')) != (n == 1) or (fin and v['fin'] != fin): malos.append((ident, t['estado'], v))
    afirma(not malos, 'las etapas van en orden, sin huecos, y la ruta termina en quien la tiene: %s' % malos[:2])
    afirma(err == [], 'sin errores en consola: %s' % err[:2])

    # ---- 6. Lo que toca es lo que está en Pendientes ----
    # Se recorre el trámite por todos sus pasos, desde cada denuncia, y tras cada
    # uno se compara con cada perfil. «sin» son las que no le tocan a nadie.
    COTEJO = """() => { const antes = perfil, mal = [], toca = new Set();
      PERFILES.filter(p => p.pantallas.includes('pendientes')).forEach(p => { perfil = p;
        const lista = deLaParte('Pendientes');
        visibles().forEach(d => { const q = queSigue(d); if(q.que) toca.add(d);
          if(q.mio && !lista.includes(d)) mal.push([p.id, idDe(d), d.tramite.estado, q.que, 'falta']);
          if(p.rol !== 'atencion' && d.tramite.por_resolver && !q.mio && !porContestar(d) && lista.includes(d)) mal.push([p.id, idDe(d), 'sobra']); }); });
      const sin = DENUNCIAS.filter(d => { const x = asignadaA(d); let mio = false;
        PERFILES.filter(p => p.pantallas.includes('pendientes')).forEach(p => { perfil = p; if(visibles().includes(d) && queSigue(d).mio) mio = true; });
        return toca.has(d) && !mio && !(x && x.cuenta === 'activa'); }).map(idDe);
      perfil = antes; return {mal, sin}; }"""
    pg.reload(); pg.wait_for_timeout(400)
    r = pg.evaluate(COTEJO)
    afirma(r == {'mal': [], 'sin': []}, 'al abrir, todo lo que dice «Te toca» está en Pendientes y nada queda sin quien siga: %s' % r)
    r = pg.evaluate("""(cotejo) => { const f = eval(cotejo), mal = [], hechos = {}; let n = 0, semilla = 7;
      const azar = k => { semilla = (semilla * 16807) % 2147483647; return semilla % k; };
      const ps = PERFILES.filter(p => p.pantallas.includes('pendientes'));
      for(let i = 0; i < 400 && !mal.length; i++){
        perfil = ps[azar(ps.length)];
        const ds = visibles().filter(d => accionesDe(d).some(a => a.grupo !== 'consulta')); if(!ds.length) continue;
        const d = ds[azar(ds.length)], as = accionesDe(d), a = as[azar(as.length)];
        location.hash = '#/expediente/' + idDe(d); muestra(true);
        const ids = [...document.querySelectorAll('#pantalla [id]')].map(e => e.id); if(new Set(ids).size < ids.length) mal.push(['identificadores repetidos', idDe(d)]);
        const caja = document.getElementById('accion-' + a.id), boton = caja ? caja.querySelector('button') : [...document.querySelectorAll('.accion-directa')].find(b => b.textContent === a.nom);
        if(!boton || a.describe) continue;
        if(caja) caja.querySelectorAll('input,select,textarea').forEach(e => {
          if(e.tagName === 'SELECT') e.selectedIndex = e.options.length > 1 ? 1 + azar(e.options.length - 1) : 0;
          else e.value = e.type === 'date' ? HOY.slice(0, 10) : 'Dato de prueba'; });
        const antes = d.tramite.historial.length; boton.click();
        if(d.tramite.historial.length === antes) continue;
        n++; hechos[a.id] = 1; const r = f(); if(r.mal.length || r.sin.length) mal.push([a.id, perfil.id, r]);
      }
      return {n, pasos: Object.keys(hechos).length, mal}; }""", '(' + COTEJO + ')')
    afirma(not r['mal'] and r['n'] > 100 and r['pasos'] > 12, 'y sigue siendo cierto después de %d pasos al azar, de %d tipos: %s' % (r['n'], r['pasos'], r['mal'][:1]))

    # Todas las que se pueden retirar, se retiran.
    pg.goto(MAQUETA.as_uri()); pg.reload(); pg.wait_for_timeout(400)
    r = pg.evaluate("""() => { const mal = []; let n = 0;
      ['coordinacion_dgiva', 'coordinacion_dgcorenadr'].forEach(id => { cambiaPerfil(id); visibles().filter(d => accionesDe(d).some(a => a.id === 'retirar')).forEach(d => {
        location.hash = '#/expediente/' + idDe(d); muestra(true); const c = document.getElementById('accion-retirar'); c.querySelector('textarea').value = 'Motivo de prueba'; c.querySelector('button').click(); n++;
        if(typeof d.tramite.asignado !== 'string' || !document.getElementById('aviso-accion') || !document.getElementById('aviso-accion').textContent.includes('Quedó registrado')) mal.push([idDe(d), d.tramite.asignado]); }); });
      return {n, mal}; }""")
    afirma(r['n'] > 0 and not r['mal'] and err == [], 'los %d envíos por recibir de los datos de prueba se pueden retirar: %s %s' % (r['n'], r['mal'], err[:1]))
    # El personal entra, sale, cambia de unidad y regresa, mezclado con el trámite.
    r = pg.evaluate("""(cotejo) => { const f = eval(cotejo), mal = [], hechos = {}; let semilla = 11;
      const azar = k => { semilla = (semilla * 16807) % 2147483647; return semilla % k; }, uno = l => l[azar(l.length)];
      const cuenta = k => { hechos[k] = (hechos[k] || 0) + 1; };
      for(let i = 0; i < 500 && !mal.length; i++){
        cambiaPerfil(uno(['coordinacion_dgiva', 'coordinacion_dgcorenadr'])); location.hash = '#/personal'; muestra(true);
        const suyos = PERSONAL.filter(x => x.dg === perfil.area && x.perfil === 'atencion'), de = c => suyos.filter(x => x.cuenta === c), que = azar(6);
        if(que === 0 && de('activa').length){ abreForma({baja: PERSONAL.indexOf(uno(de('activa')))}); document.getElementById('b-motivo').selectedIndex = 1; bajaPersonal(); cuenta('baja'); }
        else if(que === 1){ const x = uno(PERSONAL.filter(p => p.perfil === 'atencion')), n = PERSONAL.length; abreForma({area: ''});
          Object.entries({nombre: x.nombre, correo: x.correo, cargo: 'Función de prueba', area: uno(unidadesDe(perfil.area)).id, perfil: 'atencion'}).forEach(([k, v]) => { document.getElementById('a-' + k).value = v; });
          altaPersonal(); if(PERSONAL.length > n) cuenta('alta'); else cierraForma(); }
        else if(que === 2 && de('baja').length){ const x = uno(de('baja')); reactivaCuenta(PERSONAL.indexOf(x)); if(x.cuenta === 'invitada') cuenta('regreso'); }
        else if(que === 3 && de('invitada').length){ activaCuenta(PERSONAL.indexOf(uno(de('invitada')))); cuenta('entrada'); }
        else { const ds = propias().filter(d => accionesDe(d).some(a => ['asignar', 'reasignar'].includes(a.id))); if(!ds.length) continue; const d = uno(ds), id = accionesDe(d).find(a => ['asignar', 'reasignar'].includes(a.id)).id;
          location.hash = '#/expediente/' + idDe(d); muestra(true); const c = document.getElementById('accion-' + id), s = c.querySelector('select'); if(s.options.length < 2) continue;
          s.selectedIndex = 1 + azar(s.options.length - 1); const para = s.value; c.querySelector('button').click(); cuenta('asignación');
          if(!document.getElementById('aviso-enterados').textContent.includes('Se avisó a') || asignadaDeBaja(d) || d.tramite.asignado !== para) mal.push(['asignación', idDe(d), para]); }
        PERSONAL.forEach(x => { if(registrosDe(x.correo).filter(y => y.cuenta !== 'baja').length > 1) mal.push(['dos cuentas', x.correo]); });
        DENUNCIAS.filter(d => d.tramite.asignado && !cerrada(d)).forEach(d => { const viva = PERSONAL.some(x => x.correo === d.tramite.asignado && x.cuenta === 'activa' && x.dg === d.tramite.area_actual);
          if(viva === asignadaDeBaja(d)) mal.push(['baja mal vista', idDe(d)]); });
        const r = f(); if(r.mal.length || r.sin.length) mal.push(r);
      }
      return {hechos, mal}; }""", '(' + COTEJO + ')')
    afirma(not r['mal'] and len(r['hechos']) == 5 and min(r['hechos'].values()) > 5 and err == [], 'con %s al azar, nadie tiene dos cuentas, lo asignado a quien regresa no se pide reasignar y Pendientes sigue cuadrando: %s %s' % (r['hechos'], r['mal'][:1], err[:1]))

    # ---- 7. Bajas y homónimos ----
    pg.goto(MAQUETA.as_uri()); pg.reload(); pg.wait_for_timeout(400)
    suyas = pg.evaluate("""() => { const x = PERSONAL.find(p => p.correo === 'atencion.a.dgiva@ejemplo.local'); x.cuenta = 'baja'; x.motivo = 'Cambio de área';
      return DENUNCIAS.filter(d => d.tramite.asignado === x.correo && !cerrada(d) && !d.tramite.por_resolver && !porRecibir(d) && d.tramite.area_actual === 'DGIVA').map(idDe); }""")
    ve('coordinacion_dgiva', '#/pendientes/por_asignar')
    en_lista = pg.evaluate("() => [...document.querySelectorAll('#pantalla tbody tr')].filter(tr => tr.innerText.includes('Reasignar a otra persona') && tr.innerText.includes('Te toca')).length")
    r = pg.evaluate(COTEJO)
    afirma(len(suyas) > 0 and en_lista == len(suyas) and r == {'mal': [], 'sin': []}, 'si se da de baja a quien las tenía, sus %d denuncias abiertas pasan a la coordinación para reasignarlas: %s' % (len(suyas), r))
    ve('coordinacion_dgiva', '#/expediente/' + suyas[0])
    afirma('boton-principal' in (pg.get_attribute('#accion-reasignar summary', 'class') or '') and 'Te toca: reasignar' in pg.inner_text('.exp-sigue h3'), 'y su expediente lo pide, con «Reasignar» como botón principal')
    # Cambia de dirección general: la da de alta la otra coordinación, con su misma cuenta.
    n = pg.evaluate("() => PERSONAL.length")
    ve('coordinacion_dgcorenadr', '#/personal')
    def alta(nombre, correo, perfil):
        if not pg.locator('#forma-personal').count(): pg.click('button:has-text("Agregar persona")')
        for k, v in (('nombre', nombre), ('cargo', 'Función de prueba'), ('correo', correo)): pg.fill('#a-' + k, v)
        pg.select_option('#a-area', 'DGCORENADR-26'); pg.select_option('#a-perfil', perfil); pg.click('button:has-text("Enviar invitación")')
        return pg.evaluate("() => document.getElementById('error-personal') ? document.getElementById('error-personal').textContent : document.getElementById('aviso-personal').textContent")
    r = alta('Otra Persona de Prueba', 'atencion.a.dgiva@ejemplo.local', 'atencion')
    afirma('es de la cuenta de Persona de atención A (DGIVA)' in r and pg.evaluate("() => PERSONAL.length") == n, 'el correo de una baja no se da a otra persona: %s' % r)
    dicho = alta('persona de atencion A (DGIVA)', 'Atencion.A.dgiva@ejemplo.local', 'atencion')
    x = pg.evaluate("() => { const l = registrosDe('atencion.a.dgiva@ejemplo.local'); l[1].cuenta = 'activa'; return l; }")
    r = pg.evaluate(COTEJO)
    afirma('Ya había tenido cuenta' in dicho and [(y['dg'], y['cuenta'], y['nombre']) for y in x] == [('DGIVA', 'baja', 'Persona de atención A (DGIVA)'), ('DGCORENADR', 'activa', 'Persona de atención A (DGIVA)')]
           and r == {'mal': [], 'sin': []} and pg.evaluate("(l) => l.every(i => asignadaDeBaja(DENUNCIAS.find(d => idDe(d) === i)))", suyas),
           'quien cambia de dirección general conserva su cuenta y su nombre, no se lleva las denuncias de la anterior y ésta conserva la baja: %s' % r)
    # Quien captura, igual: en la nueva no ve lo que capturó en la anterior.
    pg.evaluate("() => PERSONAL.forEach(p => { if(p.correo.startsWith('capturista.a.')) { p.cuenta = 'baja'; p.motivo = 'Cambio de área'; } })")
    ve('coordinacion_dgcorenadr', '#/personal'); alta('Capturista A (DGIVA)', 'capturista.a.dgiva@ejemplo.local', 'capturista')
    pg.evaluate("() => { registrosDe('capturista.a.dgiva@ejemplo.local')[1].cuenta = 'activa'; }")
    ve('capturista_dgcorenadr', '#/expediente/2026-000103-5')
    r = pg.evaluate("() => [cuentaDe(perfil).correo, visibles().filter(d => d.captura.dg !== 'DGCORENADR').length]"), pg.inner_text('#pantalla')
    afirma(r[0] == ['capturista.a.dgiva@ejemplo.local', 0] and 'no ve la denuncia' in r[1], 'quien captura y cambia de dirección general deja de ver lo que capturó en la anterior: %s' % r[0])
    pg.evaluate("""() => PERSONAL.push({nombre:'Persona de atención A (DGCORENADR)', dg:'DGIVA', area:'DGIVA-05', estructura:false, cargo:'Homónimo de prueba', correo:'homonimo@ejemplo.local', perfil:'atencion', cuenta:'activa'})""")
    def avisos_de(correo): return pg.evaluate("(c) => avisos.filter(a => a.para === c).length", correo)
    otro = 'atencion.a.dgcorenadr@ejemplo.local'
    antes = avisos_de(otro), avisos_de('homonimo@ejemplo.local')
    hace('coordinacion_dgiva', suyas[0][5:], 'reasignar', persona='homonimo@ejemplo.local')
    r = avisos_de(otro) - antes[0], avisos_de('homonimo@ejemplo.local') - antes[1]
    afirma(r == (0, 1) and pg.evaluate("(i) => DENUNCIAS.find(d => idDe(d) === i).tramite.asignado", suyas[0]) == 'homonimo@ejemplo.local', 'con dos personas del mismo nombre, la asignación y el aviso son de la que se eligió: %s' % (r,))
    pg.evaluate("() => PERSONAL.forEach(x => { if(x.dg === 'DGIVA' && x.perfil === 'atencion') x.cuenta = 'baja'; })")
    ve('atencion_dgiva', '#/pendientes')
    r = pg.evaluate("() => [deLaParte('Pendientes').length, visibles().reduce((n, d) => n + accionesDe(d).length, 0)]")
    afirma(r == [0, 0], 'sin nadie con cuenta activa, ese perfil no tiene pendientes ni acciones: %s' % r)
    afirma(err == [], 'sin errores en consola en todo el recorrido: %s' % err[:2])

    # ---- 8. Teléfono ----
    tel = nav.new_context(viewport={'width':360,'height':760}).new_page()
    tel.goto(MAQUETA.as_uri()); tel.wait_for_timeout(400)
    anchos = {}
    for h in ('#/pendientes', '#/seguimiento/en_analisis', '#/avisos', '#/expediente/2026-000103-5'):
        tel.evaluate("(h) => { location.hash = h; }", h); tel.wait_for_timeout(150)
        anchos[h] = tel.evaluate("() => document.documentElement.scrollWidth - innerWidth")
    r = tel.evaluate("""() => { const c = document.getElementById('perfil').getBoundingClientRect(), m = document.querySelector('.ver-como').parentElement.getBoundingClientRect(); return c.right <= m.right + 1 && c.left >= m.left - 1; }""")
    afirma(r, 'el selector «Ver como» cabe en su recuadro')
    afirma(max(anchos.values()) <= 0, 'a 360 px nada se desplaza a lo ancho: %s' % anchos)
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
