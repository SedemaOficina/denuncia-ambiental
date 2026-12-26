# -*- coding: utf-8 -*-
"""Maqueta del módulo de administración: el personal de cada dirección general
   (DEC-252) con los puestos de estructura fijos del SIGO (DEC-274).

   1. Solo coordinación tiene la pantalla «Personal»; cada una ve solo a la
      gente y las unidades de su dirección general, y administración ve las
      dos, sin poder cambiar nada.
   2. La estructura es fija: 12 unidades en la DGIVA y 28 en la DGCORENADR,
      sin campos para renombrarlas; solo se dice quién ocupa cada puesto. La
      titular de la dirección general la da de alta el SIA.
   3. El alta de un puesto pide nombre, correo y perfil; la de apoyo, además,
      unidad —de la lista— y función. Sin un dato no hay alta: se dice cuál y
      el foco va a ese campo. Dos personas no comparten correo.
   4. El alta manda una invitación; mientras la persona no entra, no cuenta
      entre las activas. Se puede reenviar y cancelar.
   5. La baja pide motivo, no borra y avisa lo que hay que reasignar. Una
      dirección general no se queda sin coordinación activa, y un puesto no
      tiene dos titulares.
   6. En teléfono no hay desplazamiento horizontal; sin errores en consola."""
import json, os, pathlib, sys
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


def lee(pg, tarjeta):
    return pg.evaluate("(t) => [...document.querySelectorAll('#' + t + ' tbody tr')].map(tr => [...tr.children].map(c => c.innerText.trim()))", tarjeta)
def aviso(pg): return pg.inner_text('#aviso-personal')
def error(pg): return [pg.inner_text('#error-personal'), pg.evaluate("() => document.activeElement.id")]
def cuantas(pg): return pg.evaluate("() => PERSONAL.length")
def boton(pg, quien, texto):
    pg.locator('#pantalla tbody tr', has_text=quien).locator('button', has_text=texto).click(); pg.wait_for_timeout(60)
def llena(pg, **v):
    for k, x in v.items():
        c = pg.locator('#a-' + k)
        if c.evaluate("e => e.tagName") == 'SELECT': c.select_option(x)
        else: c.fill(x)
def invita(pg): pg.click('button:has-text("Enviar invitación")'); pg.wait_for_timeout(60)
APOYO = dict(nombre='Fulana de Prueba Alta', area='DGIVA-06', cargo='Función nueva de prueba', correo='fulana.alta@ejemplo.local', perfil='atencion')

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    pg = nav.new_context(viewport={'width':1280,'height':900}).new_page()
    err = []
    pg.on('console', lambda x: err.append(x.text) if x.type == 'error' and not (x.location or {}).get('url', '').startswith(TIPOGRAFIAS) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: ' + str(e)))
    pg.goto(MAQUETA.as_uri()); pg.wait_for_timeout(500)
    inicial = pg.evaluate("() => JSON.parse(JSON.stringify(PERSONAL))")
    est = pg.evaluate("() => ESTRUCTURA")
    def abre(perfil):
        pg.evaluate("(p) => { cambiaPerfil(p); location.hash = '#/personal'; }", perfil); pg.wait_for_timeout(120)

    # ---- 1. Quién la tiene ----
    tienen = pg.evaluate("() => PERFILES.filter(p => p.pantallas.indexOf('personal') >= 0).map(p => p.rol)")
    afirma(tienen == ['coordinacion', 'coordinacion'], 'solo las dos coordinaciones tienen la pantalla «Personal»: %s' % tienen)
    pg.evaluate("() => { cambiaPerfil('atencion_dgiva'); location.hash = '#/personal'; }"); pg.wait_for_timeout(120)
    afirma(pg.inner_text('#pantalla h2') != 'Personal', 'atención no entra a «Personal»: la dirección lleva a su primera pantalla')

    # ---- 2. La estructura, fija ----
    malos = []
    for dg, otra, n in (('DGCORENADR', 'DGIVA', 28), ('DGIVA', 'DGCORENADR', 12)):
        abre('coordinacion_' + dg.lower())
        filas = lee(pg, 't-estructura'); apoyo = lee(pg, 't-apoyo')
        if len(filas) != n or [f[0].split('\n')[0] for f in filas] != [u['nom'] for u in est if u['dg'] == dg]: malos.append((dg, len(filas)))
        for x in inicial:
            esta = any(x['nombre'] == f[1].split('\n')[0] for f in filas) if x['estructura'] else any(x['nombre'] == f[0].split('\n')[0] for f in apoyo)
            if esta != (x['dg'] == dg): malos.append((dg, x['nombre']))
    afirma(not malos, 'cada coordinación ve su estructura completa, su personal y a nadie más: %s' % malos[:3])
    afirma(len({u['id'] for u in est}) == 40 and all(u['id'].startswith(u['dg']) for u in est) and not any('@' in u['nom'] for u in est),
           'el catálogo tiene 40 unidades con clave única y ninguna persona')
    afirma(pg.locator('#t-estructura input').count() == 1 and pg.locator('#t-estructura select').count() == 0 and 'La da de alta el SIA' in lee(pg, 't-estructura')[0][4],
           'los puestos no se pueden renombrar ni cambiar de tipo, y a la titular de la dirección general la da de alta el SIA')
    pg.fill('#b-unidad', 'juridicos')
    afirma(pg.locator('#t-estructura tbody tr:visible').count() == 1, 'la búsqueda encuentra la unidad sin acentos')

    # ---- 3. Las formas ----
    abre('coordinacion_dgiva')
    afirma(pg.locator('#forma-personal').count() == 0, 'la forma no aparece hasta que se pide')
    def etiquetas(): return pg.evaluate("() => [...document.querySelectorAll('#forma-personal .campo')].map(c => c.querySelector('label').control ? c.querySelector('label').textContent : null)")
    boton(pg, 'JUD de Procedimientos Jurídicos', 'Dar de alta')
    a = etiquetas(); foco = pg.evaluate("() => document.activeElement.classList.contains('titulo-forma')")
    pg.click('button:has-text("Cancelar")')
    pg.click('button:has-text("Agregar persona")'); b = etiquetas()
    afirma(a == ['Nombre completo', 'Correo institucional', 'Perfil'] and foco and b == ['Nombre completo', 'Unidad de la que depende', 'Función', 'Correo institucional', 'Perfil'],
           'el puesto pide nombre, correo y perfil; el apoyo, además, unidad y función: %s' % [a, b])
    op = pg.evaluate("() => [[...document.querySelectorAll('#a-area option')].filter(o => o.value).length, [...document.querySelectorAll('#a-perfil option')].filter(o => o.value).map(o => o.value)]")
    afirma(op == [12, ['capturista', 'atencion', 'coordinacion']], 'la unidad se elige del catálogo y los perfiles son los tres que da una coordinación: %s' % op)
    malos = []
    for k, nom in zip(('nombre', 'area', 'cargo', 'correo', 'perfil'), b):
        llena(pg, **dict(APOYO, **{k: ''})); invita(pg)
        r = error(pg)
        if cuantas(pg) != len(inicial) or nom not in r[0] or r[1] != 'a-' + k or pg.get_attribute('#a-' + k, 'aria-invalid') != 'true': malos.append((k, r))
    afirma(not malos, 'sin un dato no hay alta: se dice cuál y el foco va a ese campo: %s' % malos)
    llena(pg, **dict(APOYO, correo='esto no es correo')); invita(pg); r1 = error(pg)
    llena(pg, correo=inicial[1]['correo'].upper()); invita(pg); r2 = error(pg)
    afirma(cuantas(pg) == len(inicial) and 'no es válido' in r1[0] and 'Ya hay una persona con ese correo' in r2[0] and r2[1] == 'a-correo',
           'un correo que no es correo no pasa, y dos personas no lo comparten, sin importar mayúsculas: %s' % [r1, r2])

    # ---- 4. La invitación ----
    llena(pg, **APOYO); invita(pg)
    nueva = pg.evaluate("() => PERSONAL[PERSONAL.length - 1]")
    afirma(nueva == dict(APOYO, dg='DGIVA', estructura=False, cuenta='invitada') and 'Se envió la invitación a Fulana de Prueba Alta' in aviso(pg)
           and pg.evaluate("() => document.activeElement.id") == 'aviso-personal', 'el alta queda en su dirección general, con la invitación enviada, y lo dice: %s' % nueva)
    ACT = "() => activas('DGIVA', 'atencion').map(x => x.nombre)"
    antes = 'Fulana de Prueba Alta' in pg.evaluate(ACT)
    boton(pg, 'Fulana de Prueba Alta', 'Enviar de nuevo'); otra = aviso(pg)
    boton(pg, 'Fulana de Prueba Alta', 'Simular que entró')
    afirma(not antes and 'otra invitación' in otra and 'Fulana de Prueba Alta' in pg.evaluate(ACT), 'mientras no entra no recibe asignaciones; al entrar, sí')
    afirma(pg.evaluate("() => bitacora.some(b => b.que.indexOf('Da de alta a Fulana de Prueba Alta (Atención, DGIVA)') === 0)"), 'la bitácora lo registra')
    boton(pg, 'JUD de Procedimientos Jurídicos', 'Dar de alta')
    llena(pg, nombre='Mengano de Prueba', correo='mengano@ejemplo.local', perfil='atencion'); invita(pg)
    x = pg.evaluate("() => PERSONAL[PERSONAL.length - 1]")
    fila = next(f for f in lee(pg, 't-estructura') if f[0].startswith('JUD de Procedimientos Jurídicos'))
    afirma(x['estructura'] and x['area'] == 'DGIVA-04' and x['cargo'] == 'Titular' and fila[3] == 'Invitación enviada', 'quien ocupa un puesto queda en él, con su cuenta por activar: %s' % fila)
    boton(pg, 'JUD de Procedimientos Jurídicos', 'Cancelar invitación')
    afirma(any(f[0].startswith('Mengano de Prueba') and f[3] == 'Invitación cancelada' for f in lee(pg, 't-bajas')), 'la invitación se puede cancelar y queda registrada')

    # ---- 5. La baja ----
    b = next(x for x in inicial if x['dg'] == 'DGIVA' and x['perfil'] == 'atencion' and x['nombre'].endswith('B (DGIVA)'))
    abiertas = sum(x['tramite']['asignado'] == b['nombre'] and x['tramite']['estado'] not in CIERRAN for x in datos)
    boton(pg, b['nombre'], 'Dar de baja')
    pg.click('#forma-personal button:has-text("Dar de baja")'); r = error(pg)
    pg.select_option('#b-motivo', 'Cambio de área'); pg.click('#forma-personal button:has-text("Dar de baja")'); pg.wait_for_timeout(60)
    baja = next(f for f in lee(pg, 't-bajas') if f[0].startswith(b['nombre']))
    afirma('motivo' in r[0] and r[1] == 'b-motivo' and baja[3] == 'Cambio de área' and abiertas > 0 and ('Tenía %d denuncias abiertas asignadas' % abiertas) in aviso(pg)
           and b['nombre'] not in pg.evaluate(ACT), 'la baja pide motivo, no borra y avisa las %d denuncias que hay que reasignar' % abiertas)
    boton(pg, 'JUD de Seguimiento Técnico', 'Dar de alta')
    llena(pg, nombre='Zutana de Prueba', correo='zutana@ejemplo.local', perfil='atencion'); invita(pg)
    boton(pg, b['nombre'], 'Volver a invitar')
    afirma('ya tiene titular' in aviso(pg), 'un puesto no tiene dos titulares: %s' % aviso(pg))
    coord = next(x for x in inicial if x['dg'] == 'DGIVA' and x['perfil'] == 'coordinacion')
    boton(pg, coord['nombre'], 'Dar de baja'); pg.select_option('#b-motivo', 'Cambio de área'); pg.click('#forma-personal button:has-text("Dar de baja")')
    afirma('sin coordinación activa' in error(pg)[0] and pg.evaluate("() => activas('DGIVA', 'coordinacion').length") == 1, 'la única coordinación activa no se puede dar de baja')
    pg.click('button:has-text("Agregar persona")')
    llena(pg, **dict(APOYO, nombre='Otra Coordinación de Prueba', correo='otra.coordinacion@ejemplo.local', perfil='coordinacion')); invita(pg)
    boton(pg, 'Otra Coordinación de Prueba', 'Simular que entró')
    boton(pg, coord['nombre'], 'Dar de baja'); pg.select_option('#b-motivo', 'Cambio de área'); pg.click('#forma-personal button:has-text("Dar de baja")'); pg.wait_for_timeout(60)
    afirma(any(f[0].startswith(coord['nombre']) for f in lee(pg, 't-bajas')) and pg.text_content('.sb-cuenta-nombre') == 'Otra Coordinación de Prueba',
           'con otra coordinación activa, la primera sí se puede dar de baja')

    # ---- 1. Administración ve todo, sin cambiar nada ----
    pg.evaluate("() => { cambiaPerfil('administracion'); location.hash = '#/administracion'; }"); pg.wait_for_timeout(150)
    adm = pg.evaluate("""() => { const t = document.querySelector('[aria-label="Personal registrado"]');
      return {filas: [...t.querySelectorAll('tbody tr')].map(tr => [...tr.children].map(c => c.innerText.trim())), botones: document.querySelectorAll('#pantalla table button').length,
        unidades: ['DGIVA', 'DGCORENADR'].map(d => document.querySelectorAll('[aria-label="Unidades de la ' + d + '"] tbody tr').length)}; }""")
    afirma(len(adm['filas']) == cuantas(pg) and adm['botones'] == 0 and adm['unidades'] == [12, 28]
           and ['Fulana de Prueba Alta', 'DGIVA', 'JUD de Seguimiento a Denuncias', 'Función nueva de prueba', 'fulana.alta@ejemplo.local', 'Atención', 'Activa'] in adm['filas'],
           'administración ve al personal y las dos estructuras, sin botones para cambiarlas: %s' % adm['unidades'])
    afirma(err == [], 'sin errores en consola: %s' % err[:2])

    # ---- 6. Teléfono ----
    tel = nav.new_context(viewport={'width':360,'height':760}).new_page()
    tel.goto(MAQUETA.as_uri()); tel.wait_for_timeout(400)
    tel.evaluate("() => { cambiaPerfil('coordinacion_dgcorenadr'); location.hash = '#/personal'; abreForma({area:''}); }"); tel.wait_for_timeout(200)
    afirma(tel.evaluate("() => document.documentElement.scrollWidth - innerWidth") <= 0, 'a 360 px no hay desplazamiento horizontal, tampoco con la forma abierta')
    nav.close()

print('\n'.join(notas)); print()
if fallos:
    print('\n'.join(fallos)); sys.exit(1)
print('TODAS LAS PRUEBAS PASAN (%d)' % len(notas))
