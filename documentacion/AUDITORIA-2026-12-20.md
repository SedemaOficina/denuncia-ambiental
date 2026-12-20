# Auditoría del 20 de diciembre de 2026 · el proyecto contra las skills actualizadas

**Auditado:** commit `732b111` («Versión 38 · Validación DGIVA», DEC-261), rama `main`, más el cambio sin guardar en la computadora de Liber (un párrafo del 10 de diciembre en la bitácora del documento 11).
**Pedido por:** Liber Saltijeral, el 20 de diciembre: «actualicé mis skills [...] ¿podrías correr una auditoría para detectar que todo está actualizado, implementar lo que haga falta?».
**Alcance:** sólo lo que cambió desde la auditoría del 20 de octubre (`AUDITORIA-2026-10-20.md`), en los dos sentidos: (1) las reglas que entraron a las skills después del 22 de octubre —interfaz §8 (8 dic), conexión con Claude e instrucciones (14 dic), menú lateral estándar (16 dic), contexto entre pantallas C7 (13 dic), excepciones del trámite C8 (19 dic), limpieza de texto y rango de fechas (construir 4.9 y 4.10), aprendizajes, `producto-sedema` (18 dic), `proyecto-sia` y el Estándar de formularios 1.9.1 (19 dic)—, y (2) lo que el proyecto agregó después de esa auditoría y por eso nadie ha auditado: la maqueta del módulo de administración y el modo captura (DEC-242 a DEC-261). Lo ya abierto en la auditoría de octubre no se repite (regla 12).

---

## 1. Veredicto

| Etapa | Veredicto |
|---|---|
| Fase 1, maqueta del formulario (en cierre) | **Lista con reservas**: las tres de octubre, que dependen de otras áreas (fundamento de plásticos, P-02, OBS-0024). Esta auditoría no agrega ninguna que detenga el cierre |
| Maqueta del módulo, antes de la sesión con la DGIVA y la DGCORENADR | **Lista con reservas**: llevar a la sesión MA-14 (corregir un dato después de enviado) y MA-15 (menú lateral estándar) |
| Versión funcional en el SIA (fase 4) | **No lista**, como se esperaba: faltaban en el documento 20 la limpieza de texto, el rango de fechas, el modo captura por sesión y la forma del paquete del SIA. Ya están (SIA-30 a SIA-33) |

## 2. Resumen ejecutivo

El proyecto está sano: las 56 baterías siguen en verde (1 899 comprobaciones) y la revisión de 123 estados de pantalla no encontró desborde, texto aplastado ni errores de consola. Lo que las skills nuevas detectan **no está en el código del formulario, sino alrededor**: tareas del servidor que no estaban anotadas, un trámite que sólo prevé el camino feliz, y piezas institucionales (ficha de producto, indicador, aprendizajes) que el proyecto no tenía porque nació antes de esas reglas.

No hay hallazgos críticos. Uno alto (C8-01: después de enviada, casi ningún dato tiene salida si alguien se equivocó), cuatro medios, cinco bajos y dos informativos.

**Se corrigió en esta misma sesión todo lo que no cambia pantalla** (DEC-262): documento 20, documento 22, CLAUDE.md, el generador del documento 10 y el registro de aprendizajes. **Lo que cambia pantalla queda en «Para decidir»** (§8), porque cada cambio visible obliga a una versión nueva y a informar a la DGIVA (DEC-230).

## 3. Cobertura

| Auditoría | Estado | Cómo | Hallazgos | Calif. |
|---|---|---|---|---|
| A1 Pruebas existentes | Hecha | Cadena completa en Linux con Chromium (Chrome 1xx) y Poppler/qpdf; 5 min 59 s | 0 | 5 |
| A3 Construcción | Hecha | Cadena de seis guiones; `git status` antes y después | 1 baja (A3-01) | 4 |
| B1/B4 Pantallas y teléfono | Hecha | Guion de la regla 22 en 8 perfiles × sus pantallas × 3 anchos (390, 1280, 1920): 117 estados de la maqueta y 6 del formulario (normal y modo captura) | 1 informativa (B4-01) | 5 |
| C6 Textos (interfaz 8.4) | Hecha | Búsqueda de «sólo», trato y frases que suponen al lector | 1 baja (C6-01) | 4 |
| C7 Contexto entre pantallas | En parte | Entradas por dirección (`#/expediente/<folio>`, `?modo=captura`) | 1 media (C7-01) | 4 |
| C8 Excepciones del trámite | Hecha, sobre documentos | Matriz dato × escenario contra el documento 22 y la maqueta | 1 alta (C8-01) | 2 |
| D1 Documentos | Hecha | Documento 20 contra construir 4.9 y 4.10 y contra `proyecto-sia` | 1 media (D1-01) | 4 |
| F1 Reglas comunes (`reglas-sedema`) | Hecha | §1, §2, §3.9, §5 | 1 baja (F1-01) | 4 |
| G1 Identidad | Hecha | Logotipo contra `activos-sedema`; tipografías | 1 baja (G1-01) | 4 |
| G2 Componentes compartidos | Hecha | Estándar de formularios 1.9.1 (`auditar-campos`), barra lateral | 1 media (G2-01), 1 baja (G2-02) | 4 |
| Producto (`producto-sedema`) | Hecha | Ficha 01 contra plantilla de ficha, nivel A, cumplimiento esencial | 1 media (P-01) | 3 |
| SIA (`proyecto-sia`) | En parte | Versión en pantalla, `VERSION`, decisiones del SIA | 1 informativa (S-01) | — |

No aplican hoy: las auditorías de base de datos, cuentas, seguridad del servidor y paquete del SIA, porque el proyecto no tiene servidor; quedan para la fase 4.

## 4. Las 10 de mayor prioridad

1. C8-01 · Corregir un dato después de enviado (llevarlo a la sesión con las áreas).
2. C7-01 · El modo captura se abre desde la dirección (ya es SIA-32).
3. D1-01 · Limpieza de texto y rango de fechas en el servidor (ya son SIA-30 y SIA-31).
4. P-01 · Ficha de producto: dueño, nivel, indicador y línea base.
5. G2-01 · Menú lateral estándar en el pase de diseño (MA-15).
6. G2-02 · SIA-19 no nombraba el Estándar de formularios ni la ruta (corregido).
7. F1-01 · Sin registro de aprendizajes ni referencia a las skills (corregido).
8. C6-01 · «sólo» con tilde en 67 textos de pantalla.
9. G1-01 · Logotipo compuesto con el del SIA.
10. A3-01 · El documento 10 cambiaba de fecha sin cambiar (corregido).

## 5. Hallazgos completos

Totales: crítica 0 · alta 1 · media 4 · baja 5 · informativa 2.

### 5.1 Alto

#### C8-01 · Después de enviada la denuncia, casi ningún dato tiene salida si alguien se equivocó
- **Gravedad:** Alta para la etapa de diseño del módulo · **Prioridad:** 1 · **Esfuerzo:** M (diseño) / L (construcción).
- **Dónde:** `documentacion/22-bosquejo-modulo-de-administracion.md`, §3.3 «Acciones»; maqueta, expediente.
- **Qué pasa.** La única corrección prevista es la del punto del mapa, «con la ubicación original conservada». Matriz dato × escenario:

  | Dato | Rectificación (la persona pide) | Error del personal | Desistimiento | Documento con error | Cambio en la vida real |
  |---|---|---|---|---|---|
  | Punto y alcaldía | Resuelto (corregir el punto) | Resuelto | — | Acuse con punto viejo: sin salida | — |
  | Nombre, domicilio y correo de quien denuncia | **Sin salida** | **Sin salida** (capturista) | — | Acuse: sin salida | **Sin salida** (cambia de domicilio y ahí se notifica) |
  | Materia y área que recibe | — | Returnar existe; reclasificar materia, **sin salida** | — | — | — |
  | Estado del expediente | — | **Sin salida** para revertir un cambio hecho por error | — | — | — |
  | La denuncia completa | — | — | **Sin salida** (no hay registro de desistimiento) | — | — |
  | Acuse | — | — | — | Se pierde: la consulta por folio (SIA-27) no ofrece volver a descargarlo | — |

- **Consecuencia.** Se notifica el resultado en un domicilio equivocado sin forma de corregirlo con constancia; un estado mal puesto obliga a parchar la base a mano, sin rastro.
- **Evidencia.** Documento 22, línea 139 (acciones); búsqueda de «rectific», «desist», «reposici», «error de captura» en los documentos 05 y 22: cero resultados.
- **Corrección propuesta.** Una sola acción «Corregir un dato» con motivo, valor anterior conservado y registro en actuaciones; revertir estado sólo con coordinación; desistimiento como actuación; acuse descargable desde la consulta por folio. Qué prevén la ley de datos personales y el procedimiento de denuncia lo confirma la unidad jurídica: **no se cita artículo** porque no se verificó en esta auditoría.
- **Listo cuando:** la matriz no tiene celdas «Sin salida» en datos que salen en el acuse o deciden el resultado, y la maqueta muestra la acción con su registro.
- **Estado:** Decide el dueño con las áreas. Anotado como MA-14 en el documento 22.

### 5.2 Medios

#### C7-01 · El modo captura se activa con `?modo=captura` en la dirección pública
- **Dónde:** `prototipo/prototipo-denuncia-ambiental-sedema.html`:1061.
- **Qué pasa.** `captura:/[?&]modo=captura(&|$)/.test(location.search)`. En el prototipo es correcto (no hay cuentas), pero el documento 20 no decía que en el sistema eso debe salir de la sesión. La regla 8.10.2 («el perfil sale del servidor, nunca de la URL») aplica igual a un modo.
- **Corrección hecha:** SIA-32 en el documento 20. **Listo cuando:** en el sistema, la dirección con `?modo=captura` no abre la captura sin sesión de capturista.
- **Estado:** Para el SIA.

#### D1-01 · El documento 20 no pedía limpiar el texto ni validar el rango de las fechas en el servidor
- **Dónde:** documento 20, §2 (29 tareas; ninguna menciona espacios, NFC ni rango de fechas).
- **Qué pasa.** Construir 4.9 (limpieza de todo texto al guardar) y 4.10 (cada fecha con su rango) son reglas de todos los sistemas. La captura por personal transcribe y pega de correos y PDF: es justo el caso que esas reglas resuelven, y la detección de duplicados (SIA-26) depende de que el mismo nombre se guarde igual.
- **Corrección hecha:** SIA-30 y SIA-31. **Estado:** Para el SIA.

#### P-01 · La ficha del proyecto no tiene dueño con nombre, nivel, indicador ni línea base
- **Dónde:** `documentacion/01-ficha-del-proyecto.md` (secciones 1 a 7).
- **Qué pasa.** `producto-sedema` clasifica este sistema en el **nivel A** (ciudadano y con datos personales), que exige todo: ficha con dueño del proceso con nombre y puesto, indicador de éxito con línea base, mapa del proceso actual y propuesto, criterios de aceptación, cumplimiento esencial (aviso de privacidad, sistema de datos personales, registro de trámites ante la ADIP, serie documental) y medición de impacto. El proyecto tiene mucho de eso disperso (acta de la DGIVA, criterios de salida del documento 11, base histórica del documento 17), pero no la ficha, el indicador ni la línea base. **Lo que no se midió antes no se puede presumir después.**
- **Corrección propuesta.** Entrevista de producto con Liber (ronda 0 de `producto-sedema`), que llena la ficha; la línea base sale del documento 17. No se hizo aquí porque la skill pide entrevista, no suposición.
- **Estado:** Decide el dueño (§8, punto 1).

#### G2-01 · La maqueta tiene su propio menú y la cuenta fuera de él, y ya existe el menú lateral estándar
- **Dónde:** maqueta, `.menu` (líneas 106-109): menú horizontal guinda con 9 pantallas; cuenta en la esquina superior derecha (DEC-260).
- **Qué pasa.** Desde el 16 de diciembre, `reglas-sedema` (interfaz §8.10) pide que un sistema con menú use `estandares-sia/barra-lateral` y que la cuenta viva en el menú. La maqueta es anterior y su menú es horizontal, así que la regla no la obliga en sentido estricto; pero el pase de diseño (DEC-255) es el momento de adoptarlo, y adoptarlo cambia DEC-260.
- **Estado:** Decide el dueño. Anotado como MA-15.

### 5.3 Bajos

#### A3-01 · Correr la cadena sin cambios dejaba modificado el documento 10
- `generar_doc10.py` ponía la fecha de hoy en cada corrida. **Corregido:** sólo escribe si el contenido cambió. Comprobado: dos corridas seguidas, `git status` limpio.

#### F1-01 · Sin registro de aprendizajes, sin referencia a las skills y un cambio sin guardar desde el 10 de diciembre
- No existía `APRENDIZAJES.md`; CLAUDE.md no decía qué skills aplican; en la computadora de Liber, un párrafo de la bitácora llevaba diez días sin commit (`reglas-sedema` 3.9). **Corregido:** `documentacion/APRENDIZAJES.md` con cuatro entradas, sección «Skills que aplican» en CLAUDE.md y el párrafo guardado en el commit de esta auditoría.

#### G2-02 · SIA-19 no nombraba el Estándar de formularios ni la ruta de migración
- La decisión de construir sobre el estándar en la fase 4 estaba sólo en la bitácora del 2 de octubre. `auditar-campos` del estándar 1.9.1 da «0 campos»: el prototipo no usa su contrato (`data-campo`), tiene 91 manejadores en línea, 31 `style=`, 10 `@media max-width` y carga Leaflet y tipografías de terceros (SIA-17). Es lo esperado: `formulario-sia` §6.4 dice que un prototipo de validación no se migra antes de su fase. **Corregido:** SIA-19 nombra el estándar, su versión y la ruta B.

#### C6-01 · «sólo» con tilde en los textos de pantalla
- 44 apariciones en el formulario y 23 en la maqueta; interfaz 8.4.3 pide «solo» sin tilde. Es un cambio visible: **Decide el dueño** (§8, punto 3).

#### G1-01 · El logotipo es una composición con el del SIA, no el archivo de `activos-sedema`
- `insumos/logo-gobierno-sedema-sia.png` (1914 × 150) agrega el logotipo del Sistema de Información Ambiental al institucional; la regla pide descargar siempre `Logotipo_SEDEMA_rgb (1).png` (3829 × 771) y no sustituirlo. No es un logo «aproximado», es otra composición. **Decide el dueño** (§8, punto 4).

### 5.4 Informativos

- **B4-01 ·** A 390 px, el botón flotante del panel de validación tapa la esquina derecha del campo que queda al fondo de la pantalla (visto en «Número de volante o folio de origen», modo captura). El panel se retira en el sistema (SIA-18).
- **S-01 ·** `proyecto-sia` pide «Versión de prueba 0.N» desde un archivo `VERSION` hasta instalar en el SIA; el proyecto usa «Versión 38 · Validación DGIVA» porque así se informa a la DGIVA (DEC-230). No se cambia ahora; queda en SIA-33 para la versión funcional.

## 6. Verificado sin hallazgos

- 56 baterías, 1 899 comprobaciones, todo en verde (281 sobre la versión publicada), igual que el 22 de octubre.
- 117 estados de la maqueta (8 perfiles, cada uno con sus pantallas, a 390, 1280 y 1920 px) y 6 del formulario: sin desplazamiento horizontal, sin texto aplastado, sin errores de página. Los encimados que reportó el guion se revisaron con captura: eran falsos (filtros dentro de un desplegable cerrado; teléfonos del pie que se parten en dos renglones), salvo B4-01.
- Ningún botón «Aceptar»; botones ocupados con `aria-disabled`; sin selectores `#id`; `prefers-reduced-motion` presente; textos largos que crecen solos; menú de la maqueta a 44 px; la bandeja tiene orden («Más recientes primero»).
- El formulario no lleva el perfil ni el expediente en la dirección de forma insegura más allá de C7-01; el expediente por dirección (`#/expediente/<folio>`) respeta el perfil (lleva a la primera pantalla permitida si no le corresponde).

## 7. Contradicciones entre documentos

- CLAUDE.md y los documentos escriben «sólo»; interfaz 8.4.3 pide «solo» en pantalla. En documentos internos no hay regla; en pantalla, ver §8.3.
- `proyecto-sia` y `reglas-sedema` mandan documentos internos a `docs/`; aquí `docs/` se publica. Se resolvió con `documentacion/` y quedó como aprendizaje.

## 8. Para decidir (dueño)

1. **¿Hacemos la entrevista de producto para la ficha de nivel A?** Opciones: (a) sí, ahora, unos 20 minutos en cuatro rondas, y la línea base sale del documento 17; (b) después de la sesión con las áreas. **Recomendación: (a)**, porque la línea base debe medirse antes de que el sistema cambie el proceso.
2. **MA-15: ¿la maqueta adopta el menú lateral estándar en el pase de diseño?** (a) sí, y la cuenta pasa a la cabeza del menú (cambia DEC-260); (b) se queda el menú propio. **Recomendación: (a).** Costo: medio día dentro del pase de diseño, que ya está previsto.
3. **«solo» sin tilde en pantalla:** (a) se cambia en la próxima versión visible, junto con otros cambios; (b) se cambia ya, como «Versión 39», y se informa a la DGIVA; (c) no se cambia en el prototipo y se aplica en la versión funcional. **Recomendación: (a).** Costo: una corrida de búsqueda y reemplazo con revisión, y ajuste de baterías que comparen textos.
4. **Logotipo:** (a) se conserva la composición con el SIA y se pide subirla a `activos-sedema` para que sea la fuente; (b) se usa el institucional de `activos-sedema`, sin el SIA. **Recomendación: (a)**, si la Oficina de la Secretaría quiere que el SIA firme sus sistemas; la regla se cumple teniendo una sola fuente.

**Respuestas del dueño (20 dic 2026).** (1) Sin entrevista de producto por ahora: el bloque 2 queda en espera. (2) Sí, y desde ya: la maqueta usa el menú lateral estándar con la cuenta al pie (DEC-263). (3) Sí, ya: «solo» sin tilde en pantalla, «Versión 39» (DEC-264). (4) Se conserva la composición con el SIA y se subió a `activos-sedema` como `Logotipo_SEDEMA_SIA_rgb.png`; la barra de la maqueta usa el logotipo oficial de `activos-sedema` (DEC-263).

## 9. Fallas de componentes compartidos

Ninguna del Estándar de formularios ni de la barra lateral. Las propuestas a las skills están en §17.

## 10. No verificable desde aquí

- Lector de pantalla, iPhone y Android físicos, Firefox y Safari, mapa con teselas reales: como en octubre.
- Las pruebas corrieron en Linux, no en la computadora de Liber (Windows). Mismo resultado en número de comprobaciones.
- Fundamentos jurídicos de MA-14: no se verificaron artículos; ninguno se cita.

## 11. Plan de corrección en bloques

| Bloque | Qué | Estado |
|---|---|---|
| 1 | Documentos y proceso sin cambio de pantalla: documento 20 (SIA-19, SIA-30 a SIA-33), documento 22 (MA-14, MA-15), CLAUDE.md, APRENDIZAJES, generador del documento 10, bitácora pendiente del 10 dic | **Hecho** (DEC-262), sin cambio de versión |
| 2 | Entrevista de producto y ficha de nivel A | En espera: el dueño la pospuso (§8.1) |
| 3 | Sesión con la DGIVA y la DGCORENADR: MA-14 junto con las demás preguntas (MA-15 ya resuelta, DEC-263) | Espera a las áreas |
| 4 | Pase de diseño de la maqueta (DEC-255); la barra lateral ya está (DEC-263) | Después del bloque 3 |
| 5 | Próxima versión visible del formulario: «solo» y logotipo según §8.3 y §8.4 | Hecho: «Versión 39» (DEC-264); logotipo en `activos-sedema` y menú lateral adelantado (DEC-263) |

## 12. Pruebas que deben quedar permanentes

- El guion de pantallas de esta auditoría (perfiles × pantallas × anchos), con `checkVisibility()`, como batería de la serie «cada versión» de la maqueta, al hacer el pase de diseño.
- Una comprobación de que dos corridas seguidas de la cadena no cambian ningún archivo versionado.

## 13. Criterios de salida

| Criterio | Cumple |
|---|---|
| Baterías en verde | Cumple |
| Sin hallazgos críticos | Cumple |
| Altos con decisión o plan | Cumple: C8-01 va a la sesión con las áreas como MA-14 |
| Huellas sin cambios durante la auditoría | No aplica: se auditó sobre una copia y se corrigió en la misma sesión por instrucción de Liber |

## 14. Calendario

- Auditoría completa antes de la versión funcional (fase 4), con `proyecto-sia/lista-verificacion.md`.
- C7 y C8 otra vez después de la sesión con las áreas.
- Revisión de pantallas en variantes en cada versión de la maqueta.

## 15. Método

Un solo revisor, con segunda pasada propia (regla 11). Copia del repositorio en un contenedor Linux; Chromium; Playwright para Python; Poppler y qpdf; Node 22; Estándar de formularios 1.9.1 clonado de `SedemaOficina/estandares-sia`. Línea base y resultado final: 1 899 comprobaciones en verde.

## 16. Qué sigue

Contestar los cuatro puntos de «Para decidir». Lo más valioso es el primero: la ficha con su línea base, antes de que el sistema cambie el proceso.

## 17. Aprendizajes para las skills

Cuatro, en `documentacion/APRENDIZAJES.md`: el generador que cambiaba la fecha sin cambio (regla nueva, `reglas-sedema` construir §5); los desplegables cerrados en la revisión de encimados (corrige `auditoria-profesional` regla 22); los modos internos que se activan por la dirección (amplía interfaz §8.10.2); y `docs/` como carpeta publicada (corrige `proyecto-sia` y aprendizajes).
