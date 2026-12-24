# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: el turnado entre las dos direcciones
   generales y los pasos permitidos entre estados (DEC-270).

   1. La tabla de pasos del documento 22 (§4) es la de la maqueta, y en cada
      estado cada perfil ve solo los pasos que esa tabla le da.
   2. El recorrido, desde las dos direcciones generales: una denuncia se
      recibe, se turna a la otra área, se devuelve con motivo, se recibe, se
      asigna y se comparte; y otra sale de la DGCORENADR y la recibe la DGIVA.
   3. Si las dos la devuelven decide la Oficina de la Secretaría, y el área
      elegida ya no la puede devolver.
   4. De ahí en adelante, cada dato se pide en el paso donde nace, hasta
      concluir; sin un dato no hay paso, y regresar conserva lo anterior.
   5. Todo cierre queda por notificar; lo que rebotó sigue ahí hasta un nuevo
      intento o un cierre con su motivo.
   6. El plazo no se reinicia: los días de cada área suman el total.
   7. En solo consulta no hay acciones ni datos de quien denuncia, tampoco en
      la descarga; y ninguna denuncia cuenta en las dos áreas.
   8. Cada denuncia que ve el área está en «Nuevas» o en una sola lista de
      seguimiento.
   9. El índice lleva a cada sección sin que el encabezado fijo la tape.
  10. En Ubicación, cada dato está con quien lo dio; y los textos de prueba
      concuerdan con la materia.
  11. Lo que halló la revisión independiente (DEC-271): el soporte no se abre
      en solo consulta, regresar quita el aviso, las fechas van en orden, solo
      la Oficina de la Secretaría decide y se le avisa al entrar, se acumula a
      un expediente abierto de la misma área y un envío se puede retirar.
      Tampoco se abren ahí las fotos ni los documentos (DEC-272)."""
import csv, io, json, os, pathlib, re, sys
from personal_maqueta import con_nombres
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent.parent
MAQUETA = RAIZ / 'prototipo' / 'administracion' / 'maqueta-administracion.html'
DATOS = RAIZ / 'prototipo' / 'administracion' / 'denuncias-ficticias.json'
DOC22 = RAIZ / 'documentacion' / '22-bosquejo-modulo-de-administracion.md'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)
# Lo único que la maqueta pide a internet son las tipografías; si no cargan, no
# es un error de la maqueta. Chrome no pone la dirección en el texto del aviso:
# se lee de su ubicación.
TIPOGRAFIAS = ('https://fonts.googleapis.com/', 'https://fonts.gstatic.com/')

datos = con_nombres(json.loads(DATOS.read_text(encoding='utf-8')), MAQUETA)
doc = DOC22.read_text(encoding='utf-8')
tabla = doc[doc.index('| Paso | Desde | A | Quién | Qué se registra |'):]
PASOS = [[c.strip() for c in r.strip('|').split('|')] for r in tabla[:tabla.index('\n\n')].split('\n')[2:]]
# Condiciones que la tabla dice con palabras, calculadas aparte de la maqueta.
def vigente(x): return next((t for t in x['tramite']['turnos'] if t['tipo'] == 'atencion' and t['estado'] in ('por_recibir', 'recibido')), None)
def tiene(x): return vigente(x) is not None and vigente(x)['estado'] == 'recibido'
def ajena(x): return vigente(x) is not None and vigente(x)['origen'] != vigente(x)['area']
def falta_avisar(x):
    t = x['tramite']; n = t['notificacion']
    return t['estado'] in ('resuelta', 'remitida', 'acumulada', 'sin_materia', 'recomendacion') and not (n and n['resultado'] == 'entregado')
SI = {'Confirmar de recibido': lambda x, a: vigente(x) and vigente(x)['estado'] == 'por_recibir',
      'Retirar el envío': lambda x, a: vigente(x) and vigente(x)['estado'] == 'por_recibir' and vigente(x)['origen'] == a and not any(t['estado'] == 'devuelto' for t in x['tramite']['turnos']),
      'Confirmar que se conoce': lambda x, a: any(t['tipo'] == 'conocimiento' and t['estado'] == 'por_recibir' and t['area'] == a for t in x['tramite']['turnos']),
      'Asignar': lambda x, a: tiene(x) and not x['tramite']['asignado'], 'Reasignar': lambda x, a: x['tramite']['asignado'],
      'Returnar a la otra dirección general': lambda x, a: tiene(x) and not ajena(x), 'Devolver a la otra dirección general': lambda x, a: ajena(x),
      'Decidir qué dirección general la atiende': lambda x, a: x['tramite']['por_resolver'],
      'Dar vista a la otra dirección general': lambda x, a: tiene(x) and not any(t['tipo'] == 'conocimiento' for t in x['tramite']['turnos']),
      'Enviar mensaje a la otra dirección general': lambda x, a: x['tramite']['estado'] not in ('remitida', 'concluida', 'acumulada', 'sin_materia', 'recomendacion') and any(t['area'] != x['tramite']['turnos'][0]['origen'] for t in x['tramite']['turnos']),
      'Emitir recomendación': lambda x, a: x['datos'].get('tipo_denunciado') == 'gobierno', 'Corregir el punto del mapa': lambda x, a: tiene(x),
      'Registrar la notificación': lambda x, a: falta_avisar(x), 'Cerrar sin poder notificar': lambda x, a: falta_avisar(x) and x['tramite']['notificacion']}
CONSULTA = {'Confirmar que se conoce', 'Retirar el envío', 'Enviar mensaje a la otra dirección general', 'Descargar la ficha en PDF'}
ROLES = {'atencion': 'Atención', 'coordinacion': 'Coordinación', 'directivos': 'Directivos'}
PERSONALES = ('nombre', 'apellido_paterno', 'correo', 'telefono', 'dom_calle')

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1280,'height':900}, accept_downloads=True).new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    def empieza(): pg.goto(MAQUETA.as_uri() + '#/bandeja'); pg.reload(); pg.wait_for_timeout(400)
    empieza()
    cat = pg.evaluate("""() => ({hoy: HOY, estados: Object.fromEntries(ESTADOS.map(e => [e.id, e.nom])),
      acciones: ACCIONES.map(a => ({nom: a.nom, de: a.de || null, a: a.a || null, regresa: !!a.regresa, roles: a.roles}))})""")
    def ve(perfil, h):
        pg.evaluate("([p, h]) => { document.getElementById('perfil').value = p; cambiaPerfil(p); location.hash = h; muestra(false); }", [perfil, h]); pg.wait_for_timeout(60)
    def abre(perfil, corto): ve(perfil, '#/expediente/2026-' + corto)
    # Los botones van por renglones (DEC-274): se comparan en el orden de la tabla.
    def ofrece(): return pg.evaluate("() => { const v = [...document.querySelectorAll('.accion summary, .accion-directa')].map(s => s.textContent); return ACCIONES.map(a => a.nom).filter(n => v.includes(n)).concat(v.filter(n => !ACCIONES.some(a => a.nom === n))); }")
    def texto(): return pg.inner_text('#pantalla')
    def tramite(corto): return pg.evaluate("(c) => DENUNCIAS.find(d => idDe(d) === '2026-' + c).tramite", corto)
    def hace(accion, **campos):
        """Abre la acción, llena sus campos y la registra; regresa el aviso."""
        directa = pg.locator('.accion-directa', has_text=re.compile('^' + re.escape(accion) + '$'))
        if directa.count():
            directa.click(); pg.wait_for_timeout(60)
            return pg.evaluate("() => (document.getElementById('aviso-accion') || {}).textContent || ''")
        caja = pg.locator('.accion', has=pg.locator('summary', has_text=re.compile('^' + re.escape(accion) + '$')))
        if not caja.evaluate("d => d.open"): caja.locator('summary').click()
        for k, v in campos.items():
            c = caja.locator('[id$="-%s"]:is(input,select,textarea)' % k)
            if c.evaluate("e => e.tagName") == 'SELECT': c.select_option(v)
            else: c.fill(v)
        caja.locator('button').click(); pg.wait_for_timeout(60)
        return pg.evaluate("() => (document.getElementById('aviso-accion') || {}).textContent || ''")
    def listas(perfil):
        ve(perfil, '#/inicio')
        return pg.evaluate("""() => Object.fromEntries([...document.querySelectorAll('.lista-inicio')].map(s =>
          [s.querySelector('h3').textContent.replace(/^\\d+\\s*/, ''), [...s.querySelectorAll('a.folio')].map(a => a.textContent.slice(-8))]))""")

    # ---- 1. La tabla de pasos ----
    def nombres(ids): return 'Cualquiera' if ids is None else {cat['estados'][e] for e in ids}
    def del_doc(v): return 'Cualquiera' if v == 'Cualquiera' else set(v.split(', '))
    malos = [(p[0], a['nom']) for p, a in zip(PASOS, cat['acciones'])
             if p[0] != a['nom'] or del_doc(p[1]) != nombres(a['de']) or set(p[3].split(', ')) != {{'capturista': 'Capturista'}.get(r) or ROLES[r] for r in a['roles']}
             or (a['a'] in cat['estados'] and p[2] != cat['estados'][a['a']]) or (a['regresa'] != (p[2] == 'El anterior')) or (a['a'] is None and not a['regresa'] and not (p[2] == '—' or ', si estaba resuelta' in p[2]))]
    afirma(len(PASOS) == len(cat['acciones']) and not malos, 'los %d pasos de la maqueta son los del documento 22, con sus estados y sus perfiles: %s' % (len(PASOS), malos[:2]))
    malos, vistos = [], set()
    for x in datos:
        ident = x['datos']['folio'].replace('SEDEMA/DEN/', '').replace('/', '-')
        for rol, nom in ROLES.items():
            for area in (('DGIVA', 'DGCORENADR') if rol != 'directivos' else ('',)):
                suya = not area or x['tramite']['area_actual'] in ('', area)
                if not suya and not any(area in (t['area'], t['origen']) for t in x['tramite']['turnos']): continue
                ve(rol + ('_' + area.lower() if area else ''), '#/expediente/' + ident)
                esperado = [p[0] for p in PASOS if nom in p[3].split(', ') and (suya or p[0] in CONSULTA)
                            and (p[1] == 'Cualquiera' or cat['estados'][x['tramite']['estado']] in p[1].split(', ')) and (p[0] not in SI or SI[p[0]](x, area))]
                if ofrece() != esperado: malos.append((ident, rol, area, ofrece(), esperado))
                vistos |= set(esperado)
    afirma(not malos, 'en cada denuncia, cada perfil ve solo los pasos que siguen: %s' % malos[:1])
    afirma('Cambiar el estado' not in vistos and len(vistos) == len(PASOS), 'los datos de prueba enseñan todos los pasos y ninguno permite saltar a cualquier estado: faltan %s' % sorted({p[0] for p in PASOS} - vistos))

    # ---- 2. El recorrido desde la DGIVA ----
    caso, folio = '000103-5', '000103-5'
    abre('coordinacion_dgiva', caso)
    hace('Turnar', area='DGCORENADR')
    e = pg.evaluate("() => ({error: document.getElementById('er-ac-turnar-motivo').textContent, foco: document.activeElement.id, inval: document.activeElement.getAttribute('aria-invalid')})")
    afirma(e['error'] and e['foco'] == 'ac-turnar-motivo' and e['inval'] == 'true' and tramite(caso)['estado'] == 'recibida',
           'sin motivo no se turna: lo dice junto al campo y lleva ahí el foco: %s' % e)
    aviso = hace('Turnar', area='DGCORENADR', motivo='Motivo de prueba uno')
    foco = pg.evaluate("() => document.activeElement.id")
    t = tramite(caso)
    afirma(aviso == 'Quedó registrado: Turnada.' and foco == 'aviso-accion' and t['area_actual'] == 'DGCORENADR' and t['turnos'][-1]['estado'] == 'por_recibir',
           'la DGIVA la turna a la otra área, queda por recibir y el aviso toma el foco: %s' % aviso)
    x = next(d for d in datos if d['datos']['folio'].endswith(caso))
    personales = [x['datos'][k] for k in PERSONALES if x['datos'].get(k)]
    v = texto()
    afirma('Solo consulta: la atiende la DGCORENADR' in v and not any(p in v for p in personales) and ofrece() == ['Retirar el envío', 'Enviar mensaje a la otra dirección general', 'Descargar la ficha en PDF'],
           'quien la envió la conserva en solo consulta, sin datos de quien denuncia, y solo puede retirar el envío o escribirle a la otra área: %s' % ofrece())
    a, b = listas('coordinacion_dgiva'), listas('coordinacion_dgcorenadr')
    afirma(folio in a['Con la otra dirección general'] and folio not in a['Nuevas'] and folio in b['Por recibir'] and folio not in b['Por asignar'],
           'en Inicio, sale de lo pendiente de una y entra a «Por recibir» de la otra')
    abre('coordinacion_dgcorenadr', caso)
    afirma('Asignar' not in ofrece() and 'Motivo de prueba uno' in texto() and personales[0] in texto(), 'la que recibe lee el motivo y ve los datos; antes de confirmar no puede asignar')
    hace('Devolver a la otra dirección general')
    afirma(tramite(caso)['area_actual'] == 'DGCORENADR', 'sin motivo no se devuelve')
    aviso = hace('Devolver a la otra dirección general', motivo='Motivo de prueba dos')
    t = tramite(caso)
    afirma(aviso == 'Quedó registrado: Devuelta a la DGIVA.' and t['area_actual'] == 'DGIVA' and [y['estado'] for y in t['turnos']] == ['devuelto', 'por_recibir'],
           'con motivo, se devuelve a la DGIVA: %s' % aviso)
    abre('coordinacion_dgiva', caso)
    afirma('Motivo de prueba dos' in texto() and 'Asignar' not in ofrece(), 'la DGIVA lee por qué se la devolvieron')
    hace('Confirmar de recibido')
    hace('Asignar', persona='atencion.a.dgiva@ejemplo.local')
    hace('Dar vista a la otra dirección general', motivo='Motivo de prueba tres')
    t = tramite(caso)
    afirma(t['estado'] == 'en_analisis' and t['area_actual'] == 'DGIVA' and t['asignado'] == 'atencion.a.dgiva@ejemplo.local' and t['turnos'][-1]['tipo'] == 'conocimiento',
           'la recibe, la asigna y la comparte, sin dejar de atenderla')
    afirma(folio in listas('coordinacion_dgcorenadr')['Por recibir'], 'la compartida llega a «Por recibir» de la otra área')
    abre('coordinacion_dgcorenadr', caso)
    v = texto()
    afirma('Motivo de prueba tres' in v and not any(p in v for p in personales) and ofrece() == ['Confirmar que se conoce', 'Enviar mensaje a la otra dirección general', 'Descargar la ficha en PDF'],
           'la otra área la consulta sin los datos de quien denuncia y solo confirma que la conoce o escribe: %s' % ofrece())
    hace('Confirmar que se conoce')
    afirma(tramite(caso)['turnos'][-1]['estado'] == 'recibido' and tramite(caso)['area_actual'] == 'DGIVA' and folio not in listas('coordinacion_dgcorenadr')['Por recibir'],
           'al confirmarla sale de «Por recibir» y la sigue atendiendo la DGIVA')

    # Y desde la DGCORENADR.
    abre('coordinacion_dgcorenadr', '000118-3')
    hace('Returnar a la otra dirección general', motivo='Motivo de prueba cuatro')
    abre('coordinacion_dgiva', '000118-3'); hace('Confirmar de recibido'); hace('Asignar', persona='atencion.b.dgiva@ejemplo.local')
    t = tramite('000118-3')
    afirma(t['estado'] == 'en_analisis' and t['area_actual'] == 'DGIVA' and 'Returnada a la DGIVA' in [h.get('hecho') for h in t['historial']],
           'una de la DGCORENADR se returna y la DGIVA la recibe y la asigna')

    # ---- 3. Las dos la devuelven ----
    caso = '000116-7'
    abre('coordinacion_dgcorenadr', caso); hace('Confirmar de recibido'); hace('Devolver a la otra dirección general', motivo='Motivo de prueba cinco')
    abre('coordinacion_dgiva', caso); aviso = hace('Devolver a la otra dirección general', motivo='Motivo de prueba seis')
    t = tramite(caso)
    afirma(t['por_resolver'] and t['area_actual'] == '' and 'resuelve la Oficina de la Secretaría' in aviso
           and not {'Devolver a la otra dirección general', 'Returnar a la otra dirección general'} & set(ofrece()),
           'cada área la devuelve una vez; a la segunda queda por resolver: %s' % aviso)
    abre('directivos', caso); hace('Decidir qué dirección general la atiende', area='DGCORENADR', motivo='Motivo de prueba siete')
    abre('coordinacion_dgcorenadr', caso)
    afirma('Oficina de la Secretaría la asignó a la DGCORENADR' in texto() and 'Confirmar de recibido' in ofrece() and 'Devolver a la otra dirección general' not in ofrece(),
           'la Oficina de la Secretaría decide y el área elegida ya no la devuelve')
    hace('Confirmar de recibido')
    afirma(not {'Devolver a la otra dirección general', 'Returnar a la otra dirección general'} & set(ofrece()), 'tampoco después de recibirla')

    # ---- 4. Hasta concluir ----
    caso = '000103-5'
    abre('atencion_dgiva', caso)
    afirma('Se confirma al admitir' in texto(), 'antes de admitir no hay materia confirmada')
    hace('Admitir', materia='emisiones')
    hace('Programar la visita', fecha='2026-10-20')
    afirma('anterior a hoy' in texto() and tramite(caso)['estado'] == 'admitida', 'no se programa una visita en el pasado')
    hace('Programar la visita', fecha='2026-10-28')
    hace('Registrar la visita practicada', fecha='2026-10-30')
    afirma('posterior a hoy' in texto() and tramite(caso)['estado'] == 'visita_programada', 'ni se registra como practicada una del futuro')
    hace('Registrar la visita practicada', fecha='2026-10-21')
    hace('Iniciar el procedimiento', expediente='EXP-PRUEBA-900')
    abre('coordinacion_dgiva', caso)
    hace('Regresar al estado anterior', motivo='Motivo de prueba ocho')
    t = tramite(caso)
    afirma(t['estado'] == 'visita_practicada' and t['expediente'] == '' and t['visita_practicada'] == '2026-10-21' and any('EXP-PRUEBA-900' in h['nota'] for h in t['historial']),
           'regresar quita el dato de ese paso, no los anteriores, y las actuaciones lo conservan')
    hace('Regresar al estado anterior', motivo='Motivo de prueba nueve')
    afirma(tramite(caso)['estado'] == 'visita_programada', 'y puede regresar otro paso')
    abre('atencion_dgiva', caso)
    hace('Registrar la visita practicada', fecha='2026-10-21'); hace('Iniciar el procedimiento', expediente='EXP-PRUEBA-901')
    abre('coordinacion_dgiva', caso)
    hace('Registrar la resolución', fecha='2026-10-21', sentido='Se acreditó el incumplimiento')
    afirma(caso in listas('coordinacion_dgiva')['Por notificar'], 'resuelta, queda por notificar')
    abre('atencion_dgiva', caso); hace('Registrar la notificación', fecha='2026-10-21', resultado='entregado')
    abre('coordinacion_dgiva', caso); hace('Concluir')
    t = tramite(caso); v = texto()
    afirma(t['estado'] == 'concluida' and all(k in v for k in ('EXP-PRUEBA-901', 'Se acreditó el incumplimiento', '28 oct 2026', '21 oct 2026')) and caso not in listas('coordinacion_dgiva')['Por notificar'],
           'llega a concluida con sus fechas, su expediente y su sentido a la vista')
    afirma(all(h['fecha'] and h['persona'] and h['nota'] for h in t['historial']), 'ninguna actuación sin fecha, persona y nota')

    # ---- 5. Notificación ----
    abre('coordinacion_dgiva', '000130-8')
    afirma('el correo rebotó' in texto() and '000130-8' in listas('coordinacion_dgiva')['Por notificar'], 'la del correo rebotado sigue por notificar')
    abre('coordinacion_dgiva', '000130-8'); hace('Registrar la notificación', fecha='2026-10-21', resultado='rebotado')
    afirma('000130-8' in listas('coordinacion_dgiva')['Por notificar'] and tramite('000130-8')['estado'] == 'resuelta', 'si vuelve a rebotar, sigue ahí')
    abre('coordinacion_dgiva', '000130-8'); hace('Cerrar sin poder notificar', motivo='Motivo de prueba diez')
    afirma('000130-8' not in listas('coordinacion_dgiva')['Por notificar'] and tramite('000130-8')['estado'] == 'concluida', 'y sale con un cierre justificado')
    abre('coordinacion_dgiva', '000110-0'); hace('Concluir sin materia', motivo='Motivo de prueba once')
    afirma('000110-0' in listas('coordinacion_dgiva')['Por notificar'], 'un cierre sin materia también queda por notificar')
    antes = pg.evaluate("() => diasHabiles(DENUNCIAS.find(d => idDe(d) === '2026-000109-2'))")
    abre('coordinacion_dgiva', '000109-2'); hace('Registrar la notificación', fecha='2026-10-21', resultado='entregado')
    t = tramite('000109-2')
    afirma(t['estado'] == 'sin_materia' and '000109-2' not in listas('coordinacion_dgiva')['Por notificar']
           and pg.evaluate("() => diasHabiles(DENUNCIAS.find(d => idDe(d) === '2026-000109-2'))") == antes, 'al notificarla conserva su cierre y sus días al cierre')

    # ---- Remisión y acumulación ----
    abre('coordinacion_dgcorenadr', '000138-1')
    afirma('Para remitir a la PROFEPA: 5 días hábiles' in texto(), 'lo que va a la PROFEPA corre contra cinco días')
    hace('Asignar', persona='atencion.a.dgcorenadr@ejemplo.local')
    valor = pg.evaluate("() => document.getElementById('ac-remitir-autoridad').value")
    hace('Remitir a otra autoridad', oficio='OFICIO-PRUEBA-900', motivo='Motivo de prueba doce')
    afirma(valor == 'PROFEPA' and tramite('000138-1')['estado'] == 'remitida' and 'OFICIO-PRUEBA-900, a PROFEPA' in texto(), 'se remite con su oficio, y la autoridad ya viene puesta')
    abre('coordinacion_dgiva', '000112-6'); hace('Acumular a otro expediente', principal='SEDEMA/DEN/2026/999999-9', motivo='Motivo de prueba')
    afirma(tramite('000112-6')['estado'] == 'en_analisis' and 'otro expediente abierto que atienda la DGIVA' in texto(), 'no se acumula a un folio que no existe')
    hace('Acumular a otro expediente', principal='SEDEMA/DEN/2026/000131-6', motivo='Motivo de prueba')
    afirma(tramite('000112-6')['acumulada_en'] == 'SEDEMA/DEN/2026/000131-6', 'y sí a uno que existe')
    abre('coordinacion_dgiva', '000104-3'); hace('Turnar', punto='10, 10', area='DGIVA', motivo='Motivo de prueba')
    afirma(tramite('000104-3')['estado'] == 'por_ubicar', 'sin un punto dentro de la Ciudad no se turna lo que llegó sin punto')
    hace('Turnar', punto='19.43, -99.13', area='DGIVA', motivo='Motivo de prueba')
    afirma(tramite('000104-3')['estado'] == 'turnada' and tramite('000104-3')['turnos'][-1]['estado'] == 'recibido' and '19.43, -99.13' in texto(), 'con punto se turna, y a la propia área queda recibida')

    # ---- 6, 7 y 8. Sobre lo que dejó el recorrido y sobre los datos ----
    def invariantes(cuando):
        r = pg.evaluate("""() => DENUNCIAS.filter(d => tramosDeArea(d).reduce((a, t) => a + t.dias, 0) !== diasHabiles(d) || tramosDeArea(d).some(t => t.dias < 0)).map(idDe)""")
        afirma(not r, '%s: los días de cada área suman el plazo total: %s' % (cuando, r[:3]))
        malos = []
        for perfil in ('coordinacion_dgiva', 'coordinacion_dgcorenadr', 'atencion_dgiva', 'atencion_dgcorenadr'):
            l = listas(perfil)
            etapas = ['Nuevas', 'Por resolver', 'En análisis', 'Admitidas y en visita', 'En procedimiento', 'Resueltas', 'Cerradas', 'Con la otra dirección general']
            juntas = sorted(f for e in etapas for f in l[e])
            todas = sorted(pg.evaluate("() => visibles().map(d => d.datos.folio.slice(-8))"))
            if juntas != todas: malos.append((perfil, set(juntas) ^ set(todas)))
        afirma(not malos, '%s: cada denuncia que ve el área está en «Nuevas» o en una sola lista de seguimiento: %s' % (cuando, malos[:1]))
        dobles = pg.evaluate("""() => { const de = p => { cambiaPerfil(p); return propias().filter(d => d.tramite.area_actual).map(idDe); };
          const a = de('coordinacion_dgiva'), b = de('coordinacion_dgcorenadr'); return [a.filter(x => b.includes(x)).length, a.length + b.length, DENUNCIAS.filter(d => d.tramite.area_actual).length]; }""")
        afirma(dobles[0] == 0 and dobles[1] == dobles[2], '%s: el tablero no cuenta una denuncia en las dos áreas: %s' % (cuando, dobles))
    invariantes('después del recorrido')
    empieza()
    invariantes('con los datos de prueba')
    ve('coordinacion_dgiva', '#/bandeja/compartidas'); ve('coordinacion_dgiva', '#/busqueda')
    pg.fill('#f-motivo', 'Motivo de prueba')
    with pg.expect_download() as d: pg.click('text=Descargar con datos personales (CSV)')
    filas = list(csv.reader(io.StringIO(pathlib.Path(d.value.path()).read_bytes().decode('utf-8-sig'))))
    f = {r[0][-8:]: r[12:] for r in filas[1:]}
    afirma(f['000116-7'] == ['Solo consulta'] * 3 and f['000117-5'] == ['Solo consulta'] * 3 and '@ejemplo.local' in f['000114-2'][1],
           'la descarga con datos personales no los trae de lo que solo se consulta: %s' % sorted(f))
    abre('coordinacion_dgcorenadr', '000116-7')
    filas = pg.evaluate("() => [...document.querySelectorAll('.tabla-turnos tbody tr, .tabla-turnos tfoot tr')].map(r => [r.cells[0].firstChild.textContent, r.cells[r.cells.length - 1].textContent])")
    afirma([r[0] for r in filas] == ['Antes de turnar', 'DGIVA', 'DGCORENADR', 'Total desde la recepción'] and sum(int(r[1]) for r in filas[:-1]) == int(filas[-1][1]) and 'EN LA DGCORENADR' in texto().upper(),
           'el expediente dice los días de cada área y el total: %s' % filas)

    # ---- 9. El índice (M1) ----
    malos = []
    for ancho, alto in ((1280, 900), (1440, 720), (1100, 800), (900, 1000), (360, 760)):
        pg.set_viewport_size({'width': ancho, 'height': alto})
        for perfil, c in (('coordinacion_dgcorenadr', '000116-7'), ('coordinacion_dgiva', '000101-9'), ('atencion_dgiva', '000130-8')):
            abre(perfil, c)
            for n in range(1, 7):
                r = pg.evaluate("""(n) => { [...document.querySelectorAll('.ir-a')][n - 1].click();
                  const e = document.querySelector('.exp-encabezado'), t = document.querySelector('#exp-sec-' + n + ' h3').getBoundingClientRect();
                  const fijo = getComputedStyle(e).position === 'sticky' ? e.getBoundingClientRect().bottom : 0;
                  return [t.top >= fijo, t.bottom <= innerHeight, document.activeElement.textContent[0] === String(n)]; }""", n)
                if not all(r): malos.append((ancho, c, n, r))
    pg.set_viewport_size({'width': 1280, 'height': 900})
    afirma(not malos, 'desde el índice, el título de cada sección queda a la vista, debajo del encabezado fijo: %s' % malos[:3])

    # ---- 11. La revisión independiente (DEC-271) ----
    empieza()
    abre('coordinacion_dgiva', '000117-5')
    v = texto(); pg.evaluate("() => { abreSoporte('2026-000117-5'); abreArchivo('2026-000117-5', 0); }")
    afirma(pg.locator('.archivo-soporte, .archivo-ev').count() == 0 and not pg.evaluate("() => document.getElementById('visor').open") and 'un soporte de la captura y 3 archivos de quien denuncia. Solo los abre' in v
           and not any(a['name'] in v for a in next(d for d in datos if d['datos']['folio'].endswith('000117-5'))['archivos']),
           'en solo consulta no se abre ningún archivo, ni desde el visor, y se dice cuántos hay y por qué')
    abre('coordinacion_dgcorenadr', '000117-5')
    afirma(pg.locator('.archivo-soporte').count() == 1 and pg.locator('.archivo-ev').count() == 3, 'y el área que la atiende sí los abre')
    abre('coordinacion_dgiva', '000130-8'); hace('Regresar al estado anterior', motivo='Motivo de prueba')
    hace('Registrar la resolución', fecha='2026-10-21', sentido='Otro sentido')
    afirma(tramite('000130-8')['notificacion'] is None and 'Cerrar sin poder notificar' not in ofrece() and '000130-8' in listas('coordinacion_dgiva')['Por notificar'],
           'resuelta otra vez, el intento anterior no sirve para cerrarla sin avisar')
    abre('coordinacion_dgiva', '000134-0'); hace('Concluir'); hace('Regresar al estado anterior', motivo='Motivo de prueba')
    afirma(tramite('000134-0')['estado'] == 'notificada' and tramite('000134-0')['notificacion']['resultado'] == 'entregado', 'y al regresar a «Notificada» el aviso entregado se conserva')
    abre('coordinacion_dgiva', '000131-6'); hace('Registrar la notificación', fecha='2026-09-13', resultado='entregado')
    a = tramite('000131-6')['estado'] == 'resuelta' and 'anterior a la resolución' in texto()
    abre('atencion_dgcorenadr', '000117-5'); hace('Registrar la visita practicada', fecha='2026-09-30')
    b = tramite('000117-5')['estado'] == 'visita_programada' and 'anterior a la admisión' in texto()
    abre('coordinacion_dgiva', '000125-8'); hace('Registrar la resolución', fecha='2026-09-21', sentido='Otro sentido')
    c = tramite('000125-8')['estado'] == 'en_procedimiento' and 'anterior al inicio del procedimiento' in texto()
    abre('coordinacion_dgiva', '000109-2'); hace('Registrar la notificación', fecha='2026-10-10', resultado='entregado')
    e = tramite('000109-2')['notificacion'] is None
    afirma(a and b and c and e, 'ninguna fecha puede ser anterior a la del paso del que depende: %s' % [a, b, c, e])
    ve('directivos', '#/bandeja')
    afirma('1 denuncia espera su decisión' in texto(), 'la Oficina de la Secretaría lo ve al entrar')
    pg.click('text=Ver por resolver'); pg.wait_for_timeout(60)
    afirma('000111-8' in texto() and 'espera su decisión' not in texto(), 'y el aviso la lleva a la vista')
    pg.evaluate("() => { PERSONAL.find(x => x.perfil === 'directivos').area = 'Dirección general de prueba'; }")
    abre('directivos', '000111-8'); a = ofrece(); ve('directivos', '#/bandeja'); b = texto()
    pg.evaluate("() => { PERSONAL.find(x => x.perfil === 'directivos').area = OFICINA; }")
    afirma('Decidir qué dirección general la atiende' not in a and 'espera su decisión' not in b, 'un directivo de una dirección general no decide entre las dos: %s' % a)
    for folio, que in (('2026/000109-2', 'cerrado'), ('2026/000117-5', 'de la otra área')):
        abre('coordinacion_dgiva', '000112-6'); hace('Acumular a otro expediente', principal='SEDEMA/DEN/' + folio, motivo='Motivo de prueba')
        afirma(tramite('000112-6')['estado'] == 'en_analisis', 'no se acumula a un expediente ' + que)
    abre('coordinacion_dgiva', '000112-6'); antes = tramite('000112-6'); hace('Returnar a la otra dirección general', motivo='Motivo de prueba')
    hace('Retirar el envío', motivo='Motivo de prueba catorce'); t = tramite('000112-6')
    afirma(all(t[k] == antes[k] for k in ('estado', 'area_actual', 'asignado')) and len(t['turnos']) == len(antes['turnos']) and 'Motivo de prueba catorce' in texto()
           and '000112-6' not in listas('coordinacion_dgcorenadr')['Por recibir'], 'un envío retirado vuelve a como estaba y queda en las actuaciones')
    abre('coordinacion_dgiva', '000104-3'); hace('Turnar', punto='19.43, -99.13', area='DGCORENADR'); hace('Retirar el envío', motivo='Motivo de prueba')
    t = tramite('000104-3')
    afirma(t['estado'] == 'por_ubicar' and not t['punto'] and not t['area_actual'] and not t['turnos'], 'también el primer turno, y vuelve a estar por ubicar')
    abre('coordinacion_dgcorenadr', '000116-7'); hace('Confirmar de recibido'); abre('coordinacion_dgiva', '000116-7')
    afirma('Retirar el envío' not in ofrece(), 'recibida, ya no se retira')
    abre('coordinacion_dgcorenadr', '000116-7'); hace('Devolver a la otra dirección general', motivo='Motivo de prueba')
    afirma('Retirar el envío' not in ofrece(), 'ni se retira una devolución')
    invariantes('después de regresar y retirar')
    empieza()
    v = {a: len(listas('coordinacion_' + a)['Vencidas']) for a in ('dgiva', 'dgcorenadr')}
    afirma(v['dgiva'] == v['dgcorenadr'], 'las vencidas de prueba se reparten entre las dos áreas: %s' % v)
    pg.set_viewport_size({'width': 390, 'height': 844}); ve('atencion_dgiva', '#/inicio')
    alto = pg.evaluate("() => Math.min(...[...document.querySelectorAll('.lista-inicio a.folio')].map(a => a.getBoundingClientRect().height).filter(Boolean))")
    grupo = pg.evaluate("() => [...document.querySelectorAll('.listas-inicio')].findIndex(g => [...g.querySelectorAll('h3')].some(h => /Nuevas/.test(h.textContent)))")
    pg.set_viewport_size({'width': 1280, 'height': 900})
    afirma(alto >= 44 and grupo == 1, 'en el teléfono los folios de Inicio miden al menos 44 px, y para atención «Nuevas» es seguimiento: %s' % [alto, grupo])

    # ---- 10. Ubicación y textos de prueba ----
    malos = []
    for x in datos:
        ident = x['datos']['folio'].replace('SEDEMA/DEN/', '').replace('/', '-')
        ve('directivos', '#/expediente/' + ident)
        g = pg.evaluate("""() => [...document.querySelectorAll('.ubicacion-rejilla h4')].map(h => [h.textContent, [...h.nextElementSibling.querySelectorAll('dt')].map(t => t.textContent)])""")
        persona, sistema = set(g[0][1]), set(g[1][1])
        if [y[0] for y in g] != ['Lo que dijo quien denuncia', 'Lo que calculó el sistema'] or not {'Referencias', 'Alcaldía de la dirección'} <= persona \
           or not {'Coordenadas', 'Tipo de suelo', 'Origen de la ubicación'} <= sistema or ('Área que atiende' in sistema) != bool(x['datos'].get('lat')) or persona & sistema: malos.append((ident, g))
    afirma(not malos, 'en Ubicación, lo que dijo la persona va aparte de lo que calculó el sistema: %s' % malos[:1])
    por_materia = {}
    for x in datos: por_materia.setdefault(x['datos']['materia'], set()).add(x['datos']['otras_pruebas'])
    pruebas = [p for s in por_materia.values() for p in s]
    afirma(all(len(s) == 1 for s in por_materia.values()) and len(set(pruebas)) == len(pruebas), 'cada materia trae sus propias pruebas, no las de otra')
    giros = {(x['datos']['materia'], x['datos'].get('tipo_estab_otro') or x['datos']['tipo_estab']) for x in datos if x['datos'].get('es_estab') == 'si'}
    afirma(('descargas', 'Lavandería o tintorería') in giros and ('verificacion', 'Verificentro') in giros and not any(m == 'verificacion' and g != 'Verificentro' for m, g in giros),
           'y el giro del establecimiento es el de lo que se denuncia: %s' % sorted(giros))
    afirma(all(('la alcaldía ' + (x['datos'].get('alcaldia') or x['datos']['alcaldia_dir'])) in x['datos']['gestiones'] for x in datos if x['datos'].get('gestiones')),
           'las gestiones previas nombran a la alcaldía del lugar')

    # ---- Teléfono ----
    tel = nav.new_context(viewport={'width':360,'height':760}).new_page()
    tel.goto(MAQUETA.as_uri() + '#/bandeja'); tel.wait_for_timeout(400)
    anchos = []
    for perfil, h in (('coordinacion_dgiva', '#/inicio'), ('coordinacion_dgcorenadr', '#/expediente/2026-000116-7'), ('directivos', '#/expediente/2026-000111-8')):
        tel.evaluate("([p, h]) => { cambiaPerfil(p); location.hash = h; muestra(false); document.querySelectorAll('details').forEach(d => { d.open = true; }); }", [perfil, h]); tel.wait_for_timeout(100)
        anchos.append(tel.evaluate("() => document.documentElement.scrollWidth - innerWidth"))
    afirma(max(anchos) <= 0, 'a 360 px, con todo abierto, no hay desplazamiento horizontal: %s' % anchos)
    afirma(err == [], 'sin errores en consola: %s' % err[:2])
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
