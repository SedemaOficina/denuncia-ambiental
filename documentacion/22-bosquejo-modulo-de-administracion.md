# Formulario web de Denuncia Ambiental · Bosquejo del módulo de administración y seguimiento

**Versión:** 0.33 · 29 de diciembre de 2026 · al día con las decisiones hasta DEC-289
**Estado:** bosquejo para discusión. **No abre la construcción del módulo.**
**Para qué sirve este documento.** Reúne en un solo lugar lo que tendría que tener el módulo interno de la Secretaría —captura por personal (AD-03), bandeja, expediente, tablero y administración (AD-01)—, para llegar a la fase 5 con el módulo ya pensado y acordado con las áreas. Desarrolla lo que el documento 05 dejó enunciado en la Parte V y lo que el documento 20 lista como SIA-23 a SIA-29.

**Regla que este bosquejo respeta.** DEC-19 y DEC-32 pedían no abrir ningún módulo antes del acta de validación del formulario; el acta se firmó sobre la «Versión 30» (DEC-230), y esa condición ya se cumplió. Sigue vigente la ruta de trabajo (documento 11): el módulo se **construye** en la fase 5, sobre el contrato de datos de la fase 2, y **no se programa nada que guarde datos mientras el diccionario de datos no esté cerrado** (documento 11, §6). Bosquejar y hacer una maqueta navegable con datos ficticios, que no guarda nada, no contradicen esa regla. Lo que dependa del catálogo de estados (P-14) o del diccionario se da como propuesta hasta que se acuerden.

---

## Qué cambió en esta versión

**De la 0.32 a la 0.33** (correcciones antes de la sesión, DEC-284): el 5 dice que género y edad se ven sólo sin filtros, con un corte fijo, y qué cifras no se muestran; el 3.7, qué pasa si varias denuncias coinciden con lo escrito al abrir por folio, y el 4, que un paso regresado deja de contar en el tablero y que no se turna con un punto fuera de la Ciudad. Además, un folio que el perfil no ve y uno que no existe dan el mismo mensaje. El 10 pone al día MA-01, MA-02, MA-06 y MA-14, que respondió Liber Saltijeral (DEC-288, DEC-289).

**De la 0.31 a la 0.32** (corrección en Safari): el menú lateral contraído ya no se abre solo cuando el ratón quedó fuera de él. No cambia nada más.

**De la 0.30 a la 0.31** (resumen por correo, acceso, reportes y unidades, DEC-282): el 3 suma los apartados 3.10 «Resumen de la mañana», 3.11 «Entrar y recuperar el acceso», 3.12 «Reportar un problema» y 3.13 «Por unidad», y el 10, MA-24 a MA-28. Es propuesta para la sesión con las áreas.

**De la 0.29 a la 0.30** (menú de pruebas, DEC-279): el contenido del bosquejo no cambia. En la maqueta, la barra «Ver como» y «Mostrar pendientes» se sustituye por el menú de pruebas estándar del SIA: arriba, «Anterior», «Siguiente» y la lista de pantallas; en «Menú de pruebas», entrar como otra persona, ir a uno de los 17 casos con sus datos listos o seguir un recorrido. Las claves de los pendientes se encienden ahí, en «Más opciones de prueba».

**De la 0.28 a la 0.29** (calendario, papeleta y mensajes, DEC-275): el 3.1 suma «Mensajes por contestar»; el 3.3, la fecha límite, los mensajes entre las dos direcciones generales y la papeleta de turno; el 3.8, el calendario de días inhábiles, que sí se puede cambiar; el 4, el paso «Enviar mensaje…» y a quién avisa, y el 10 pone al día MA-11 y agrega MA-23. Es propuesta para la sesión con las áreas.

**De la 0.27 a la 0.28** (pantallas y reglas tomadas del SIGO, DEC-274): el apartado 3 suma «Avisos», «Pendientes» y «Seguimiento» y la barra lateral v1.6; el 3.3 dice dónde van las acciones, las etapas y la ruta; el 3.9, que los puestos de estructura son fijos y que el alta manda una invitación; el 4 suma a quién se avisa en cada paso, y el 10, MA-19 a MA-22. Es propuesta para la sesión con las áreas.

**De la 0.26 a la 0.27** (archivos en sólo consulta, DEC-272): el apartado 4 dice que el área que sólo consulta no abre fotos ni documentos hasta que opine la Unidad de Transparencia.

**De la 0.25 a la 0.26** (revisión independiente de la maqueta, DEC-271): el apartado 4 suma «Retirar el envío», el orden de las fechas y a qué expediente se acumula; los apartados 2 y 10 reservan a la Oficina de la Secretaría la decisión entre las dos direcciones generales, y las reglas del turnado dicen que el soporte no se abre en sólo consulta.

**De la 0.24 a la 0.25** (turnado entre áreas y pasos permitidos, DEC-270): el apartado 4 suma la tabla de pasos permitidos y las reglas del turnado; los apartados 2, 3.1 a 3.3, 6 y 7 se ajustan a ella, y el 10 suma MA-16 a MA-18. Es propuesta para la sesión con las áreas.

**De la 0.23 a la 0.24** (alcance del registro y coordinación, DEC-269): MA-03 y MA-05 quedan respondidas por la Oficina de la Secretaría, como propuesta para la sesión con las áreas.

**De la 0.22 a la 0.23** (pase de diseño adelantado, DEC-265): el paso 5 del apartado 9 empieza antes de la sesión con las áreas, solo en forma.

**De la 0.21 a la 0.22** (menú lateral estándar, DEC-263): el apartado 3 dice que el menú va a la izquierda, con la barra lateral estándar del SIA, y la cuenta al pie, con «Mi perfil»; se suma «Ayuda»; MA-15 queda resuelta.

**De la 0.20 a la 0.21** (auditoría contra las skills, DEC-262): el apartado 10 suma MA-14, cómo se corrige un dato después de enviado, y MA-15, menú lateral estándar y cuenta.

**De la 0.19 a la 0.20** (la voz del modo captura, DEC-261): el apartado 3.4 dice que en modo captura el formulario le habla a quien captura.

**De la 0.18 a la 0.19** (la cuenta, DEC-260): el apartado 3 dice que la cuenta está en la esquina de arriba a la derecha, con sus datos.

**De la 0.17 a la 0.18** (zonas protegidas desagregadas, DEC-259): el apartado 5 separa las ANP en locales y federales, y las AVA en bosques urbanos y barrancas.

**De la 0.16 a la 0.17** (limpiar filtros, DEC-258): el apartado 5 dice que los filtros se limpian con un botón siempre visible.

**De la 0.15 a la 0.16** (sin UGA, DEC-257): los apartados 3.3, 3.5 y 5 dejan la celda UGA.

**De la 0.14 a la 0.15** (capturista y directivos, DEC-256): los apartados 2, 3.7, 3.9 y 7 y la pregunta MA-04 dicen que captura se llama capturista —uno por dirección general, que ve sólo lo que capturó— y consulta, directivos, con datos personales.

**De la 0.13 a la 0.14** (el pase de diseño, DEC-255): el apartado 9 suma el paso 5, el pase de diseño de la maqueta, después de la sesión con las áreas; la construcción pasa a ser el paso 6.

**De la 0.12 a la 0.13** (la evidencia sin datos del sistema, DEC-254): el apartado 3.3 deja sólo el nombre y el tipo de cada archivo.

**De la 0.11 a la 0.12** (la evidencia, fácil de revisar, DEC-253): el apartado 3.3 dice cómo se ve la evidencia en el expediente.

**De la 0.10 a la 0.11** (cada coordinación da de alta a su personal, DEC-252): el apartado 2 dice quién da de alta a quién, y el 3.9, nuevo, describe la pantalla «Personal».

**De la 0.9 a la 0.10** (el tablero se lleva por año, DEC-251): el apartado 5 filtra por año y mes, separa suelo de conservación, Áreas Naturales Protegidas y Áreas de Valor Ambiental, y ya no lleva los sitios con denuncia reiterada; el 3.5 dice que el mapa también se filtra por año.

**De la 0.8 a la 0.9** (búsqueda, exportación y administración, DEC-249): los apartados 3.7 y 3.8 dicen lo que propone la maqueta, y el paso 2 del apartado 9 está hecho.

**De la 0.7 a la 0.8** (captura por personal, DEC-248): el apartado 3.4 dice cómo quedó el modo captura del formulario, y el paso 3 del apartado 9 está hecho.

**De la 0.6 a la 0.7** (mapa de la maqueta, DEC-247): el apartado 3.5 dice cómo dibuja la maqueta el mapa operativo.

**De la 0.5 a la 0.6** (tablero de la maqueta, DEC-246): el apartado 5 dice cómo cuenta la maqueta cada indicador.

**De la 0.4 a la 0.5** (Inicio de la maqueta, DEC-245): el apartado 3.1 dice qué listas ve cada perfil.

**De la 0.3 a la 0.4** (expediente de la maqueta, DEC-244): el apartado 3.3 dice lo que la maqueta propone para el expediente.

**De la 0.2 a la 0.3** (bandeja de la maqueta, DEC-243): el apartado 3.2 dice lo que la maqueta propone para la bandeja y el 10 suma MA-13. La tabla que sigue es el cambio de la 0.1 a la 0.2.

| Apartado | Antes (versión 0.1, 5 de octubre) | Ahora |
|---|---|---|
| Regla | No se bosquejaba más allá del acta, que no existía | El acta está firmada (DEC-230); la construcción sigue en la fase 5 y la persistencia espera al diccionario |
| 3.2 Bandeja | «Área que atiende» con un valor «federal» | Área que **recibe** —DGIVA o DGCORENADR— y, aparte, la **remisión** a la PROFEPA (DEC-235) |
| 3.2 y 3.3 | La anónima, «con correo de contacto» | La anónima **se notifica en su correo** (DEC-233); el expediente registra la notificación |
| 3.3 Expediente | — | Muestra el fundamento que citó el acuse (DEC-232) y la fecha de recepción en hora de la Ciudad (DEC-235) |
| 4 Ciclo | Sin estado de notificación | Estado **Notificada**, por domicilio o por correo |
| 5 Tablero | Género y edad «condicionado a P-20» | P-20 resuelta (DEC-225, DEC-234); indicador de notificaciones por correo |
| 6 Datos | — | Notificación, área y remisión, y la longitud de cada campo desde `LIMITES` (DEC-235) |
| 7 Protección de datos | — | Género como dato sensible (DEC-234) y correo de la anónima como única vía de contacto |
| 8 Qué no entra | «Avisos por correo: no hay servicio de envío» | **Sí entra** la notificación por correo de la anónima (DEC-233, SIA-29); siguen fuera los avisos automáticos a quien da sus datos |
| 9 Orden | Maqueta «con la reserva de que los campos pueden cambiar tras la revisión» | Maqueta posible ya, sin guardar datos; los campos son los de la versión validada y sus cambios posteriores (DEC-232 a DEC-241) |

---

## 1. Qué problema resuelve

El formulario termina en el acuse. Lo que ocurre después hoy vive en una hoja de cálculo que, según el análisis de la base histórica (documento 17), **no registra fecha de recepción, folio, estatus, fecha de visita ni sentido de la resolución**. De ahí cuatro carencias que el módulo debe cerrar:

| Carencia observada | Evidencia | Qué debe hacer el módulo |
|---|---|---|
| No puede medirse el tiempo de atención ni el cumplimiento de plazos | La base no tiene fechas (documento 17, apartado 10) | Fechar cada cambio de estado y contar los plazos del Manual Administrativo |
| La marca de incompetencia mezcla dos fenómenos | 17.8 % en 2026, sin distinguir salida de la Secretaría y turnado interno (PB-01) | Registrar por separado «remitida a otra autoridad» y «returnada a otra dirección general» |
| El volumen histórico no llega por un solo canal | 27.7 % de los registros parece turnado por servidores públicos (PB-04) | Captura por personal con canal y origen, antes que el tablero (DEC-154) |
| La mitad del territorio no aparece | 4.3 % de las denuncias en las tres alcaldías de suelo de conservación; la DGCORENADR no ha participado | Bandeja propia para la DGCORENADR e indicador de captación en suelo de conservación (D-18) |

---

## 2. Quién lo usa

Cinco perfiles. Los cuatro primeros estaban previstos en AD-01 y SIA-23; **el de coordinación es una propuesta de este bosquejo**, porque alguien tiene que asignar y returnar. Captura y consulta se llaman ahora capturista y directivos (DEC-256).

| Perfil | Quién | Ve | Hace | Datos personales de quien denuncia |
|---|---|---|---|---|
| **Capturista** | Personal de cada dirección general que recibe denuncias; uno o más en cada una (DEC-256) | Sólo lo que esa persona capturó, aunque por su punto vaya a la otra dirección general, y el aviso de denuncias cercanas | Registra denuncias recibidas por escrito, teléfono, correo o comparecencia | Sólo los de lo que captura |
| **Atención** | Personal de la coordinación que sustancia, en cada dirección general | Las denuncias de su área y, sólo para consulta, las compartidas con la otra | Admite, programa y registra visitas, inicia el procedimiento, registra notificaciones y notas (§4) | Sí, de las que atiende su área |
| **Coordinación** | Titular de cada coordinación o quien designe | Las de su área, con carga por persona, y, sólo para consulta, las compartidas con la otra | Turna, recibe, asigna, returna o devuelve, da vista, remite, acumula, resuelve y concluye; da de alta y de baja a su personal de captura, atención y coordinación | Sí, de su área |
| **Directivos** | Oficina de la Secretaría, direcciones generales | Tablero, mapa y bandeja de toda la Secretaría | Filtra y exporta, también con datos personales, con motivo y registro en bitácora; sólo la Oficina de la Secretaría decide qué área atiende cuando las dos devolvieron (DEC-271) | **Sí**, de toda la Secretaría (DEC-256) |
| **Administración** | Sistema de Información Ambiental | Usuarios, catálogos, parámetros y bitácora | Da de alta las cuentas de directivos, administración y la primera coordinación de cada dirección general; actualiza catálogos | No, salvo por requerimiento registrado |

Reglas comunes: cuenta institucional nominal, nunca compartida; toda consulta de un expediente y todo cambio quedan en bitácora; el perfil y el área los asigna la coordinación de cada dirección general a su personal, y el SIA a los demás (DEC-252).

---

## 3. Qué pantallas tiene

Catorce pantallas, en el menú lateral estándar del SIA (`estandares-sia/barra-lateral` v1.6), agrupadas en Denuncias, Consulta y Sistema, más «Ayuda», fija en Sistema. Al pie del menú, la cuenta con la que se entró —iniciales, nombre y perfil— lleva a «Mi perfil», con nombre, correo, perfil, dirección general, área y cargo, y junto a ella «Cerrar sesión» (DEC-263, que modifica DEC-260). Las del grupo Denuncias son el trabajo diario; las demás se usan por semana o por mes.

**Como en el SIGO (DEC-274).** El menú separa **Pendientes**, lo que le toca hacer a quien entró, y **Seguimiento**, todo lo demás que lleva su área, por etapa. Cada uno se despliega con las mismas listas de Inicio y su número, y avisa cuántas están vencidas. El menú arranca abierto en pantallas anchas y se contrae solo donde estorba —bandeja, búsqueda, mapa, expediente y personal—; contraído, se abre al pasar el ratón o con el teclado. Se copian el diseño y las reglas del SIGO, sin unir los sistemas ni compartir base.

### 3.1 Inicio

Lo que cada persona debe atender hoy, según su perfil: denuncias nuevas de su área, las asignadas a ella, las que vencen en los próximos días, las que ya vencieron y las resueltas que falta notificar. Sin gráficas: es una lista de trabajo.

**Lo que la maqueta propone, por acordar (DEC-245).** Las listas no son estados: juntan denuncias de varios estados. Atención ve las nuevas de su área y, en lo demás, sólo lo que tiene a su cargo. Coordinación ve toda su área y, en lugar de «Asignadas», «Por asignar»: lo turnado sin persona. Captura ve lo que capturó y lo que parece duplicado. «Por vencer» es lo que vence dentro de dos días hábiles, cifra de prueba.

**Lo que cambió, por acordar (DEC-270).** Inicio se divide en dos partes. **Pendientes** es lo que toca hacer hoy; coordinación tiene además «Por recibir» —lo que envió la otra dirección general— y «Por asignar» incluye lo returnado que ya se recibió. **Seguimiento** tiene una lista por etapa: nuevas —para atención, que no turna; para coordinación son un pendiente (DEC-271)—, por resolver, en análisis, admitidas y en visita, en procedimiento, resueltas, cerradas y las que están con la otra dirección general. Cada denuncia que ve el área está en «Nuevas» o en una sola de esas listas; antes, la mitad de las abiertas de la DGIVA no aparecía en ninguna. «Por notificar» incluye todo cierre sin aviso, no sólo lo resuelto.

**Pendientes y Seguimiento (DEC-274).** Las listas de Inicio se abren en una tabla que dice, por denuncia, **qué falta** y a quién le toca, y cuánto queda del plazo. Pendientes va de lo más vencido a lo que no tiene plazo. El semáforo siempre lleva texto: vencida, en rojo; por vencer, en ámbar; en tiempo, en verde. Todo lo que dice «Te toca» está en Pendientes: coordinación tiene por eso, además, «Por remitir, resolver o concluir». Si quien la tenía ya no tiene cuenta activa, la denuncia pasa a «Por asignar» para que la coordinación la reasigne. Lo que espera la decisión de la Oficina de la Secretaría no es pendiente de las direcciones generales, aunque su plazo esté vencido: lo siguen en «Por resolver».

**Mensajes por contestar (DEC-275).** Pendientes de coordinación suma las denuncias en las que la otra dirección general escribió al último. Junto al semáforo va la **fecha límite**, para no contar los días a mano.

**Avisos (DEC-274).** Una pantalla con lo que otras personas hicieron y a quien entró le interesa, con su número en el menú. Abrir el expediente deja leídos sus avisos. Las reglas están en el apartado 4.

### 3.2 Bandeja

Listado con folio, fecha de recepción, canal, materia, alcaldía, tipo de zona, área que recibe, remisión si la hay, estado, persona asignada y días hábiles transcurridos. Filtros combinables y búsqueda por folio, nombre del establecimiento, calle y texto de los hechos.

**El área y la remisión son dos columnas.** El formulario guarda el área que recibe —DGIVA o DGCORENADR— y, aparte, si la denuncia se remite a la PROFEPA (`dg` y `remite_a`, DEC-235). En un Área Natural Protegida federal la recibe la DGCORENADR y la remite (DEC-226): aparece en su bandeja con la marca de remisión, no en una bandeja «federal» que nadie atiende.

**Vistas predefinidas**, que salen de reglas que el formulario ya fijó:

| Vista | Qué reúne | Origen |
|---|---|---|
| Por turnar | Recibidas sin turnar, con el plazo de tres días hábiles corriendo | Manual Administrativo, DEC-84 |
| Por ubicar | Llegaron con dirección y sin punto, y el servidor no pudo ubicarlas | DEC-123, SIA-09 |
| Por recibir | Las envió la otra dirección general, para atenderlas o para conocimiento, y falta confirmar de recibido | §4; DEC-270 |
| Por resolver | Las dos direcciones generales las devolvieron: decide la Oficina de la Secretaría | §4; DEC-270 |
| En análisis de competencia | Turnadas o returnadas, dentro de los diez días hábiles, que no se reinician | Manual Administrativo |
| Por remitir a la PROFEPA | Áreas Naturales Protegidas federales: la DGCORENADR las recibe y tiene cinco días hábiles para remitirlas | DEC-226, DEC-235 |
| Posible duplicado | Misma materia, punto cercano y fechas próximas | P-21, control 4; D-12 |
| Marcadas para revisión | Prueba de humanidad sin verificar, ráfaga o baja completitud | Documento 15; SIA-15, SIA-26 |
| Alcaldía que no coincide | La alcaldía de la dirección difiere de la del punto | DEC-118 |
| Autoridad señalada como responsable | Siguen la vía de recomendación del artículo 331 de la Ley Ambiental | RN-24 bis; DEC-232 |
| Anónimas | Sin nombre ni domicilio; el resultado se notifica en su correo | RN-17, RN-21, DEC-233 |
| Por notificar | Resueltas, remitidas, acumuladas o cerradas de otra forma, cuyo resultado no se ha notificado en el domicilio o en el correo | Propuesta; DEC-270 |
| Compartidas entre las dos áreas | Pasaron de una dirección general a la otra, o una se las compartió a la otra | §4; DEC-270 |

Los plazos de esta bandeja son internos: el formulario no los menciona a la persona (DEC-138).

**Lo que la maqueta propone, por acordar (DEC-243).** Una denuncia sin punto todavía no es de ningún área: la ven las dos direcciones generales hasta que alguien la ubica (MA-13). «Posible duplicado» usa cifras de prueba —50 metros y 15 días— que fija la DGIVA (SIA-26), y sólo compara denuncias abiertas. Los días hábiles se cuentan desde la recepción original hasta hoy o hasta el cierre, sin sábados ni domingos, ni los inhábiles del calendario (DEC-275). Cierran el trámite, y dejan de contar días, la remisión a otra autoridad, la conclusión, la acumulación, la conclusión sin materia y la recomendación. «Marcadas para revisión» reúne las marcas que pondría el servidor al recibir: prueba de humanidad sin verificar, ráfaga y baja completitud (documento 15; las dos últimas esperan los controles 5 y 6 de P-21).

### 3.3 Expediente

Una sola pantalla por denuncia. Encabezado fijo con folio, estado, área que recibe, remisión si la hay, persona asignada y plazo vigente. Debajo, seis secciones:

1. **Denuncia.** Todo lo capturado, en el mismo orden del acuse, con la fecha y hora de recepción en hora de la Ciudad (DEC-235) y el fundamento que citó el acuse —el artículo del Reglamento Interior del área que recibe, y el 331 de la Ley Ambiental si se señaló a una autoridad— (DEC-232). La materia declarada y, aparte, la **materia confirmada** por quien analiza (D-20).
2. **Ubicación.** Mapa con el punto y el polígono de la zona, resultado del cruce con su motivación, origen de la ubicación y la marca de discrepancia de alcaldía. Denuncias cercanas en un radio.
3. **Evidencia.** Galería de miniaturas —fotos, videos, PDF, Word y Excel— que se abren con un clic, con el nombre y el tipo de cada archivo y, en las fotografías, la fecha y el lugar de captura dichos en palabras —el lugar, contra el de la denuncia— (DEC-253, DEC-254). Peso, huella y coordenadas son datos del sistema: se guardan (DEC-121), pero no se muestran. En captura por personal, el escrito o la nota de soporte.
4. **Actuaciones.** Línea de tiempo: cada cambio de estado, turnado, asignación y nota, con fecha, hora y persona. No se edita ni se borra.
5. **Contacto y notificación.** Registro de cada comunicación con quien denuncia y de la información adicional recibida, y de la **notificación del resultado**: en el domicilio que registró o, en la anónima, en su correo (DEC-233). El correo lo envía el servidor y el envío y su resultado quedan aquí (SIA-29). Una aclaración pedida a la persona anónima que no conteste no detiene el trámite (RN-21). Sólo perfiles de atención y coordinación.
6. **Vínculos.** Expedientes acumulados, número del expediente administrativo si se abre, y oficio de remisión cuando sale de la Secretaría.

**Acciones**, según perfil y según el estado: el expediente muestra sólo los pasos que siguen, los de la tabla de pasos permitidos del apartado 4 (DEC-270). No hay una acción para «cambiar el estado» a cualquier otro. Además, corregir el punto —con la ubicación original conservada—, agregar nota y descargar la ficha en PDF.

**Lo que la maqueta propone, por acordar (DEC-244).** El plazo vigente del encabezado es el del estado en que va la denuncia, contado desde la recepción original; el del procedimiento completo se lee del área que recibe —93 días hábiles en la DGIVA y 90 en la DGCORENADR—, porque el reparto de competencias sigue el tipo de suelo (DEC-84). El género y la edad no se muestran por denuncia, y, hasta DEC-256, consulta tampoco veía el lugar donde se tomó cada foto. Las denuncias cercanas usan un radio de prueba de 500 metros. Las acciones se reparten así: coordinación, todas; atención, cambiar estado, corregir el punto —lo propone y coordinación lo autoriza (MA-10)—, registrar la notificación, agregar nota y descargar la ficha; captura, agregar nota y descargar; consulta, descargar.

**Lo que cambió, por acordar (DEC-270).** Las acciones ya se pueden probar en la maqueta: piden sus datos, avisan lo que falta y dejan la actuación con fecha, persona y nota; lo registrado se pierde al recargar. Corregir el punto y descargar la ficha sólo se describen. La sección 4 muestra los días que la denuncia pasó en cada área. La sección 2 separa lo que dijo quien denuncia de lo que calculó el sistema. Las denuncias que atiende la otra dirección general se abren en **sólo consulta**: sin acciones y sin los datos de quien denuncia.

**Dónde está cada cosa (DEC-274).** Las acciones van arriba, antes de las secciones, en un cuadro que dice **«Te toca»** o «Sigue», con el plazo. El paso que avanza el trámite es el botón principal; aparte, «Si no procede» y «También puedes». Los que no piden datos se hacen con un clic, y cada uno dice antes a quién va a avisar. Debajo, las **siete etapas** del trámite, con la que va, y la **ruta del turno**: quién la envió, quién la recibió y quién la atiende.

**Mensajes entre las dos direcciones generales (DEC-275).** En una denuncia que pasó de una a otra o que se compartió, las dos coordinaciones se escriben desde el expediente mientras siga abierta. El mensaje se ve arriba, avisa a la otra área y queda en las actuaciones; no se cambia ni se borra. No lleva datos de quien denuncia: la pantalla lo recuerda, porque el área que solo consulta no debe conocerlos.

**Papeleta de turno (DEC-275).** Una hoja de media carta para lo que se entrega en físico: folio, a qué área va y para qué, materia, alcaldía, quién la turnó, fecha límite y espacio para el sello de recibido. No lleva datos de quien denuncia. Hay una por cada turno en pie —el de atención y los de conocimiento— y ninguna mientras decide la Oficina de la Secretaría. La imprime la coordinación desde el expediente, y la impresión queda en la bitácora. Como el motivo se imprime, el campo pide no escribir en él datos de quien denuncia.

### 3.4 Captura por personal

El mismo formulario, con las diferencias ya descritas en AD-03: primer paso con canal, fecha y hora de recepción original, folio de origen y quién recibió; soporte obligatorio según el canal; datos de contacto que pueden marcarse «no proporcionado»; sin prueba de humanidad ni límite de envíos; aviso de denuncias cercanas al guardar; misma serie de folios (documento 19). Hereda del formulario sus reglas de captura: obligatoriedad desde `OBLIG` (DEC-237), longitudes desde `LIMITES` y rechazo de letras al azar (DEC-224, DEC-235, DEC-237).

**Cómo quedó (DEC-248, DEC-261).** Es el «modo captura» del propio formulario, con su interruptor en el panel de validación («Versión 37»); desde la «Versión 38» le habla a quien captura —«Datos de quien denuncia», «Revisar la denuncia»—, pregunta por qué medio llegó, pide la hora en horas y minutos, sube el soporte como la evidencia y, en lugar del aviso de privacidad, pide marcar que se le informó a la persona y aceptó; la pantalla de la maqueta lo abre y lista lo capturado. «No proporcionado» no es una casilla: el correo y el domicilio simplemente dejan de ser obligatorios en este modo y, si faltan, el formulario lo anota al guardar. Quedan por decidir cómo consta el aviso de privacidad de quien denunció por escrito o por teléfono y si el teléfono también puede no venir.

### 3.5 Mapa operativo

Las denuncias sobre las capas del Sistema de Información Ambiental, filtrables por materia, estado, área y periodo —año y mes—; agregación por alcaldía y colonia (sin celdas UGA desde DEC-257). Es el insumo para programar operativos: sitios con denuncia reiterada y zonas con concentración.

**Lo que la maqueta propone (DEC-247).** El mapa se dibuja con las capas del mapa vectorial del formulario, sin calles de fondo ni servicios externos. Abiertas y cerradas se distinguen por la forma, no sólo por el color, y junto al mapa van las mismas cuentas en tablas, porque el mapa no puede ser el único camino. En el expediente, el mapa enseña la zona protegida completa si el punto cae en una y, si no, la alcaldía.

### 3.6 Tablero

Ver apartado 5.

### 3.7 Búsqueda y exportación

Descarga en hoja de cálculo de la bandeja filtrada y de los indicadores. **La exportación con datos personales queda limitada a coordinación y directivos (DEC-256) y se registra en bitácora**; la de atención sale sin ellos.

**Lo que la maqueta propone (DEC-249).** Además de descargar, se abre un expediente por folio, consecutivo o folio de origen. Si varias denuncias coinciden con lo escrito, no se abre ninguna: se listan las primeras diez para elegir (DEC-284). La descarga con datos personales pide un motivo, que queda en la bitácora con quién y cuántas; atención descarga sin ellos; directivos, con ellos, desde DEC-256. Género y edad no salen por denuncia en ninguna descarga.

### 3.8 Administración

Cuentas y perfiles; catálogos que el área puede actualizar sin tocar código —materias, giros (pendiente de OBS-0024), supuestos de otra autoridad, estados—; calendario de días inhábiles, sin el cual ningún plazo se cuenta bien; plazos y umbrales de los controles contra el abuso; plantilla del correo de notificación de la anónima; bitácora de accesos y cambios.

**Calendario de días inhábiles (DEC-275, que modifica DEC-249).** Es lo único que se cambia en esta pantalla. Trae los días de 2026 y el 1 de enero de 2027 del Acuerdo de la Jefatura de Gobierno publicado en la Gaceta Oficial 1790 Bis, del 30 de enero de 2026. Administración agrega un día inhábil o habilita uno, siempre con el acuerdo que lo sustenta; el sistema dice de cuántas denuncias cambió la fecha límite, y queda en la bitácora. **Tres cuidados:** el numeral segundo, fracción II, del Acuerdo no suspende las visitas de verificación ni las actuaciones que solo tienen efectos dentro de la Administración Pública, y los plazos de este módulo son internos (DEC-138): la Dirección Jurídica debe confirmar si los alcanza (MA-11); la DGIVA ha habilitado días de un periodo inhábil por acuerdo propio (Gaceta Oficial 1403 Bis, 17 de julio de 2024), y el 2 de noviembre no está en el Acuerdo de 2026.

**Lo que la maqueta propone (DEC-249).** Lo demás se consulta y no se cambia. Los plazos y umbrales se leen de donde los usa la maqueta, con quién fija cada uno y cuáles son cifras de prueba. La bitácora registra también las consultas al expediente, con datos personales o sin ellos, y no sólo los cambios.

### 3.9 Personal

Alta y baja del personal de cada dirección general, a cargo de su coordinación (DEC-252): nombre completo, unidad de la que depende, función, correo institucional y perfil —capturista, atención o coordinación—. Directivos, administración, la titular de la dirección general y la primera coordinación de cada una las da de alta el SIA.

**Puestos de estructura fijos (DEC-274).** La estructura es la del catálogo del SIGO: 12 unidades de la DGIVA y 28 de la DGCORENADR, contando la propia dirección general. La coordinación no crea ni renombra unidades; dice **quién ocupa cada puesto**, uno por unidad, y agrega aparte al personal de apoyo, que cuelga de una unidad del catálogo. Una unidad que falte o sobre la corrige el SIA. Del SIGO se tomaron solo los nombres de las unidades, ninguno de personas.

**La cuenta (DEC-274).** El alta manda una invitación al correo institucional, que vence en 72 horas y se puede reenviar o cancelar. Hasta que la persona entra, no recibe asignaciones. La baja pide motivo, y la persona puede volver a invitarse.

**Lo que la maqueta propone (DEC-252).** Todo dato es obligatorio y dos personas no comparten correo, porque la cuenta es nominal. La asignación y los avisos identifican a la persona por su correo, no por su nombre, que puede repetirse; el correo de quien está de baja no se da a otra persona (DEC-274). Si regresa o pasa a otra unidad o a la otra dirección general, se le da de alta con su mismo correo: conserva su cuenta, su nombre y su historial; las denuncias que tenía se quedan en la dirección general de antes, por reasignar, y ésta conserva el registro de la baja. Quien captura deja de ver lo que capturó en la anterior (DEC-275). La baja no borra: la persona queda inactiva, ya no entra ni recibe asignaciones, y su nombre se conserva en lo que firmó y en la bitácora. Al dar de baja se avisa cuántas denuncias abiertas tenía asignadas, para reasignarlas, y una dirección general no puede quedarse sin coordinación activa. Administración ve al personal de las dos direcciones generales, sin cambiarlo.

---

### 3.10 Resumen de la mañana (DEC-282)

Un solo correo por persona cada mañana hábil, no uno por cada paso. Trae las cifras completas de «Pendientes» —total, vencidas y por vencer— y, como máximo, las veinte denuncias más urgentes, con su folio, qué falta, la materia, el plazo y la liga. **No lleva datos de quien denuncia ni de la persona señalada, ni archivos.** Quien no tiene pendientes no lo recibe, y en día inhábil no sale. Lo reciben coordinación, atención y directivos. La maqueta muestra la vista previa, desde «Pendientes» y desde «Avisos», y no envía nada: depende del correo del SIA (SIA-29).

### 3.11 Entrar y recuperar el acceso (DEC-282)

Tres pantallas sin sesión: «Inicia sesión», «¿Olvidaste tu contraseña?» y «Crea tu contraseña», que sirve también a quien fue invitado. Reglas: la pantalla dice lo mismo exista o no la cuenta; el código tiene seis números, es de un solo uso y vence a los 15 minutos, o a las 72 horas si es de invitación; uno nuevo anula el anterior; se puede pedir otro después de un minuto y hasta cinco por hora; cinco intentos fallidos detienen la entrada 15 minutos, y crear la contraseña quita el bloqueo y cierra las sesiones abiertas. Sin sesión, una liga a un expediente pide entrar y no muestra nada; al entrar, sigue a donde iba.

**En la maqueta la contraseña ya viene escrita y no se puede cambiar**, para que nadie ponga la suya en una página pública. **Reserva:** si el SIA resuelve la entrada con su propia cuenta para todos los sistemas (SIA-23), estas pantallas son las del SIA y el módulo no hace otras (MA-25).

### 3.12 Reportar un problema (DEC-282)

En «Ayuda», para cualquier perfil. Tres preguntas: en qué pantalla pasó —propone la última que se abrió, con su folio—, qué pasó y si puede seguir trabajando. El módulo agrega quién, cuándo, versión y navegador, y lo dice antes de enviar. El reporte llega a «Problemas reportados», que solo ve administración, primero los de quien no puede seguir. Administración lo pone en revisión o lo resuelve con una respuesta, que la persona lee en «Ayuda». Nada se borra ni se cambia: cada paso es un renglón. En el sistema, si la persona no puede seguir trabajando, sale además un correo a soporte del SIA. La persona puede escribir un nombre en el texto libre: la ayuda pide usar el folio.

### 3.13 Por unidad (DEC-282)

Cómo va cada unidad: vencidas, por vencer y abiertas de hoy; y, de las recibidas en el año elegido, asuntos, cuántas se valoraron por primera vez en diez días hábiles y la mediana de días. La unidad es la de la **persona asignada hoy**; lo que no tiene persona va en su propio renglón. Dice cuál tiene más vencidas y cuál más asuntos, y al elegir una se ven sus abiertas. Cada coordinación ve solo su dirección general; directivos, las dos.

## 4. Ciclo de la denuncia

**Propuesta para discutir con las áreas.** AD-01 dejó el catálogo de estados «pendiente de definir con el área sustantiva» y P-14 la equivalencia con lo que ve la ciudadanía. Se propone partir de esto:

| # | Estado interno | Qué significa | Plazo que corre | Lo que vería la ciudadanía (P-14) |
|---|---|---|---|---|
| 1 | Recibida | Guardada, con folio | 3 días hábiles para turnar | Recibida |
| 2 | Por ubicar | Sin punto; falta determinar el área | El mismo de turnado | Recibida |
| 3 | Turnada | Asignada a la coordinación de una dirección general | 10 días hábiles para analizar | En revisión |
| 4 | En análisis de competencia | Con persona asignada | — | En revisión |
| 5a | Returnada | Corresponde a la otra dirección general; **conserva el folio** | Sigue el de 10 días para analizar, sin reiniciarse (DEC-270; por confirmar con la Dirección Jurídica) | En revisión |
| 5b | Remitida a otra autoridad | No es competencia de la Secretaría; sale con oficio. En un Área Natural Protegida federal es el camino normal: llega marcada para la PROFEPA (DEC-226, DEC-235) | 5 días hábiles | Remitida a (autoridad) |
| 6 | Admitida | Expediente integrado | 93 o 90 días hábiles, según el tipo de suelo | En atención |
| 7 | Visita programada | Con fecha interna | — | En atención |
| 8 | Visita practicada | Acta levantada | — | En atención |
| 9 | En procedimiento | Emplazamiento, pruebas, alegatos | — | En atención |
| 10 | Resuelta | Resolución emitida | — | Concluida, con el sentido que autorice la Unidad de Transparencia |
| 11 | Notificada | Resultado notificado en el domicilio o, en la anónima, en el correo (DEC-233) | — | Concluida |
| 12 | Concluida | Cierre del expediente | — | Concluida |

Estados laterales: **Acumulada** a otro expediente; **Concluida sin materia**, cuando los hechos no se acreditan o la información no basta; **Recomendación emitida**, para la vía del artículo 331.

### Pasos permitidos entre estados (DEC-270)

**Propuesta por acordar con las áreas; no es todavía una regla.** El expediente ofrece sólo los pasos de esta tabla que aplican al estado en que va la denuncia y al perfil que la abre. En el sistema, el servidor debe rechazar cualquier otro. «—» quiere decir que el estado no cambia.

| Paso | Desde | A | Quién | Qué se registra |
|---|---|---|---|---|
| Turnar | Recibida, Por ubicar | Turnada | Coordinación | Área y, si no es la que da el punto, el motivo; sin punto, también el punto que ubicó, que debe estar dentro de la Ciudad (DEC-284) |
| Confirmar de recibido | Turnada, Returnada | — | Coordinación | Quién la recibió y cuándo; sólo si está por recibir |
| Retirar el envío | Turnada, Returnada | El anterior | Coordinación | Motivo; sólo quien la envió y mientras no se confirme de recibido |
| Confirmar que se conoce | Cualquiera | — | Coordinación | Que el área conoce la denuncia que le compartieron |
| Asignar | Turnada, Returnada, En análisis de competencia | En análisis de competencia | Coordinación | Persona de atención; antes hay que confirmar de recibido |
| Reasignar | Turnada, Returnada, En análisis de competencia, Admitida, Visita programada, Visita practicada, En procedimiento, Resuelta, Notificada | — | Coordinación | Persona anterior y nueva |
| Admitir | En análisis de competencia | Admitida | Atención | Materia confirmada |
| Returnar a la otra dirección general | Turnada, En análisis de competencia | Returnada | Coordinación | Motivo; queda por recibir en la otra área |
| Devolver a la otra dirección general | Turnada, Returnada, En análisis de competencia | Returnada | Coordinación | Motivo; una vez por área, sólo lo que vino de la otra |
| Decidir qué dirección general la atiende | Returnada | — | Directivos | Área y motivo; sólo si las dos la devolvieron, y ya no se puede devolver. Lo decide la Oficina de la Secretaría, no los directivos de las direcciones generales |
| Dar vista a la otra dirección general | Turnada, Returnada, En análisis de competencia, Admitida, Visita programada, Visita practicada, En procedimiento, Resuelta, Notificada | — | Coordinación | Motivo; no cambia quién la atiende |
| Remitir a otra autoridad | En análisis de competencia | Remitida a otra autoridad | Coordinación | Autoridad, oficio y motivo |
| Acumular a otro expediente | En análisis de competencia | Acumulada | Coordinación | Folio principal, de un expediente abierto de la misma área, y motivo |
| Emitir recomendación | En análisis de competencia | Recomendación emitida | Coordinación | Motivo; sólo si se señaló a una autoridad |
| Programar la visita | Admitida | Visita programada | Atención | Fecha, sólo de uso interno |
| Registrar la visita practicada | Visita programada | Visita practicada | Atención | Fecha |
| Iniciar el procedimiento | Visita practicada | En procedimiento | Atención | Número del expediente administrativo |
| Concluir sin materia | En análisis de competencia, Visita practicada | Concluida sin materia | Coordinación | Motivo |
| Registrar la resolución | En procedimiento | Resuelta | Coordinación | Fecha y sentido |
| Registrar la notificación | Resuelta, Remitida a otra autoridad, Concluida, Acumulada, Concluida sin materia, Recomendación emitida | Notificada, si estaba resuelta y se entregó | Atención, Coordinación | Medio, fecha y resultado; si no se entregó, sigue por notificar |
| Cerrar sin poder notificar | Resuelta, Remitida a otra autoridad, Concluida, Acumulada, Concluida sin materia, Recomendación emitida | Concluida, si estaba resuelta | Coordinación | Motivo; sólo después de un intento fallido |
| Concluir | Notificada | Concluida | Coordinación | Fecha de cierre |
| Regresar al estado anterior | Admitida, Visita programada, Visita practicada, En procedimiento, Resuelta, Notificada, Remitida a otra autoridad, Concluida, Acumulada, Concluida sin materia, Recomendación emitida | El anterior | Coordinación | Motivo; lo registrado se conserva en las actuaciones, pero el paso deja de contar en el tablero (DEC-284) |
| Corregir el punto del mapa | Turnada, Returnada, En análisis de competencia, Admitida, Visita programada, Visita practicada, En procedimiento, Resuelta, Notificada | — | Atención, Coordinación | Punto original y corregido (MA-10) |
| Enviar mensaje a la otra dirección general | Cualquiera | — | Coordinación | El mensaje; sólo en una denuncia que pasó de una a otra o se compartió, y mientras siga abierta |
| Agregar nota | Cualquiera | — | Atención, Coordinación, Capturista | La nota |
| Descargar la ficha en PDF | Cualquiera | — | Atención, Coordinación, Capturista, Directivos | La consulta, en la bitácora |

### A quién se avisa en cada paso (DEC-274)

**Propuesta por acordar con las áreas.** El aviso aparece en la pantalla «Avisos» de cada persona, nunca en la de quien hizo el paso. La última columna marca los pasos que dejan la denuncia «Por notificar»: a quien denunció no le llega nada en automático.

| Paso | Se avisa a | Queda por notificar a quien denunció |
|---|---|---|
| Turnar | La coordinación de la dirección general que la recibe | — |
| Confirmar de recibido | Quien la envió | — |
| Retirar el envío | La coordinación a la que se le había enviado | — |
| Confirmar que se conoce | Quien la envió | — |
| Asignar | La persona asignada | — |
| Reasignar | La persona asignada; la persona que la tenía | — |
| Admitir | La coordinación del área | — |
| Returnar a la otra dirección general | La coordinación de la dirección general que la recibe; la persona que la tenía | — |
| Devolver a la otra dirección general | La coordinación de la dirección general que la recibe; la Oficina de la Secretaría, si las dos ya la devolvieron; la persona que la tenía | — |
| Decidir qué dirección general la atiende | La coordinación de la DGIVA; la coordinación de la DGCORENADR | — |
| Dar vista a la otra dirección general | La coordinación de la otra dirección general | — |
| Remitir a otra autoridad | La persona asignada | Sí |
| Acumular a otro expediente | La persona asignada | Sí |
| Emitir recomendación | La persona asignada | Sí |
| Programar la visita | La coordinación del área | — |
| Registrar la visita practicada | La coordinación del área | — |
| Iniciar el procedimiento | La coordinación del área | — |
| Concluir sin materia | La persona asignada | Sí |
| Registrar la resolución | La persona asignada | Sí |
| Registrar la notificación | La coordinación del área; la persona asignada | — |
| Cerrar sin poder notificar | La persona asignada | — |
| Concluir | La persona asignada | — |
| Regresar al estado anterior | La persona asignada | — |
| Enviar mensaje a la otra dirección general | La coordinación de la otra dirección general | — |
| Agregar nota | La coordinación del área; la persona asignada | — |

Por correo se propone mandar **al momento** solo lo que cambia de manos entre áreas —envíos y devoluciones de la otra dirección general y la decisión de la Oficina de la Secretaría— y las invitaciones; lo demás, en un **resumen diario**. Depende del servicio de correo del SIA (SIA-29).

**El turnado entre las dos direcciones generales.** Se tomó como referencia la forma de turnar del SIGO, sin unir los sistemas ni compartir base.

- Lo que se envía a la otra área queda **por recibir** hasta que su coordinación confirma o lo devuelve con un motivo.
- El área que envió la conserva en **sólo consulta**: ve en qué va, sin los datos de quien denuncia y sin acciones, salvo retirar el envío. Tampoco abre archivos —el soporte de la captura, las fotos ni los documentos—, porque pueden traer esos datos: ve cuántos hay. Así se propone hasta que opine la Unidad de Transparencia (DEC-272).
- Quien la envió por error puede **retirar el envío** mientras la otra área no confirme de recibido; la denuncia vuelve a como estaba y nadie gasta su devolución.
- Cada área puede devolver una denuncia **una sola vez**. Si las dos la devuelven, decide la **Oficina de la Secretaría**, y el área elegida ya no puede devolverla.
- **Dar vista** comparte la denuncia para conocimiento, sin cambiar quién la atiende.
- El plazo total **no se reinicia**; aparte se cuentan los días que la tuvo cada área, desde que se le envía, y juntos suman el total. Que no se reinicie está por confirmar con la Dirección Jurídica.
- Todo cierre se avisa a quien denunció, no sólo la resolución. Un aviso que no se entregó sigue por notificar hasta un nuevo intento o hasta que la coordinación lo cierre con su motivo. Falta que la Dirección Jurídica confirme el alcance del artículo 332 de la Ley Ambiental en estos cierres.

Cinco reglas del ciclo:

1. Ningún cambio de estado sin fecha, persona y nota, y ninguna fecha anterior a la del paso del que depende: la visita, después de admitir; la resolución, después de iniciar el procedimiento; el aviso, después del resultado. De ahí salen todos los indicadores de tiempo.
2. La fecha de la visita programada **no sale del módulo**: difundirla compromete la diligencia.
3. Returnar y remitir son actos distintos y se cuentan por separado. Es lo que la base histórica no permite distinguir.
4. Los plazos se cuentan en días hábiles desde la **fecha de recepción original**, no desde la captura (CP-1, recomendación). En las denuncias en línea es la que guarda el formulario, en hora de la Ciudad (DEC-235).
5. El artículo 332 de la Ley Ambiental obliga a informar a quien denuncia del trámite que recaiga a su denuncia; el plazo en que se le informa sigue abierto (P-07), y el módulo debe poder medirlo en cuanto se fije.

---

## 5. Tablero de indicadores

Cinco grupos. Todos se filtran por año, mes, área, canal, materia y alcaldía. Los años salen de las denuncias registradas y no de una lista fija: el tablero se lleva año con año sin tocar el código (DEC-251). La bandeja, el tablero y el mapa tienen al final de sus filtros un botón «Limpiar filtros», siempre visible (DEC-258).

| Grupo | Indicador | Para qué sirve |
|---|---|---|
| **Operación** | Recibidas, en trámite y concluidas, por año y por mes | Carga de trabajo; comparar un año con otro |
| | Recibidas por canal y por origen | Comparar con la serie histórica (D-19) |
| | Carga por persona asignada | Repartir trabajo; sólo coordinación |
| **Plazos** | Días hábiles hasta el turnado, contra el plazo de 3 | Cumplimiento del Manual |
| | Días hábiles hasta la primera valoración, contra el plazo de 10 | Cumplimiento del Manual; documento 15, §6 |
| | Expedientes dentro y fuera del plazo de 93 o 90 días | Rezago |
| | Tiempo que una denuncia pasa «por ubicar» | Medir el costo de DEC-123 |
| | Días entre la resolución y la notificación | Medir lo que P-07 deje fijado |
| **Resultado** | Proporción con visita practicada, por materia | Línea base: 76.7 % en plásticos de un solo uso |
| | Remitidas a otra autoridad y returnadas, por separado | Responde PB-01 con dato propio |
| | Concluidas sin materia y acumuladas por duplicado | Calidad de lo que entra; documento 15, §6 |
| | Materia declarada frente a materia confirmada | Mide si el paso 1 se entiende; alimenta D-2 |
| **Territorio** | Denuncias por alcaldía, colonia y tipo de zona | Programación de operativos |
| | Proporción en suelo de conservación; en Áreas Naturales Protegidas, locales y federales, y en Áreas de Valor Ambiental, bosques urbanos y barrancas, cada una por separado (DEC-259) | Línea base de las dos primeras, juntas: 4.3 %; 0.2 % en Milpa Alta (D-18) |
| **Canal** | Denuncias anónimas y con datos | Seguimiento de DEC-03 |
| | Notificaciones por correo enviadas y fallidas, en anónimas | Seguimiento de DEC-233 y SIA-29 |
| | Con punto y sin punto; con evidencia y sin ella | Calidad de la captura |
| | Género y rango de edad, sólo en agregado | P-20 resuelta (DEC-225, DEC-234); falta que el SIA asuma publicar la desagregación |

**Lo que la maqueta propone, por acordar (DEC-246).** El turnado y la primera valoración se cuentan en días hábiles desde la recepción original; la primera valoración es la primera vez que la denuncia se admite, returna, remite, recomienda o concluye. El género y la edad sólo van en agregado.

**Cómo se protegen género y edad (DEC-284, modifica DEC-246).** Se muestran sólo sin filtros, en pantalla y en la descarga: con filtros, unas pocas denuncias bastarían para saber el dato de una persona. Una cifra menor que 3 dice «No se muestra»; si hay alguna, también los ceros, porque un cero a la vista diría que la persona está en otro renglón. Si quedara una sola cifra oculta, o si la suma de las ocultas las delatara, se oculta además la que sigue, y las que valgan lo mismo. Con menos de tres denuncias por renglón en promedio no se muestra ninguna. El mínimo de 3 es de prueba: lo confirma la Unidad de Transparencia. **Salen de un corte fijo, con su fecha a la vista:** si cambiaran con cada paso, bastaría returnar una denuncia y retirar el envío para saber el dato de esa persona. En la maqueta el corte se toma al abrir la página; en el sistema tendría que ser por periodos cerrados, por ejemplo cada mes. **Lo que esto no cubre:** quien compare dos cortes con pocas denuncias entre uno y otro puede ver qué cifra subió. El periodo también lo confirma la Unidad de Transparencia.

**Lo que cambió (DEC-251).** Por instrucción de Liber Saltijeral, el tablero ya no reporta las celdas UGA con denuncia reiterada; el mapa operativo conservaba su cuenta por celda UGA hasta que DEC-257 retiró las UGA de todo el sistema. Suelo de conservación, Áreas Naturales Protegidas y Áreas de Valor Ambiental se cuentan por separado, cada denuncia en la zona que dio el cruce del formulario. Y el tablero y el mapa se filtran por año, con un cuadro de recibidas, en trámite y cerradas por año: los años salen de las denuncias, de modo que el que llegue aparece solo.

---

## 6. Datos que el módulo agrega al modelo

El formulario captura la denuncia; el módulo agrega su trámite. Deben entrar al contrato de datos de la fase 2 (SIA-02, SIA-03) aunque se construyan después:

- **Trámite:** estado, fecha y hora de cada cambio, persona que lo hizo, nota.
- **Turnado:** área actual y un renglón por cada turno —área, de cuál viene, si es para atender o para conocimiento, quién y cuándo la envió, quién y cuándo la recibió, o cuándo la devolvió, y el motivo— (D-13, DEC-270). El área inicial y la remisión ya vienen del formulario (`dg`, `remite_a`, DEC-235).
- **Análisis:** materia confirmada, persona asignada, motivo de returnado o remisión, autoridad de destino, oficio.
- **Resultado:** fechas de la visita programada y de la practicada, sentido de la resolución, tipo de conclusión, número de expediente administrativo. Cada uno se pide en el paso donde nace, y la materia confirmada, al admitir (DEC-270).
- **Notificación:** medio —domicilio o correo—, fecha, y en el correo el resultado del envío (DEC-233, SIA-29).
- **Vínculos:** expediente principal cuando hay acumulación.
- **Canal y origen:** los de AD-03 —canal, origen, fecha de recepción original, folio de origen, quién recibió, quién capturó, fecha de captura y soporte—.
- **Corrección de ubicación:** punto original y punto corregido, con quién y cuándo.

Las fechas van en ISO 8601 con la zona de la Ciudad, como la de recepción (DEC-235), y la longitud de cada campo de texto sale de `LIMITES`.

---

## 7. Protección de datos

El módulo concentra datos personales de quien denuncia y señalamientos sobre terceros. Siete condiciones de diseño, a confirmar con la Unidad de Transparencia (SIA-20):

1. Acceso por perfil y por área. Directivos ve los datos personales de toda la Secretaría, y cada capturista sólo los de lo que capturó (DEC-256, que responde MA-04 y cambia lo que aquí se proponía: que el perfil de consulta nunca los viera).
   La dirección general que envió una denuncia a la otra, o a la que se la compartieron, la consulta sin los datos de quien denuncia, también en la descarga (DEC-270).
2. Bitácora de consultas, no sólo de cambios.
3. La identidad de quien denuncia no aparece en ningún documento que el módulo genere para la persona denunciada (RN-19).
4. Exportación con datos personales restringida a coordinación y directivos, con motivo, y registrada.
5. Política de conservación y supresión definida antes del primer dato real.
6. El correo de la denuncia anónima es su única vía de contacto y el medio de notificación (DEC-233): el mensaje no lleva datos de la persona denunciada ni de terceros (SIA-29).
7. El género es dato sensible; se trata con el consentimiento general del aviso de privacidad (DEC-234), que la Unidad de Transparencia debe confirmar frente al artículo 14 de la Ley de datos personales (P-02). En el módulo sólo aparece en agregado.

---

## 8. Qué no entra en la primera versión

| No entra | Por qué |
|---|---|
| Sustanciación del procedimiento: órdenes de visita, actas, acuerdos | Fuera del alcance del proyecto (documento 01). El módulo registra hitos, no genera actos |
| Avisos automáticos por correo a quien denuncia con datos | No hay servicio de envío para eso y en esa ruta se notifica en el domicilio (DEC-134). **Sí entra** la notificación por correo de la anónima (DEC-233, SIA-29) |
| Consulta ciudadana por folio | Es AD-02 y va después, sobre estados que el módulo ya registre |
| Interoperabilidad con la PAOT o el INVEA | Etapa 3 |
| Migración de la base histórica | SIA-28; se decide con CP-5 |

---

## 9. Orden de trabajo propuesto

Mismo método que el formulario: primero maqueta, después servidor.

| Paso | Qué se hace | Cuándo puede empezar |
|---|---|---|
| 1 | Acordar este bosquejo y resolver las preguntas del apartado 10 que dependen de la Oficina de la Secretaría | Ahora |
| 2 | Maqueta navegable del módulo con datos ficticios —los escenarios del panel de validación convertidos en unas cuarenta denuncias de prueba—: bandeja, expediente y tablero. No guarda nada. **Hecha (DEC-242 a DEC-249)** y publicada en https://sedemaoficina.github.io/denuncia-ambiental/administracion/ (DEC-250): bloques A, cascarón y datos de prueba (DEC-242), B, bandeja (DEC-243), C, expediente (DEC-244), D, Inicio, tablero y mapa (DEC-245 a DEC-247), E, captura por personal (DEC-248), y F, búsqueda, exportación y administración (DEC-249) | Ahora: el acta ya se firmó (DEC-230) y una maqueta sin persistencia no choca con el documento 11, §6. Los estados son los de la propuesta del apartado 4 hasta que se resuelva P-14 |
| 3 | Variante «modo captura» del prototipo del formulario (AD-03) | **Hecho:** «Versión 37» (DEC-248) |
| 4 | Sesión con la DGIVA y con la DGCORENADR sobre estados, perfiles y vistas, con la maqueta a la vista | En cuanto exista la maqueta |
| 5 | Pase de diseño de la maqueta, pantalla por pantalla —jerarquía, espacios, gráficas, que cada pantalla se entienda a primera vista—, con capturas de antes y después para que Liber Saltijeral decida. La identidad gráfica no cambia: viene del formulario | Adelantado al paso 4 por instrucción de Liber Saltijeral, solo en forma (DEC-265, que modifica DEC-255); lo que cambie en la sesión se retoca después |
| 6 | Construcción: captura por personal, después bandeja y expediente, después tablero y mapa | Fase 5 (documento 11), sobre el contrato de la fase 2 |

---

## 10. Preguntas que abre

Clave `MA-NN`. Las seis primeras puede resolverlas la Oficina de la Secretaría; las demás son de las áreas. Están respondidas MA-03 y MA-05 (DEC-269), MA-04 (DEC-256) y MA-15 (DEC-263).

| Clave | Pregunta | Recomendación |
|---|---|---|
| **MA-01** | ¿El módulo va en la misma dirección web que el formulario o en otra? | **Respondida (DEC-288):** otra, dentro del SIA y con el mismo control de acceso del tablero del SIA. Separa lo público de lo interno y evita exponer la entrada del personal en el sitio ciudadano |
| **MA-02** | ¿Dónde vive la versión funcional de la etapa 2: en el servidor del SIA o en una solución provisional con hojas de cálculo? | **Respondida (DEC-288):** servidor del SIA. Una hoja de cálculo no da acceso por perfil ni bitácora de consultas, y son datos personales. La maqueta no depende de esta decisión |
| **MA-03** | ¿Hasta dónde llega el registro: hasta el turnado y la visita, o hasta la resolución? | **Respondida (DEC-269), por acordar con las áreas:** hasta la resolución y su notificación, **como hitos con fecha**, sin gestionar los documentos del procedimiento |
| **MA-04** | ¿La Oficina de la Secretaría consulta con o sin datos personales? | **Respondida (DEC-256): con ellos.** Directivos los ve y los descarga, con motivo y registro en bitácora. La recomendación era «sin ellos, salvo requerimiento registrado»; falta que la Unidad de Transparencia lo confirme (SIA-20) |
| **MA-05** | ¿Se agrega el perfil de coordinación? | **Respondida (DEC-269), por acordar con las áreas:** sí. Sin quien asigne, la bandeja no reparte trabajo |
| **MA-06** | ¿El tablero tendrá una versión pública? | **Respondida (DEC-289):** no por ahora; decidirlo junto con PB-20 |
| **MA-07** | ¿Qué estados reconoce cada dirección general, y cuáles puede ver la ciudadanía? | Partir de la tabla del apartado 4 (P-14, PB-15) |
| **MA-08** | ¿La DGCORENADR opera su bandeja en este módulo? | Sí, y debe verlo antes de construirse (PB-14, CP-4); también remite desde ahí las de Áreas Naturales Protegidas federales |
| **MA-09** | ¿Quién captura lo que llega por otros canales? | CP-2, abierta |
| **MA-10** | ¿Quién puede corregir el punto del mapa y returnar? | Atención propone, coordinación autoriza |
| **MA-11** | ¿Qué calendario de días inhábiles se usa? | El del Acuerdo que publica cada año la Jefatura de Gobierno en la Gaceta Oficial, cargado por el SIA (DEC-275). El de 2026 ya está. Faltan el de 2027, cuando se publique, y el de 2025; de ese año solo están los días que fija el artículo 71 de la Ley de Procedimiento Administrativo de la Ciudad de México. Por confirmar con la Dirección Jurídica: si alcanza a los plazos internos, porque el numeral segundo, fracción II, del Acuerdo exceptúa las visitas de verificación y lo que solo tiene efectos dentro de la Administración Pública |
| **MA-12** | ¿Quién redacta y firma el correo con que se notifica el resultado a la persona anónima, y desde qué cuenta sale? | La dirección general que recibe, con plantilla acordada con la Unidad de Transparencia y una cuenta institucional del SIA (SIA-29). *Pregunta de la versión 0.2* |
| **MA-13** | ¿Quién ubica las denuncias que llegan sin punto y que el servidor no pudo ubicar (SIA-09)? Mientras no tienen punto no son de ningún área | Que las vean las dos direcciones generales en «Por ubicar» y que la turne la que la ubique, como hace la maqueta (DEC-243). La alternativa es que las ubique quien capture (MA-09). *Pregunta nueva de esta versión* |
| **MA-14** | ¿Cómo se corrige un dato después de enviada la denuncia? Hoy el bosquejo sólo prevé corregir el punto. Faltan: la persona pide rectificar su nombre o su domicilio; el capturista transcribió mal; el personal cambió un estado o turnó por error; la persona desiste; o pierde su acuse | **Respondida (DEC-289), por acordar con las áreas:** una sola acción, «Corregir un dato», en el expediente, para atención y coordinación, que pide motivo, conserva el valor anterior y deja quién, cuándo y por qué en las actuaciones; el estado sólo se revierte con autorización de coordinación; el desistimiento se registra como actuación y no borra; el acuse se vuelve a descargar con la consulta por folio y clave (SIA-27). Qué prevén la ley de datos personales y el procedimiento de denuncia lo confirma la unidad jurídica |
| **MA-15** | ¿La maqueta adopta, en el pase de diseño (DEC-255), el menú lateral estándar de la Secretaría (`estandares-sia/barra-lateral`), con la cuenta dentro del menú? Hoy el menú va arriba y la cuenta en la esquina superior derecha (DEC-260) | **Resuelta (DEC-263, 20 dic 2026):** sí, y desde ya, no en el pase de diseño. La cuenta queda al pie del menú, en la variante directa del estándar, con «Mi perfil» y «Cerrar sesión» |
| **MA-16** | Si las dos direcciones generales se devuelven una denuncia, ¿quién decide? | Que cada una pueda devolverla una sola vez, con motivo, y que después decida la Oficina de la Secretaría, sin nueva devolución y sin que intervengan los directivos de las dos direcciones generales (DEC-270, DEC-271). *Pregunta nueva de esta versión* |
| **MA-17** | ¿El plazo se reinicia cuando la denuncia pasa a la otra dirección general? | Que no: el total corre desde la recepción original y aparte se mide el tiempo de cada área. Por confirmar con la Dirección Jurídica (DEC-270). *Pregunta nueva de esta versión* |
| **MA-18** | ¿Todo cierre se avisa a quien denunció —remisión, acumulación, conclusión sin materia, recomendación—, y no sólo la resolución? | Que sí. La Dirección Jurídica debe confirmar el alcance del artículo 332 de la Ley Ambiental en estos cierres (DEC-270). *Pregunta nueva de esta versión* |
| **MA-19** | ¿A quién se avisa en cada paso, y qué sale por correo? | La tabla de avisos del apartado 4: en pantalla, todo; por correo al momento, solo lo que pasa de un área a otra, y lo demás en un resumen diario (DEC-274). *Pregunta nueva de esta versión* |
| **MA-20** | ¿Son esas las unidades de cada dirección general, y qué perfil lleva cada puesto? | Usar la estructura del SIGO, que cada dirección general la confirme y que el perfil lo asigne su coordinación (DEC-274). *Pregunta nueva de esta versión* |
| **MA-21** | ¿Cuánto dura la invitación para activar la cuenta? | 72 horas, cifra de prueba; la fija el SIA (DEC-274). *Pregunta nueva de esta versión* |
| **MA-22** | ¿Una persona de atención puede dar un paso en una denuncia asignada a otra de su misma dirección general? | Que sí, para cubrir ausencias, y que quede quién lo hizo; el botón principal se destaca solo a quien la tiene asignada (DEC-274). *Pregunta nueva de esta versión* |
| **MA-23** | ¿La papeleta de turno sirve para la entrega en físico, y qué debe llevar? | La del SIGO, en media carta y sin datos de quien denuncia (DEC-275). *Pregunta nueva de esta versión* |
| **MA-24** | ¿A qué hora sale el resumen de la mañana, y quién lo recibe? | A las 8:00 h de cada día hábil, a coordinación, atención y directivos con algo pendiente (DEC-282). *Pregunta nueva de esta versión* |
| **MA-25** | ¿El módulo tiene su propia contraseña o se entra con la cuenta única del SIA? | La cuenta única del SIA; estas pantallas valen para ella. Lo decide el SIA (SIA-23, DEC-282). *Pregunta nueva de esta versión* |
| **MA-26** | ¿Quién atiende los «Problemas reportados» y en cuánto tiempo responde? | Administración del SIA; el mismo día hábil si alguien no puede seguir trabajando (DEC-282). *Pregunta nueva de esta versión* |
| **MA-27** | ¿La denuncia cuenta para la unidad de la persona asignada, o la coordinación debe asignarla a una unidad? | A la unidad de la persona asignada: no agrega un paso (DEC-282). *Pregunta nueva de esta versión* |
| **MA-28** | ¿Quién ve el tablero por unidad? | La coordinación, el de su dirección general, y directivos, los dos; atención no, para que no se lea como comparación entre personas (DEC-282). *Pregunta nueva de esta versión* |

---

## 11. Relación con otros documentos

| Documento | Qué aporta a este módulo |
|---|---|
| 03 · Marco jurídico | Fundamento con que recibe cada dirección general (artículos 188 y 191 del Reglamento Interior) y el artículo 332 de la Ley Ambiental |
| 05 · Decisiones | AD-01, AD-02, AD-03; P-07, P-14, P-21; CP-1 a CP-5; DEC-226, DEC-232, DEC-233 y DEC-235 |
| 09 · Mapeo de campos | Lo que se muestra en la sección «Denuncia» del expediente; se genera del código |
| 10 · Variantes | Las ramas del formulario, que son las combinaciones que la bandeja tiene que poder filtrar |
| 15 · Resistencia al abuso | Marcas de revisión, duplicados e indicadores de calidad |
| 17 · Base histórica | Líneas base y preguntas PB-01 a PB-20 |
| 19 · Folios | Serie única; el área es dato del expediente |
| 20 · Servidor del SIA | SIA-23 a SIA-29 |
