# -*- coding: utf-8 -*-
"""El modo revisión de la DGIVA, apagado (DEC-290, que modifica DEC-153, DEC-155 y DEC-156).

   Se vigila que:
   1. Ni el artefacto ni la versión publicada traen el panel, la dirección de
      la hoja de Google ni el permiso para llamarla.
   2. Quien abra una liga de revisión vieja ve el formulario de siempre, que
      funciona y no llama a la hoja.
   3. Lo que alguien dejó sin enviar en su navegador no se borra.
   4. El Apps Script (revision/Codigo.gs), que se conserva por si se vuelve a
      encender, valida la palabra de la liga, exige nombre, no duplica un
      reintento y neutraliza fórmulas.
   La hoja real nunca se toca: toda llamada a script.google.com se intercepta."""
import os, pathlib, sys, json, subprocess, shutil
AQUI = pathlib.Path(os.path.abspath(__file__)).parent
RAIZ = AQUI.parent
RUTA = pathlib.Path(os.environ.get('ARTEFACTO', RAIZ / 'artefacto.html'))
DOCS = RAIZ.parent / 'docs' / 'index.html'
TMP  = AQUI / '_pagina26.html'
GS   = RAIZ.parent / 'revision' / 'Codigo.gs'
CHROMIUM = os.environ.get('CHROMIUM')  # sin la variable, Playwright usa el Chromium que él mismo instala
from playwright.sync_api import sync_playwright
FUENTE = RUTA.read_text(encoding='utf-8')
TMP.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' + FUENTE + '</body></html>', encoding='utf-8')
EXTERNO = ('ERR_TUNNEL_CONNECTION_FAILED','net::ERR_','Failed to load resource')
LIGA = '?revision=k7pmq4xz2abc'
fallos, notas = [], []
def afirma(c, m): (notas if c else fallos).append(('OK  ' if c else 'FALLA ') + m)

# ---- 1. No queda nada en el código ----
for nombre, texto in (('el artefacto', FUENTE), ('la versión publicada', DOCS.read_text(encoding='utf-8'))):
    afirma('script.google' not in texto, 'en %s no está la dirección de la hoja ni el permiso para llamarla' % nombre)
    afirma('iniciaRevision' not in texto and 'rev-panel' not in texto, 'en %s no queda el panel de observaciones' % nombre)

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=CHROMIUM)
    ctx = nav.new_context(viewport={'width':1200,'height':900})
    llamadas = []
    ctx.route('https://script.google.com/**', lambda r: (llamadas.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    err = []
    pg.on('console', lambda m: err.append(m.text) if m.type=='error' and not any(x in m.text for x in EXTERNO) else None)
    pg.on('pageerror', lambda e: err.append('pageerror: '+str(e)))

    # ---- 2. Una liga vieja abre el formulario de siempre ----
    pg.goto(TMP.as_uri()); pg.wait_for_timeout(500)
    normal = pg.inner_text('body')
    pg.evaluate("() => localStorage.setItem('sedema.revision.obs', '[{\"observacion\":\"sin enviar\"}]')")
    pg.goto(TMP.as_uri() + LIGA); pg.wait_for_timeout(500)
    afirma(pg.inner_text('body') == normal and 'Observar' not in normal, 'una liga de revisión vieja muestra lo mismo que la dirección normal')
    pg.evaluate("() => { cargaEscenario('urbano'); irA(6); }"); pg.wait_for_timeout(300)
    afirma(pg.locator('.rev-bloque').count() > 0, 'y el paso de revisión de la denuncia se dibuja completo')
    pg.evaluate("() => abrePrivacidad()"); pg.wait_for_timeout(100)
    abierta = pg.evaluate("() => !!ventanaAbierta()")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    afirma(abierta and not pg.evaluate("() => !!ventanaAbierta()"), 'las ventanas abren y cierran con Escape')
    afirma(not llamadas, 'nada llama a la hoja de Google: %s' % llamadas)

    # ---- 3. Lo que quedó sin enviar en un navegador se conserva ----
    afirma('sin enviar' in (pg.evaluate("() => localStorage.getItem('sedema.revision.obs')") or ''), 'una observación sin enviar no se borra del navegador')
    afirma(not err, 'sin errores propios en consola: %s' % err[:3])
    nav.close()

# ---- 4. El Apps Script, contra una hoja simulada ----
NODE = shutil.which('node')
if not GS.exists():
    afirma(False, 'existe revision/Codigo.gs')
elif not NODE:
    notas.append('NOTA sin node: no se simula el Apps Script')
else:
    SIM = r"""
const fs = require('fs'); const vm = require('vm');
function Hoja(){ this.d = []; }
Hoja.prototype.getLastRow = function(){ return this.d.length; };
Hoja.prototype.appendRow = function(f){ this.d.push(f.slice()); };
Hoja.prototype.getRange = function(r, c, nr, nc){ const h = this; return {
  getValues(){ return h.d.slice(r-1, r-1+nr).map(f => f.slice(c-1, c-1+nc).map(v => v === undefined ? '' : v)); },
  getValue(){ return h.d[r-1][c-1]; },
  createTextFinder(t){ return { matchEntireCell(){ return this; }, findNext(){
    for(let i = 0; i < nr; i++) if(String(h.d[r-1+i][c-1]) === t) return { getRow(){ return r+i; } }; return null; } }; } }; };
const obs = new Hoja(); obs.d = [['ID']];
const props = {};
const ctx = {
  SpreadsheetApp: { getActive: () => ({ getSheetByName: n => n === 'Observaciones' ? obs : null }) },
  PropertiesService: { getScriptProperties: () => ({ getProperty: k => props[k] || null, setProperty: (k, v) => { props[k] = v; } }) },
  LockService: { getScriptLock: () => ({ waitLock(){}, releaseLock(){} }) },
  Utilities: { formatDate: (d) => d.toISOString().slice(0,10).replace(/-/g,'') },
  ContentService: { MimeType: { JSON: 'json' }, createTextOutput: t => ({ setMimeType(){ return t; } }) },
  Logger: { log(){} }, console
};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), ctx);
const post = o => JSON.parse(ctx.doPost({ postData: { contents: JSON.stringify(o) } }));
const get = p => JSON.parse(ctx.doGet({ parameter: p }));
const r = {};
r.sinLiga = post({ accion: 'guardar', palabra: '', obs: { revisor: 'Ana', observacion: 'x' } });
props.PALABRA = 'k7pmq4xz2abc';
r.malaPalabra = post({ accion: 'guardar', palabra: 'otra-palabra', obs: { revisor: 'Ana', observacion: 'x' } });
r.sinNombre = post({ accion: 'guardar', palabra: 'k7pmq4xz2abc', obs: { revisor: ' ', observacion: 'x' } });
r.vacia = post({ accion: 'guardar', palabra: 'k7pmq4xz2abc', obs: { revisor: 'Ana Prueba', observacion: '  ' } });
r.uno = post({ accion: 'guardar', palabra: 'k7pmq4xz2abc', obs: { uid: 'u1', revisor: '  Ana   Prueba ', area: 'DGIVA', observacion: '=HYPERLINK("x")', tipo: 'Quitar', pantalla: 'Portada' } });
r.repetida = post({ accion: 'guardar', palabra: 'k7pmq4xz2abc', obs: { uid: 'u1', revisor: 'Ana Prueba', observacion: 'otra vez' } });
r.dos = post({ accion: 'guardar', palabra: 'k7pmq4xz2abc', obs: { uid: 'u2', revisor: 'Luis', observacion: 'De otro' } });
r.filas = obs.d.length - 1;
r.formula = obs.d[1][11];
r.estado = obs.d[1][15];
r.revisor = obs.d[1][2];
r.lista = get({ accion: 'lista', palabra: 'k7pmq4xz2abc' });
r.listaMala = get({ accion: 'lista', palabra: 'nada' });
r.accion = get({});
console.log(JSON.stringify(r));
"""
    sim = AQUI / '_simula26.js'; sim.write_text(SIM, encoding='utf-8')
    p = subprocess.run([NODE, str(sim), str(GS)], capture_output=True, text=True, timeout=30)
    sim.unlink()
    if p.returncode != 0:
        afirma(False, 'el Apps Script corre en la simulación: %s' % p.stderr[-400:])
    else:
        r = json.loads(p.stdout)
        afirma(r['sinLiga']['error'] == 'clave', 'Apps Script: sin liga generada no acepta nada')
        afirma(r['malaPalabra'] == {'ok': False, 'error': 'clave'}, 'Apps Script: rechaza una liga que no es la vigente')
        afirma(r['sinNombre']['error'] == 'nombre' and r['vacia']['error'] == 'vacia', 'Apps Script: exige nombre y observación')
        afirma(r['uno'] == {'ok': True, 'id': 'OBS-0001'} and r['dos']['id'] == 'OBS-0002', 'Apps Script: numera OBS-0001, OBS-0002')
        afirma(r['repetida'].get('repetida') and r['repetida']['id'] == 'OBS-0001' and r['filas'] == 2, 'Apps Script: un reintento con el mismo uid no se duplica')
        afirma(r['formula'].startswith("'="), 'Apps Script: un texto que empieza con = no se vuelve fórmula')
        afirma(r['estado'] == 'Pendiente' and r['revisor'] == 'Ana Prueba', 'Apps Script: la fila nace Pendiente y con el nombre limpio')
        afirma(len(r['lista']['observaciones']) == 2 and 'uid' not in r['lista']['observaciones'][0], 'Apps Script: lista las de todo el equipo, sin el identificador interno')
        afirma(r['listaMala']['error'] == 'clave' and r['accion']['error'] == 'accion', 'Apps Script: sin la liga vigente o sin acción no entrega nada')

TMP.unlink(missing_ok=True)
print('\n'.join(notas))
if fallos:
    print('\n'.join(fallos)); print('\n%d FALLAS' % len(fallos)); sys.exit(1)
print('\nTODAS LAS PRUEBAS PASAN (%d)' % len(notas))
