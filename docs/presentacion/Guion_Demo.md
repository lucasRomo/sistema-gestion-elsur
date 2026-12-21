# GestaPro: guion de la presentación final

La presentación dura 30 minutos: unos 6 de PowerPoint y 23 de demo en vivo.
La demo no es un recorrido por pantallas: cuenta **un día de trabajo del local**, de la apertura al cierre. Cada parte es uno de los ciclos de trabajo de todos los días (atender, producir, cobrar, reparar, comprar, controlar), y en cada una el sistema avisa o frena algo.
Todo se ensayó con los datos de la rama `demo`. Los textos entre comillas son los que aparecen en pantalla y las frases en cursiva son para decir; no hace falta decirlas igual, son la idea.

## El día en ocho partes

| # | Ciclo de trabajo | Lo que se aprecia | Quién | Tiempo |
|---|---|---|---|---|
| – | PowerPoint (las notas del orador tienen el texto) | – | Lucas y Lisandro | 0:00 a 6:30 |
| 1 | Abrimos el local | Sin caja abierta no se cobra; el vuelto sale solo | Lucas | 6:30 a 8:30 |
| 2 | Entra un trabajo grande | Aviso de stock crítico antes de comprometerse; el presupuesto no toca caja ni stock | Lucas | 8:30 a 11:30 |
| 3 | El taller lo produce | Tablero, responsable, línea de tiempo y descuento automático de insumos | Lisandro | 11:30 a 13:30 |
| 4 | El cliente retira y paga | Saldo pendiente, límite de crédito, comprobante de transferencia con foto | Lisandro | 13:30 a 17:00 |
| 5 | Se rompe una máquina | Consulta al asistente, reporte de la falla, aviso al cargar un pedido, arreglo | Lucas | 17:00 a 21:00 |
| 6 | Llega el proveedor | Remito leído con IA, conversión de cajas a unidades | Lisandro | 21:00 a 24:00 |
| 7 | La administración | Cliente al límite, repositorio con recetas, usuario nuevo y permisos | Lisandro | 24:00 a 26:00 |
| 8 | Cerramos el día | Informes, celular de solo consulta, arqueo con faltante y auditoría | Lucas | 26:00 a 29:00 |

Queda un minuto de margen. Si vienen atrasados, se acorta en este orden: la línea de tiempo de la parte 3, los opcionales de la parte 7, y después la parte 7 entera.

**Datos que tiene la demo** (para mencionar si preguntan, o al pasar por cada pantalla): cinco meses de uso, con:
- 1.945 pedidos en todos los estados (presupuestos, pendientes, en proceso, pausados, finalizados, entregados, cancelados y devueltos), todos con su línea de tiempo;
- pagos en efectivo y por transferencia; 39 transferencias tienen la foto del comprobante adjunta;
- 100 clientes (32 con deuda en cuenta corriente, uno justo en el límite y 5 dados de baja) y 25 proveedores;
- 74 insumos (unos 15 en stock crítico) y 175 productos, 111 de ellos con receta y 2 dados de baja;
- 16 máquinas con 27 incidencias registradas (cada máquina está disponible solo si está operativa);
- 86 documentos en el repositorio (46 apuntes y 40 libros), todos con receta: cada página impresa descuenta una hoja A4;
- 150 turnos de caja con arqueo, 2.564 movimientos de caja, 73 compras a proveedores, 111 mermas y 14 usuarios, más un perfil de permisos que quedó sin usuario (perfil huérfano).

---

## Antes de presentar

**Los datos se reinician solos**
- Todos los días a las 5:00 y cada vez que el backend arranca, la demo vuelve a los datos originales: lo que se cargue ensayando se borra.
- Hay un cron en cron-job.org ("GestaPro demo") que llama a la demo cada 10 minutos, así Render no se duerme y el reinicio de las 5:00 se hace. Después de la presentación se puede apagar desde cron-job.org.

**El día anterior**
- Abrir https://gestapro-demo.vercel.app y hacer el recorrido una vez entero, mirando este guion.

**Una hora antes**
- Si ese día alguien usó la demo (por ejemplo, ustedes ensayando), reinicien el servicio en Render (*Manual Deploy → Restart service*) y esperen a que diga *Live*. Si no, los pedidos del guion van a figurar como ya entregados.
- Nadie más tiene que usar la demo hasta que termine la presentación: todos comparten la misma base de datos.

**10 minutos antes**
- Abran la demo, entren como Dueño y esperen a que cargue el panel (con el cron no debería estar dormida; si lo está, tarda uno o dos minutos).
- En esa misma pestaña, abran **Informes** una vez, esperen a que se vaya "Consolidando métricas" (3 a 4 segundos) y vuelvan al Panel principal. Así, en la parte 8 Informes aparece al instante. No recarguen la página (F5) después, porque eso lo borra.
- Dejen abiertas estas pestañas:
  1. El PowerPoint en modo presentación.
  2. Chrome normal con la demo, después de tocar "Entrar como Dueño", parado en el Panel principal.
  3. Una ventana de incógnito (Ctrl+Shift+N) con la demo, sin entrar todavía (es para el Empleado, en la parte 7).
- Tengan a mano en la compu el remito de prueba **`docs/presentacion/remito_demo.jpg`** (para la parte 6; está en la rama `demo`).
- Si el proyector es de baja resolución, bajen el zoom de Chrome a 90% (Ctrl y -). En una pantalla angosta, las tarjetas del panel y la Matriz de Permisos se desplazan de costado.

**Pedidos que usa el guion:** #1894 (Escuela Los Ceibos, en proceso), #1914 (Consumidor Final que debe), #1849 (Librería Punto y Aparte, al límite de crédito), #1879 (Oliva Arquitectura, pausado por el plotter) y #1944 (Panadería La Espiga, pagado por transferencia con comprobante).

**Plan B si Render no responde**
1. Levantar la demo local con `uat/INICIAR_MUESTRA.cmd` (usa la misma carga de datos que Render).
2. Si tampoco anda, mostrar el video `docs/ventas/GestaPro_Promo_General.mp4` y contar el recorrido sobre las capturas del PowerPoint.

---

## PowerPoint (6 minutos y medio)

El texto de cada diapositiva está en las notas del orador del PowerPoint, con quién habla y cuánto tiempo.

Frase para pasar a la demo: *"Vamos a hacer de cuenta que es un día normal en el local: abrimos, atendemos, producimos, entregamos, se nos rompe algo, compramos y cerramos la caja."*

---

## 1. Abrimos el local (Lucas, 2 minutos)

Arrancamos en el **Panel principal**, como el dueño a primera hora (entraron como Lucía, la dueña). Antes de tocar nada, el panel ya dice lo que importa:
- en notificaciones, que la caja está **cerrada**;
- en "Falta de Stock", los insumos por debajo del mínimo (y el número naranja de *Insumos* en el menú);
- en el menú, los pedidos del taller (violeta) y los atrasados (rojo).

Llega alguien a sacar fotocopias. Cargamos la venta rápida en *Buscar Producto*: `Fotocopia B/N A4 simple faz`, Enter, cantidad `20`, *Agregar*, y cobramos (*Elegir Metodo de Pago* → *Exacto* → *Procesar Cobro*). El sistema no deja: **"La Caja No está Abierta. Por favor, inicie turno antes de continuar."**
*"Si nadie abrió la caja no se puede cobrar: así toda la plata del día queda en un turno, con su responsable."*

Abrimos la caja (menú **Caja** → *Iniciar Caja del Día* → `30000` → *Abrir Caja* → *Abrir*), volvemos al panel y repetimos la venta. Esta vez paga con un billete: tocamos *$5.000,00* y el sistema muestra **"Vuelto: $3.400,00"** → *Procesar Cobro*.
*"En el mostrador se puede hacer todo con el teclado: Enter agrega, F2 cobra y Esc cancela."*

## 2. Entra un trabajo grande (Lucas, 3 minutos)

Sofía Cabrera pide 3 anillados con 120 copias doble faz, pero todavía no confirma: quiere el precio. Lo cargamos como **presupuesto**, que es lo que nos pidieron en la presentación anterior.

En **Crear Pedido** agregamos `Anillado hasta 100 hojas` (3) y `Fotocopia B/N A4 doble faz` (120); en este formulario se hace clic en la sugerencia. Mientras se carga, abajo se ve el **"Impacto Estimado en el Stock"**: cuánto papel, espirales y tapas va a consumir y cuánto queda.

Al tocar *Siguiente* aparece la validación: **"Stock Restante Crítico"** con el Espiral 12 mm.
*"Antes de comprometer el trabajo, el sistema avisa qué insumo va a quedar justo. No bloquea: decide el que atiende."* → *Continuar*.

En los datos del comprobante elegimos a **Sofía Cabrera**, a **Tomás Aguirre** como responsable (al lado de cada empleado dice cuántos pendientes tiene, para repartir el trabajo), estado **PRESUPUESTO (Solo Guardar)** y la entrega para pasado mañana. El botón cambia solo a *Guardar Presupuesto* → *Finalizar*.
*"Un presupuesto no mueve la caja ni el stock: queda guardado hasta que el cliente diga que sí."*

La clienta confirma por WhatsApp. En **Pedidos Pendientes**, pestaña **Presupuestos**, buscamos `Cabrera` → *Más* → *Modificar Estado Proceso* → **PENDIENTE** con el motivo `La clienta aprobó por WhatsApp`. Ahora sí entra a la cola del taller y el contador sube uno.

## 3. El taller lo produce (Lisandro, 2 minutos)

En la pestaña **Taller**, el botón **Tablero** muestra la cola como un tablero: Pendiente, En proceso, Pausado y Finalizado. Cada tarjeta tiene su responsable y cuánto falta para la entrega (los atrasados, en rojo). Volvemos a **Lista**.

Para ver la historia de un pedido, buscamos `Monz` → **#1894, Escuela Secundaria Los Ceibos** → *Más*: la **línea de tiempo** tiene la seña, el cambio de empleado, dónde está y las pausas con su motivo.
*"Esto antes se decía de palabra: quién lo tiene, dónde está y por qué se frenó."*

Producimos el pedido de Sofía: `Cabrera` → *Más* → **EN PROCESO** (`En máquina`) y después **FINALIZADO** (`Listo para retirar`).
*"Al finalizar, el sistema descuenta solo los insumos de la receta: papel, espirales y tapas. Nadie tiene que acordarse de bajar el stock."*

## 4. El cliente retira y paga (Lisandro, 3 minutos y medio)

La plata se controla en el momento de entregar. Tres casos del día:

**Paga todo.** Sofía viene a retirar: *Cobrar / Pago* → `21000` en efectivo → *Procesar Cobro* → *Sí, ingresar* → el comprobante dice "PAGADO TOTAL". Después **ENTREGADO**, y el pedido pasa al Historial de Pedidos.

**Alguien sin cuenta que debe plata.** Buscamos `Consumidor` con el filtro **FINALIZADO** → **#1914** → **ENTREGADO**. El sistema frena: **"No se puede entregar. El Consumidor Final tiene un saldo pendiente de $11.800,00…"**
*"A alguien que no está registrado no le podemos fiar."* Cobramos los $11.800 y ahí sí se entrega.

**Un cliente con cuenta corriente.** Buscamos `Villalba` → **#1849, Librería Punto y Aparte** → **ENTREGADO**. Salta **"Límite de Crédito Superado"**: debía $219.600, este pedido suma $64.480 y llegaría a $284.080, con un límite de $250.000. Se puede subir el límite, autorizar solo esta vez, cobrar ahora o cancelar. Elegimos *Autorizar Solo Esta Vez* y el saldo pasa a su cuenta corriente.

**Y los que pagan por transferencia.** Buscamos `Lencina` → **#1944, Panadería La Espiga** → *Más* → **Comprobantes**: el pago de $61.272 por transferencia tiene la foto del comprobante adjunta. Con el ícono del ojo (*Ver Comprobante Adjunto*) se abre la imagen.
*"Cada transferencia queda con su comprobante, así a fin de mes se puede controlar contra el banco."*

## 5. Se rompe una máquina (Lucas, 4 minutos)

A media mañana la anilladora deja de perforar. El empleado nunca reportó una falla, así que le pregunta al **asistente** (botón **?** violeta, arriba a la derecha): `¿Cómo reporto una máquina rota?`. La respuesta sale en la ventanita del chat, con los pasos y el menú donde está.
*"El asistente conoce el sistema y el módulo en el que estás; no hace falta llamar a nadie."* Cierren el chat.

En **Equipos / Máquinas** ya se ve que el **Plotter HP T830** está *Fuera de servicio* desde ayer (por eso está pausado el pedido de Oliva Arquitectura) y la Laminadora en *Mantenimiento*. Botón **Reportar Falla**: **Anilladora eléctrica**, urgencia **ALTA**, `No perfora: se trabó el peine y hace ruido el motor` → *Registrar e Inhabilitar* → *Reportar*. La anilladora pasa a **FUERA DE SERVICIO** y deja de estar disponible.
*"La falla se puede reportar también desde el celular: es lo único que se carga desde ahí, porque uno está parado al lado de la máquina."*

Justo entra un pedido que necesita esa máquina: Silvina Bustos (docente) quiere 2 anillados con 80 copias doble faz y deja una seña. En **Crear Pedido** cargamos `Anillado hasta 100 hojas` (2) y `Fotocopia B/N A4 doble faz` (80) → *Siguiente*. Aparecen **dos avisos seguidos**:
1. **"Stock Restante Crítico"** (otra vez el espiral) → *Continuar*;
2. **"Maquinaria Fuera de Servicio"**: "Anillado hasta 100 hojas · Equipo: Anilladora eléctrica".
*"Avisa pero no bloquea: el trabajo puede hacerse en otra máquina, o se le avisa al cliente la demora."* → *Continuar de todos modos*.

Completamos: cliente **Silvina Bustos**, el empleado con menos pendientes, **PENDIENTE**, entrega mañana a las 17:00 y **seña de $3.000** → *Confirmar Pedido* → *Finalizar*. Sale el comprobante de la seña, que entra a la caja del turno.

Por la tarde viene el técnico. En la fila de la anilladora, el primer botón abre el **historial de incidencias**: está la de hoy y las anteriores, cada una con su arreglo y lo que costó. *Pasar a Mantenimiento* (`Se desarmó el peine y se cambió la correa`) y después *Resolver / Operativa* (`Peine alineado y correa nueva, perfora bien`) → *Dar alta*. La anilladora vuelve a **OPERATIVA** y disponible.
*"Cada máquina tiene su historia: cuántas veces falló, qué se le hizo y cuánto costó. Eso después aparece en los informes."*

## 6. Llega el proveedor (Lisandro, 3 minutos)

El stock baja solo con cada trabajo; ahora hay que reponer. En **Insumos**, el botón *Stock Crítico* muestra lo que está en el mínimo o por debajo, por ejemplo **Espiral 20 mm: 22 unidades, mínimo 30**.

Llegó el remito de Papelera Litoral y nadie quiere tipearlo. En **Compra de Insumos** → **Cargar con IA** → elegimos `remito_demo.jpg` → **Escanear Comprobante** (tarda entre 2 y 10 segundos). Aparecen los 5 renglones del remito (papel A4, papel A3, espirales de 12 mm, tapas y contratapas), cada uno con su cantidad, su precio y **"Existe en BD"**. A veces asocia la resma A4 al insumo *Papel A4 75 g* y a veces al producto *Resma A4 75 g*: existen los dos, cualquiera está bien.
*"La IA lee la foto y la cruza con nuestro catálogo: no inventa productos, propone los que ya existen, y uno revisa antes de cargar."*

*Cargar ítems a la Compra*, y a mano sumamos una caja de `Espiral 20` (*Añadir a la Lista*). Proveedor **Papelera Litoral**, pago **Transferencia** (son $192.600, así no sale del cajón) → *Confirmar compra* → *Registrar* → comprobante de egreso.

De vuelta en **Insumos**, el Espiral 20 mm tiene **1 Caja** cerrada. *Abrir / Convertir Bulto* → *Convertir* → pasa a **72 unidades** sueltas y sale de la lista de críticos.
*"Se compra por caja o por resma y se consume por unidad o por hoja: el sistema hace la conversión."*

## 7. La administración (Lisandro, 2 minutos)

Un repaso de lo que el dueño mira de vez en cuando:
- **Clientes**: buscamos `Luque`. El **Taller Mecánico Luque** debe $30.000 con un límite de $30.000, y el saldo aparece **en rojo** (los que están cerca, en amarillo). El filtro **Desactivado** muestra los 5 clientes dados de baja: no se borran, se desactivan.
- **Repositorio Digital**: los apuntes y libros de las cátedras. Buscamos `Quiroga` y aparece la vista previa del PDF, las páginas y el precio. *"Cada documento tiene su receta: si el apunte tiene 4 páginas, al imprimirlo se descuentan 4 hojas."* *Crear Pedido de Impresión* arma el pedido con ese archivo (no hace falta seguir).
- **Gestión de Usuarios**: **Ezequiel Toledo** se registró solo y está *Pendiente*. Lo editamos, Estado **Activo** → *Guardar Cambios* → *Confirmar*.
- Opcional: en la fila de Tomás Aguirre, *Ver o restablecer contraseña* pide la contraseña del administrador (en la demo sirve cualquiera) y muestra la clave del empleado o deja poner una nueva.
- **Matriz de Permisos**: qué módulos ve cada perfil. Opcional: **Perfiles huérfanos** muestra `PERFIL_CAMILA.DUARTE`, un perfil que quedó sin usuario; se pueden ver sus permisos y asignárselo a alguien.
- En la **ventana de incógnito**, *Entrar como Empleado* (Tomás): su menú no tiene Informes, Matriz ni Gestión de Usuarios, y si escribe la dirección de Informes a mano no lo deja entrar. Cierren esa ventana.

## 8. Cerramos el día (Lucas, 3 minutos)

**Informes** → **Mes** (no *Hoy*, que tiene solo lo de esta demo). Pasamos por *Finanzas y Caja* (ingresos y medios de pago), *Rendimiento y Operaciones* (pedidos por empleado) y *Auditoría y Control* (arqueos con diferencias, mermas y fallas de máquinas, incluida la de la anilladora de hoy). Cada informe se exporta a PDF y se puede comparar con otro período.

El dueño no siempre está en el local: con F12 → Ctrl+Shift+M (modo celular) y recargando aparece el **"Resumen del día"**: caja, pedidos en taller y atrasados, stock bajo, máquinas con problemas y notificaciones.
*"En el celular solo se consulta: los pedidos, la caja y las compras se cargan en la computadora del local."* Vuelvan con Ctrl+Shift+M y recarguen.

Hora de cerrar. En **Caja** están todos los movimientos del día: la venta, la seña, los cobros y la compra. *Cerrar Turno y Arqueo* muestra lo que debería haber en el cajón; escribimos **$500 menos** → *Revisar Diferencia* → **"¡Los números no coinciden!… Faltante de $500"** → motivo `Vuelto de más a un cliente` → *Confirmar y Cerrar Turno*.

Último: **Historial de Actividad**. Arriba de todo están los cambios delicados del día (Ezequiel Toledo activado, el espiral de 22 a 72 unidades, la anilladora), cada uno con usuario y hora.
*"Lo delicado queda registrado: quién, cuándo, qué había antes y qué quedó."*

Frase final: *"Esto es GestaPro: el local entero en un solo sistema, y el dueño con el negocio en el bolsillo. ¿Preguntas?"*

---

## Preguntas que pueden hacer

- **¿Con qué está hecho?** React en el frontend, Spring Boot (Java) en el backend y PostgreSQL como base de datos. La demo está publicada en Vercel y Render.
- **¿Cómo lo organizaron?** Con Scrum: 142 historias de usuario en 6 épicas y 6 sprints (más el Sprint 0), con el 100% de los puntos comprometidos terminados en cada uno. Está en la carpeta *Seguimiento de Proyecto*.
- **¿Por qué la máquina rota no bloquea la venta?** Lo pidió el negocio: a veces el trabajo se hace en otra máquina o se le avisa al cliente la demora. El sistema avisa y deja registro.
- **¿Las contraseñas se guardan a la vista?** No. Para entrar se usa un hash BCrypt. El dueño puede consultar la clave de un empleado porque el local lo pidió, pero esa copia se guarda cifrada y solo la ve el perfil administrador.
- **¿El asistente usa internet?** Sí: usa la IA de Google (Gemini) con el manual de usuario de GestaPro. Responde cómo hacer las cosas en GestaPro; no ve ni cambia los datos.
- **¿Qué pasa si se cae algo?** Hay respaldo manual y automático, y se puede restaurar desde Configuración.
- **¿Anda con mucho volumen?** La demo tiene cinco meses de uso: casi 2.000 pedidos, 2.500 movimientos de caja y 175 productos. Los tiempos medidos están en la sección siguiente.
- **¿Los libros del repositorio son reales?** Los títulos son clásicos de dominio público, textos legales y manuales de cátedra inventados. Los PDF de la demo son extractos de muestra.
- **¿Cómo funciona el escáner de remitos?** Usa la IA de Google (Gemini). Se le manda la foto junto con nuestro catálogo de insumos y productos, y devuelve los renglones asociados a lo que ya existe. Nunca crea ítems nuevos y la persona revisa todo antes de registrar la compra.
- **¿Qué quedó afuera?** La venta por internet, la logística y la facturación impositiva avanzada (son los límites del estudio inicial).

---

## Tiempos de carga (medidos en Render el 17 y 18/12/2026)

Medidos con un navegador real contra https://gestapro-demo.vercel.app, con todos los datos de la demo cargados: desde que se toca el menú hasta que la tabla está llena y no queda ningún "Cargando".

| Pantalla | Qué carga | Tiempo |
|---|---|---|
| Render dormido (primer ingreso) | arranque del servidor | 1 a 2 minutos |
| Panel principal | cola del taller, stock bajo, caja | 1,9 s (5 s el primero después de arrancar) |
| Pedidos Pendientes | 53 pedidos en el taller | 0,5 s |
| Historial de Pedidos | 50 por página, de casi 1.900 | 0,5 s |
| Crear Pedido | productos, clientes y recetas | 0,5 a 2 s |
| Caja | turno y movimientos del día | 0,8 a 1 s |
| Repositorio Digital | 86 documentos y la vista previa del primero | 1 s |
| Insumos / Productos | 74 insumos / 175 productos | 0,5 s |
| Compra de Insumos | insumos, productos sin receta y proveedores | 0,5 s |
| Clientes / Proveedores / Máquinas | 99 / 25 / 16 filas | 0,5 s |
| Gestión de Usuarios / Historial de Actividad | 14 usuarios / 50 registros por página | 0,5 s |
| Matriz de Permisos | roles y permisos | 1,2 a 1,6 s |
| Informes | dos meses de pedidos y caja (~800 pedidos, ~1.000 movimientos) | 3 a 4 s la primera vez (antes 8); 0,2 s después |

Qué se arregló al medir:
- **Compra de Insumos** pedía la receta de cada producto por separado (175 pedidos a la vez) y en Render quedaba cargando sin terminar. Ahora trae todas las recetas juntas: 0,5 s.
- **Informes** tardaba unos 8 segundos. Las relaciones de la base se cargan siempre enteras, así que pedir dos meses de movimientos arrastraba cada pedido con sus detalles, historiales y usuarios. Ahora Informes usa consultas que traen solo las columnas que muestra: la respuesta bajó de 9 MB a 2,2 MB y el tiempo a la mitad. Se comparó contra la versión anterior y los 806 pedidos y 1.044 movimientos dan iguales en todo lo que usa la pantalla.
- Además, Informes recuerda lo último que cargó y lo muestra al instante al volver, mientras se actualiza.
- El **Panel principal** pedía la lista de pedidos activos tres veces al mismo tiempo (tarjeta de pedidos, notificaciones y venta rápida); ahora se pide una sola vez.
- Lo que queda es el procesador del plan gratis de Render, mucho más lento que una computadora común (en local, Informes tarda menos de medio segundo).

