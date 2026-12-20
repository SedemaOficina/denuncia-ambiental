# Formulario web de Denuncia Ambiental · Variantes del formulario

**Versión:** 2.0 · 20 de diciembre de 2026
**Generado automáticamente** de las estructuras `BIFURCACIONES` y `ESCENARIOS` del prototipo, que son las mismas que gobiernan el panel de validación. Documento y comportamiento no pueden discrepar.

El formulario no es un camino único: hay **dieciocho puntos donde cambia de forma** según lo que se responde. Este documento los enumera y describe los doce escenarios que el panel de validación carga con un toque, para recorrer cada rama sin capturar todo a mano.

---

## 1. Puntos de bifurcación

| Paso | Qué se responde | Opciones | Cómo cambia el formulario |
|---|---|---|---|
| 0 | **Modo captura por personal (panel de validación)** | Encendido · Apagado | Encendido, la portada se vuelve el paso de recepción —canal, fecha y hora de recepción original, folio de origen y quién recibió—; el paso 4 exige el soporte según el canal; el correo y el domicilio pueden no venir y quedan anotados como no proporcionados; no hay prueba de humanidad ni límite de envíos, y el acuse dice cómo se entrega (AD-03). |
| 1 | **Qué se denuncia** | 19 materias · 7 supuestos de otra autoridad | Elegir una materia avanza al paso 2. Elegir un supuesto de otra autoridad detiene el flujo y muestra a dónde acudir. |
| 2 | **¿El lugar tiene calle y número?** | Sí · No | «Sí» pide calle, número exterior, entre qué calles, colonia, alcaldía y código postal; el punto en el mapa es opcional y, sin él, la Secretaría ubica el lugar con la dirección. «No» pide el nombre del lugar y el punto en el mapa, obligatorio. |
| 2 | **¿El predio se identifica por manzana y lote?** | Sí · No | Solo con calle y número. «Sí» pide manzana y lote, obligatorios. |
| 2 | **Dónde cae el punto (cruce espacial)** | Suelo urbano · AVA · ANP local · ANP federal con convenio · ANP federal sin convenio · Suelo de conservación · Fuera de la Ciudad | Determina el área que atiende y el contenido de la ficha. En un ANP federal la recibe la DGCORENADR y la remite a la PROFEPA. Fuera de la Ciudad bloquea el avance. |
| 3 | **Cuando se denuncia un vehículo contaminante** | Vehículo · Otra materia | Solo con vehículo se pregunta si es transporte público de pasajeros, de carga, particular o no se sabe. |
| 3 | **¿Los hechos ocurren dentro de un establecimiento?** | Sí · No | «Sí» muestra tipo de establecimiento y nombre comercial, y preselecciona «Una empresa o negocio» en la pregunta siguiente, donde se puede cambiar. Si después se responde «No», la propuesta se retira; lo que la persona eligió ella misma se conserva (DEC-238). |
| 3 | **Tipo de establecimiento** | 18 giros · Otro | «Otro» abre un campo de texto para especificarlo. |
| 3 | **¿Quién es responsable de los hechos?** | Persona · Empresa · Autoridad · No lo sé | Cambia por completo el bloque de responsables. «Autoridad» pide el ámbito; «No lo sé» abre lo que se ha observado de quien lo hace. La ruta del artículo 331 se dice en el acuse (DEC-212). |
| 3 | **Ámbito de la autoridad señalada** | Gobierno de la Ciudad · Alcaldía · Federal · Otra · No lo sé | Con un ámbito se pregunta «¿Cuál?», con sugerencias del catálogo del ámbito cuando lo hay, y el área o persona servidora pública, los dos opcionales. «No lo sé» no los pregunta: la Secretaría identifica la autoridad al turnar (DEC-202). |
| 3 | **¿Conoces la fecha en que ocurrió o inició?** | Sí · No | «Sí» pide la fecha, que puede ser aproximada; una fecha posterior a hoy muestra un aviso para verificarla. «No» no la pide. El formulario no menciona plazos (DEC-138). |
| 3 | **¿Ya reportaste ante otra autoridad?** | Sí · No | «Sí» abre «Gestiones previas», opcional. |
| 5 | **¿Con qué identidad se presenta?** | Escribir los datos · Denuncia anónima | Con datos, se piden nombre, teléfono, correo y domicilio para notificaciones. La anónima no pide nombre ni domicilio; exige un correo para notificaciones y ofrece el teléfono como opcional. |
| 5 | **Denuncia de ruido presentada con datos** | Ruido con datos · Otro caso | Solo en ruido y con datos se pregunta si acepta que la medición se haga desde su domicilio; en ruido anónima se avisa que no podrá medirse desde su casa. |
| 5 | **¿Vive fuera de la Ciudad de México?** | Casilla sin marcar · marcada | Sin marcar: alcaldía en lista, colonia del catálogo y código postal de la Ciudad. Marcada: entidad federativa en lista, municipio y colonia escritos, y cualquier código postal de cinco dígitos. |
| 5 | **¿Tu domicilio se identifica por manzana y lote?** | Sí · No | «Sí» pide manzana y lote del domicilio, obligatorios. |
| Todos | **Obligatoriedad** | Desactivada · Activa | Activa, cada paso exige sus campos obligatorios antes de continuar y los demás se marcan como opcionales. |
| Portada | **Borrador guardado** | Existe · No existe | Si existe, la portada ofrece retomarlo o descartarlo. |

### Cuántas combinaciones son

Multiplicadas, las ramas dan varios miles de recorridos distintos. No tiene sentido probarlos todos: los que importan son aquellos en los que **cambia el área que atiende, cambia el conjunto de campos, o cambia lo que el acuse promete**. Ésos son los doce del apartado siguiente.

---

## 2. Escenarios cargables desde el panel

Cada botón limpia el formulario, carga un caso completo —incluida la coordenada, que dispara el cruce espacial— y abre el paso donde se aprecia el cambio.

| Escenario | Qué muestra | Abre en |
|---|---|---|
| **Sitio sin domicilio** | Tala en el Bosque de Tlalpan · sin calle ni colonia · identificado · DGCORENADR | Paso 6 |
| **Captura por personal** | Escrito recibido en Oficialía de Partes · emisiones de un taller · identificado · DGIVA | Paso 6 |
| **Comercio en suelo urbano** | Emisiones de un taller · identificado, con domicilio en el Estado de México · DGIVA | Paso 6 |
| **Tala en suelo de conservación, anónima** | Tala · anónima · responsable desconocido · DGCORENADR | Paso 6 |
| **Obra de una alcaldía** | Se señala a una autoridad · ruta del artículo 331 | Paso 6 |
| **Afectación en Área de Valor Ambiental** | Bosque urbano · DGIVA · persona física señalada | Paso 2 |
| **ANP federal con coadministración** | Desierto de los Leones · con convenio, pero la inspección es federal (P-22) | Paso 2 |
| **ANP federal sin convenio** | El Histórico Coyoacán · se deriva a la PROFEPA | Paso 2 |
| **Punto fuera de la Ciudad** | Naucalpan · el formulario impide continuar | Paso 2 |
| **Caso de otra autoridad** | Ruido de vecinos · se detiene el flujo y se orienta | Paso 1 |
| **Establecimiento de giro no listado** | «Otro» abre el campo de texto | Paso 3 |
| **Formulario vacío con validación activa** | Muestra qué exige cada paso antes de dejar continuar | Paso 2 |

> El área que atiende cada caso no se documenta aquí: la resuelve el cruce espacial al cargar el escenario, y repetirla a mano es exactamente la forma en que este documento se separó del formulario. El apartado 3 explica la regla; el prototipo muestra el resultado.

---
## 3. Las rutas de competencia

Es la bifurcación con más consecuencia, porque decide quién atiende y qué procedimiento sigue.

| El punto cae en | Atiende | Procedimiento |
|---|---|---|
| Suelo urbano | DGIVA | Inspección y, en su caso, sanción |
| Área de Valor Ambiental | DGIVA | Inspección y, en su caso, sanción |
| Área Natural Protegida local | DGCORENADR · Coordinación de Inspección Ambiental en Suelo de Conservación y Áreas Naturales Protegidas | Inspección y, en su caso, sanción |
| Suelo de conservación | DGCORENADR · Coordinación de Inspección Ambiental en Suelo de Conservación y Áreas Naturales Protegidas | Inspección y, en su caso, sanción |
| Área Natural Protegida federal, **con convenio o sin él** | La DGCORENADR la recibe y la remite a la PROFEPA | El formulario no limita el envío. Con convenio, la Secretaría queda enterada por su papel en la administración del parque (P-22, DEC-226) |
| Fuera de la Ciudad de México | Ninguna | Se impide continuar |

A esto se superpone una ruta que no depende del territorio sino de a quién se señala: **si se denuncia a una autoridad**, el artículo 331 de la Ley Ambiental manda emitir recomendaciones en lugar de sancionar, y el acuse lo advierte.

---

## 4. Cómo usarlo en la sesión de revisión

1. Abrir el **panel de validación**, esquina inferior derecha. No forma parte del formulario y no se publica: es una herramienta de trabajo de la Secretaría.
2. En **Escenarios de prueba**, tocar el que corresponda: el formulario se carga completo y abre en el paso pertinente.
3. **Ver las ramas del formulario** abre la tabla del apartado 1 dentro del propio prototipo; **Ver el mapeo de campos**, la de obligatoriedad y uso declarado de cada campo.
4. Para revisar la obligatoriedad, encender *Exigir los campos obligatorios*. Hay una sola lista de campos obligatorios (DEC-97) y el escenario «Formulario vacío con validación activa» ya viene así.

**Recomendación de orden.** Empezar por los tres escenarios que representan el grueso del volumen real —comercio en suelo urbano, tala en suelo de conservación y obra de una alcaldía— y sólo después revisar los casos de borde. Son los tres que muestran las tres rutas de competencia local y las tres formas del bloque de responsables.
