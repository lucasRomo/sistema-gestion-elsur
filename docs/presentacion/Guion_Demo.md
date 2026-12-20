# GestaPro: guion de la presentación final

La presentación dura 30 minutos: unos 6 de PowerPoint y 23 de demo en vivo.
La demo cuenta un día de trabajo del local, de corrido. Cada bloque es uno de los flujos de trabajo típicos, y en cada uno salta al menos un aviso del sistema.
Todos los pasos se ensayaron de punta a punta con los datos de la rama `demo`. Los textos entre comillas son los que aparecen en pantalla y las frases en cursiva son para decir.

## Qué se muestra

| # | Flujo de trabajo | Avisos que saltan | Quién | Tiempo |
|---|---|---|---|---|
| – | PowerPoint (las notas del orador tienen el texto) | – | Lucas y Lisandro | 0:00 a 6:15 |
| 1 | Abrir la caja y venta rápida de mostrador | "La Caja No está Abierta", vuelto automático | Lucas | 6:15 a 8:45 |
| 2 | **Crear un pedido como presupuesto** y aprobarlo | "Stock Restante Crítico" | Lucas | 8:45 a 11:45 |
| 3 | El taller: tablero, estados y línea de tiempo | Descuento automático de insumos | Lisandro | 11:45 a 14:15 |
| 4 | Cobrar y entregar | "Saldo pendiente", "Límite de Crédito Superado" | Lisandro | 14:15 a 17:45 |
| 5 | **Reportar una máquina rota, cargar un pedido con seña y arreglarla** | "Stock Restante Crítico" y "Maquinaria Fuera de Servicio" | Lucas | 17:45 a 21:30 |
| 6 | Stock: recetas, stock crítico, **compra leída con IA** y apertura de bultos | Lista de stock crítico | Lisandro | 21:30 a 24:30 |
| 7 | Clientes, repositorio, usuarios y permisos | Cliente al límite, usuario pendiente de aprobar | Lisandro | 24:30 a 26:30 |
| 8 | Informes, celular y cierre de caja con arqueo | "Los números no coinciden" | Lucas | 26:30 a 29:30 |

Si vienen atrasados, lo primero que se puede saltear es el paso 3 del bloque 3 (línea de tiempo), los pasos opcionales del bloque 7 (contraseñas y perfiles huérfanos) y después el bloque 7 entero.

**Datos que tiene la demo** (para mencionar si preguntan, o al pasar por cada pantalla): cinco meses de uso, con:
- 1.945 pedidos en todos los estados (presupuestos, pendientes, en proceso, pausados, finalizados, entregados, cancelados y devueltos), todos con su línea de tiempo;
- 100 clientes (32 con deuda en cuenta corriente, uno justo en el límite y 5 dados de baja) y 25 proveedores;
- 74 insumos (unos 15 en stock crítico) y 175 productos, 111 de ellos con receta y 2 dados de baja;
- 16 máquinas con 27 incidencias registradas (cada máquina está disponible solo si está operativa);
- 86 documentos en el repositorio (46 apuntes y 40 libros), todos con receta: cada página impresa descuenta una hoja A4;
- 150 turnos de caja con arqueo, 2.564 movimientos de caja, 73 compras a proveedores, 111 mermas y 14 usuarios, más un perfil de permisos que quedó sin usuario (perfil huérfano).

---

## Antes de presentar

**El día anterior**
- Abrir https://gestapro-demo.vercel.app y hacer el recorrido una vez entero, mirando este guion.

**Una hora antes**
- Los datos se reinician solos todos los días a las 5:00 y cada vez que el backend arranca. Si alguien usó la demo ese día (por ejemplo, ustedes ensayando), reinicien el servicio en Render (*Manual Deploy → Restart service*) y esperen a que diga *Live*. Si no, los pedidos del guion van a figurar como ya entregados.
- Nadie más tiene que usar la demo hasta que termine la presentación: todos comparten la misma base de datos.

**10 minutos antes**
- Despertar el backend. En el plan gratis, Render se duerme y tarda cerca de dos minutos en arrancar: abran la demo, entren como Dueño y esperen a que cargue el panel.
- En esa misma pestaña, abran **Informes** una vez y esperen a que se vaya "Consolidando métricas" (3 a 4 segundos), y vuelvan al Panel principal. Así, en el bloque 8 Informes aparece al instante. No recarguen la página (F5) después, porque eso lo borra.
- Dejen abiertas estas pestañas:
  1. El PowerPoint en modo presentación.
  2. Chrome normal con la demo, después de tocar "Entrar como Dueño", parado en el Panel principal.
  3. Una ventana de incógnito (Ctrl+Shift+N) con la demo, sin entrar todavía (es para el Empleado, en el bloque 7).
- Si el proyector es de baja resolución, bajen el zoom de Chrome a 90% (Ctrl y -) para que los gráficos de Informes no se corten.
- Tengan a mano en la compu que presenta el remito de prueba **`docs/presentacion/remito_demo.jpg`** (es para el escáner con IA del bloque 6; está en el repositorio, rama `demo`).
- Pedidos del guion: **#1894** (Escuela Los Ceibos, en proceso), **#1914** (Consumidor Final que debe), **#1849** (Librería Punto y Aparte, al límite de crédito) y **#1879** (Oliva Arquitectura, pausado por el plotter).

**Plan B si Render no responde**
1. Levantar la demo local con `uat/INICIAR_MUESTRA.cmd` (usa la misma carga de datos que Render).
2. Si tampoco anda, mostrar el video `docs/ventas/GestaPro_Promo_General.mp4` y contar el recorrido sobre las capturas del PowerPoint.

---

## PowerPoint (6 minutos)

El texto de cada diapositiva está en las notas del orador de `GestaPro_Presentacion_Final.pptx`, con quién habla y cuánto tiempo.

Frase para pasar a la demo: *"Vamos a hacer de cuenta que es un día normal en el local: abrimos, atendemos, producimos, entregamos y cerramos la caja."*

---

## 1. Abrir la caja y venta rápida (Lucas)

**Qué se muestra:** el panel avisa lo importante, y sin caja abierta no se puede cobrar.

1. **Panel principal** (ya entraron como Dueño: Lucía). Señalen:
   - En notificaciones: "Caja Registradora CERRADA".
   - "Falta de Stock", con los insumos bajo el mínimo, y el número naranja de *Insumos* en el menú.
   - En el menú, *Pedidos Pendientes* con el total del taller (violeta) y los atrasados (rojo).
2. Intenten una venta rápida: en *Buscar Producto* escriban `Fotocopia B/N A4 simple faz`, Enter, cantidad `20`, *Agregar* → *Elegir Metodo de Pago* → *Exacto* → *Procesar Cobro*.
   - Aparece **"La Caja No está Abierta. Por favor, inicie turno antes de continuar."**
   - *"El sistema no deja cobrar si nadie abrió la caja: así toda la plata del día queda en un turno."*
3. Menú **Caja** → *Iniciar Caja del Día* → monto `30000` → *Abrir Caja* → *Abrir* → **"Turno abierto con éxito."**
4. Vuelvan al **Panel principal** y repitan la venta (20 fotocopias simple faz) → *Elegir Metodo de Pago* → botón *$5.000,00*.
   - Muestra solo **"Vuelto: $3.400,00"**.
   - *Procesar Cobro* → "¡Éxito! Venta realizada con éxito…" → *Cerrar*.
   - *"Se puede hacer todo con el teclado: Enter agrega, F2 cobra y Esc cancela."*

## 2. Crear un pedido como presupuesto y aprobarlo (Lucas)

**Qué se muestra:** cómo se carga un pedido y cómo un presupuesto no toca ni la caja ni el stock hasta que el cliente lo aprueba. En la presentación anterior nos dijeron que faltaba esto.

1. Menú **Crear Pedido**. Agreguen estos productos (en este formulario se hace clic en la sugerencia, no Enter):
   - `Anillado hasta 100 hojas`, cantidad `3`, *Agregar*;
   - `Fotocopia B/N A4 doble faz`, cantidad `120`, *Agregar*.
   - Abajo se ve el "Impacto Estimado en el Stock": cuánto papel, espirales y tapas consume este pedido, y cuánto queda.
2. *Siguiente* → salta **"Stock Restante Crítico"**, con el Espiral 12 mm.
   - *"Antes de comprometer el trabajo, avisa qué insumo va a quedar justo."* → *Continuar*.
3. Pantalla "Configurar Parámetros del Comprobante":
   - Cliente: escriban `Cabrera` y elijan **Sofía Cabrera**.
   - Empleado: **Tomás Aguirre**. Muestra cuántos pendientes tiene cada uno: sirve para repartir el trabajo.
   - Estado / Destino: **PRESUPUESTO (Solo Guardar)**. El botón de abajo cambia solo a *Guardar Presupuesto*.
   - Fecha estimada de entrega: pasado mañana a las 10:00.
   - *Guardar Presupuesto* → "¿Está listo para guardar el Presupuesto?" → *Finalizar* → **"¡Presupuesto Guardado!"** → *Aceptar*.
4. Menú **Pedidos Pendientes** → pestaña **Presupuestos** (hay 19, con el nuevo) → busquen `Cabrera` → *Más*.
5. *Modificar Estado Proceso* → **PENDIENTE (aprobar)** → motivo `La clienta aprobó por WhatsApp` → *Guardar Historial* → "¡Éxito! El estado del pedido cambió a PENDIENTE".
   - *"Ahora sí entra a la cola del taller."* El contador de *Taller* sube uno.

> Si sobra tiempo: en Presupuestos hay otros 18, por ejemplo el del Estudio Jurídico Maciel (#1939).

## 3. El taller (Lisandro)

**Qué se muestra:** cada pedido tiene responsable, estado y su historia completa.

1. Pestaña **Taller** → botón **Tablero**. Muestra las columnas Pendiente, En proceso, Pausado y Finalizado; cada tarjeta tiene el empleado y el tiempo que falta o que se pasó (los atrasados, en rojo).
2. Vuelvan a la vista de lista con el botón **Lista**. La vista queda guardada, y el resto del guion usa la lista.
3. Busquen `Monz` → **#1894, Escuela Secundaria Los Ceibos** → *Más* → **línea de tiempo**: seña, cambio de empleado, ubicación y pausas con su motivo.
   - *"Esto es lo que antes se decía de palabra: quién lo tiene, dónde está y por qué se frenó."*
4. Busquen `Cabrera` (el presupuesto del bloque 2) → *Más*:
   - *Modificar Estado Proceso* → **EN PROCESO** → motivo `En máquina` → *Guardar Historial* → *Cerrar*;
   - de nuevo *Más* → **FINALIZADO** → motivo `Listo para retirar` → *Guardar Historial*.
   - *"Al finalizar, el sistema descuenta solo los insumos de la receta: papel, espirales y tapas."*
   - La línea de tiempo ya muestra: Pedido Creado (PRESUPUESTO) → PENDIENTE → EN PROCESO → FINALIZADO.

## 4. Cobrar y entregar (Lisandro)

**Qué se muestra:** la plata se controla al momento de entregar.

1. **Sofía Cabrera** (sigue abierta): *Cobrar / Pago* → `21000`, EFECTIVO → *Procesar Cobro* → "¿Estás seguro?" → *Sí, ingresar* → comprobante con "PAGADO TOTAL" → *Cerrar*.
   - *Modificar Estado Proceso* → **ENTREGADO** → motivo → *Guardar Historial*. El pedido sale de la cola y pasa al Historial de Pedidos.
2. **Consumidor Final que debe plata:** busquen `Consumidor`, filtro de estado **FINALIZADO** → **#1914** → ENTREGADO → motivo → *Guardar Historial*.
   - Salta **"No se puede entregar. El Consumidor Final tiene un saldo pendiente de $11.800,00…"**
   - *"A alguien que no está registrado no le podemos fiar."* → *Cerrar* → *Cobrar / Pago* `11800` → *Sí, ingresar* → *Cerrar* → ahora sí, ENTREGADO.
3. **Cliente con cuenta corriente al límite:** busquen `Villalba` → **#1849, Librería Punto y Aparte** → ENTREGADO → motivo → *Guardar Historial*.
   - Salta **"Límite de Crédito Superado"**: deuda previa $219.600, saldo de este pedido $64.480, deuda proyectada $284.080 (el límite es $250.000).
   - Expliquen las salidas: actualizar el límite, autorizar solo esta vez, cobrar ahora o cancelar.
   - *Autorizar Solo Esta Vez* → queda entregado y el saldo pasa a su cuenta corriente.

## 5. Se rompe una máquina en pleno día (Lucas)

**Qué se muestra:** cómo se reporta una falla, cómo avisa el sistema cuando entra un trabajo para esa máquina y cómo se registra el arreglo.

**A. Reportar la falla**
1. Menú **Equipos / Máquinas**. Señalen que el **Plotter HP T830** ya está *Fuera de servicio* desde ayer (por eso está pausado el pedido #1879 de Oliva Arquitectura) y que la Laminadora está en *Mantenimiento*.
2. Botón **Reportar Falla** (abajo a la derecha):
   - Seleccionar Equipo: **Anilladora eléctrica (OPERATIVA)**;
   - Nivel de Urgencia: **ALTA**;
   - Descripción: `No perfora: se trabó el peine y hace ruido el motor`.
   - *Registrar e Inhabilitar* → "¿Reportar la falla con prioridad ALTA? El equipo quedará marcado como no operativo." → *Reportar*.
   - La anilladora pasa a **FUERA DE SERVICIO**.
   - *"Se puede reportar desde el celular también: es lo único que se puede cargar desde ahí, porque la falla aparece cuando uno está en la máquina."*

**B. Entra un pedido que usa esa máquina: un pedido común con seña**
3. Menú **Crear Pedido**:
   - `Anillado hasta 100 hojas`, cantidad `2`, *Agregar*;
   - `Fotocopia B/N A4 doble faz`, cantidad `80`, *Agregar*.
4. *Siguiente* → **primer aviso: "Stock Restante Crítico"** (el Espiral 12 mm queda bajo el mínimo) → *Continuar*.
5. **Segundo aviso: "Maquinaria Fuera de Servicio"**: "Anillado hasta 100 hojas · Equipo: Anilladora eléctrica · FUERA DE SERVICIO".
   - *"Avisa pero no bloquea: puede que el trabajo se haga en otra máquina o que se le avise al cliente la demora. La decisión es del que atiende."* → *Continuar de todos modos*.
6. Datos del pedido:
   - Cliente: escriban `Bustos` y elijan **Silvina Bustos** (docente);
   - Empleado: el que tenga menos pendientes;
   - Estado: **PENDIENTE (A Producción)**, tipo de pago **Efectivo**;
   - Fecha de entrega: mañana a las 17:00;
   - **Seña / Adelanto Recibido: `3000`**.
   - *Confirmar Pedido* → *Finalizar* → sale el **comprobante de pago de la seña**. *"La seña entra a la caja del turno y queda en la línea de tiempo del pedido."* → *Cerrar*.

**C. Arreglar la máquina**
7. Menú **Equipos / Máquinas** → en la fila de la *Anilladora eléctrica*, el primer botón (historial de incidencias). Aparece la falla recién reportada y las anteriores, cada una con su arreglo y lo que costó.
   - *Pasar a Mantenimiento* → nota `Se desarmó el peine y se cambió la correa` → *Guardar* → *Confirmar* → queda **EN MANTENIMIENTO**.
   - *Resolver / Operativa* → `Peine alineado y correa nueva, perfora bien` → *Dar Alta* → *Dar alta* → queda **RESUELTO** y la anilladora vuelve a **OPERATIVA**.
   - *"Queda la historia de cada máquina: cuántas veces falló, qué se le hizo y cuánto costó. Eso después aparece en los informes."*

> Opcional: en el Panel, una venta rápida de `Ploteo A1 color` → *Elegir Metodo de Pago* muestra el mismo aviso con el plotter, en la venta de mostrador. Después hay que tocar *Cancelar / Volver* y cancelar la venta.

## 6. Stock: recetas, stock crítico y compras (Lisandro)

**Qué se muestra:** el stock baja solo con cada trabajo, avisa cuando falta y se repone con la compra.

1. Menú **Productos**: hay 175. La columna Stock dice **Auto** en los que se calculan con sus insumos.
   - Busquen `Remera` → en *Remera sublimada*, el tercer botón (*Configurar Receta / Insumos*) → **"Insumos que componen el producto"**: 1 remera blanca y 2 hojas de papel de sublimación.
   - *"Cada producto tiene su receta: cuando se vende o se termina un pedido, el sistema descuenta esos insumos solo."* → *Cancelar*.
2. Menú **Insumos** (74 insumos, comprados por caja, resma, rollo o botella) → botón *Stock Crítico*: la lista de los que están en el mínimo o por debajo. Muestren **Espiral 20 mm: 22 unidades, mínimo 30** → *Cerrar*.
3. Menú **Compra de Insumos**: llegó el remito del proveedor y no hay que tipearlo.
   - Botón **Cargar con IA** → elijan el archivo `remito_demo.jpg` → **Escanear Comprobante** (tarda entre 2 y 10 segundos).
   - Aparecen los 5 renglones del remito, cada uno con **"Existe en BD"**: papel A4, papel A3, espirales de 12 mm, tapas y contratapas, con cantidad y precio. La resma A4 a veces la asocia al insumo *Papel A4 75 g* y a veces al producto *Resma A4 75 g*: las dos existen, cualquiera está bien.
   - *"La IA lee la foto del remito y lo cruza con nuestro catálogo: no inventa productos, solo propone los que ya existen, y uno revisa antes de cargar."*
   - **Cargar ítems a la Compra**. Además, a mano: *Buscar / Seleccionar Insumo Existente* → `Espiral 20` → *Añadir a la Lista*.
   - Proveedor **Papelera Litoral**, Método de Pago **Transferencia** (así no sale del cajón: son $192.600) → *Confirmar compra* → "¿Registrar la compra de 6 ítem(s)…?" → *Registrar* → comprobante de egreso → *Cerrar*.
4. Vuelvan a **Insumos**: el Espiral 20 mm tiene ahora **1 Caja** cerrada. Botón *Abrir / Convertir Bulto* → *Convertir* → *Convertir* → pasa a **72 unidades** sueltas y sale de la lista de críticos.
   - *"Se compra por caja o por resma y se consume por unidad o por hoja: el sistema hace la conversión."*

## 7. Clientes, repositorio, usuarios y permisos (Lisandro)

**Qué se muestra:** la información del local está en un solo lugar, y cada rol ve solo lo suyo.

1. Menú **Clientes**: 100 clientes entre estudiantes, docentes, estudios jurídicos, escuelas y empresas, cada uno con su categoría (descuento) y, si corresponde, su cuenta corriente con límite y deuda.
   - Busquen `Luque` → **Taller Mecánico Luque** debe $30.000 con un límite de $30.000: el saldo aparece **en rojo**. Los que están cerca del límite aparecen en amarillo (por ejemplo, la Librería Punto y Aparte antes del bloque 4).
   - El filtro de estado **Desactivado** muestra los 5 clientes dados de baja: no se borran, se desactivan.
2. Menú **Repositorio Digital**: 86 documentos entre apuntes de cátedra y libros, ordenados por materia e institución.
   - Busquen `Quiroga` → *Cuentos de amor de locura y de muerte* → se ve la vista previa del PDF, la cantidad de páginas y el precio.
   - *Crear Pedido de Impresión* arma el pedido directamente con ese archivo (no hace falta seguir). *"Cada documento tiene su receta: si el apunte tiene 4 páginas, al imprimirlo se descuentan 4 hojas A4 del stock."*
3. Menú **Gestión de Usuarios** → **Ezequiel Toledo** está *Pendiente* (se registró solo y espera autorización) → botón editar → Estado **Activo** → *Guardar Cambios* → *Confirmar* → "Usuario modificado".
   - Opcional: en la fila de Tomás Aguirre, el botón *Ver o restablecer contraseña* pide la contraseña del administrador. En la demo sirve cualquiera (por ejemplo `1234`) y muestra la clave del empleado o deja poner una nueva.
4. Menú **Matriz de Permisos**: qué módulos tiene habilitados cada perfil.
   - Opcional: botón **Perfiles huérfanos** → aparece `PERFIL_CAMILA.DUARTE`, un perfil personalizado que quedó sin usuario. *Ver permisos* muestra qué tenía habilitado, y *Asignar a un usuario…* se lo vuelve a dar a alguien (o se elimina). Ciérrenlo sin cambiar nada.
5. En la **ventana de incógnito**: *Entrar como Empleado* (Tomás). Su menú no tiene Informes, Matriz ni Gestión de Usuarios, y si escribe a mano la dirección de Informes, no lo deja entrar. Cierren la ventana y vuelvan a la del Dueño.

## 8. Informes, celular y cierre de caja (Lucas)

**Qué se muestra:** el dueño ve el negocio sin estar en el local, y la caja cierra con arqueo.

1. Menú **Informes** → botón **Mes** (no *Hoy*, que solo tiene lo de esta demo). Si lo abrieron en la preparación aparece al instante; si no, tarda unos 3 o 4 segundos en "Consolidando métricas" (es la primera vez que arma dos meses de pedidos). Entren a:
   - *Finanzas y Caja*: ingresos y medios de pago;
   - *Rendimiento y Operaciones*: pedidos por empleado;
   - *Auditoría y Control*: arqueos con diferencias, mermas y fallas de máquinas (aparece la de la anilladora de hoy).
   - Cada informe se puede exportar a PDF y comparar entre dos períodos.
2. Vista **celular**: F12 → Ctrl+Shift+M (modo dispositivo) y recarguen. Aparece "Resumen del día": caja, pedidos en taller y atrasados, stock bajo, máquinas con problemas y notificaciones. Vuelvan al modo normal con Ctrl+Shift+M y recarguen.
   - *"En el celular solo se consulta: los pedidos, la caja y las compras se cargan desde la computadora del local. Lo único que se puede cargar desde el celular es una falla de máquina."*
3. Menú **Caja**: están todos los movimientos de la demo (venta, seña, cobros y compra), con el último arriba.
4. *Cerrar Turno y Arqueo* → muestra lo que debería haber en el cajón → escriban **$500 menos** → *Revisar Diferencia* → **"¡Los números no coinciden!… Faltante de $500"** → motivo `Vuelto de más a un cliente` → *Confirmar y Cerrar Turno* → "Turno cerrado con éxito".
5. Menú **Historial de Actividad**: arriba de todo aparecen los cambios delicados de la demo (Ezequiel Toledo de Pendiente a Activo, el Espiral 20 mm de 22 a 72 unidades, la anilladora), cada uno con usuario y hora.
   - *"Lo delicado queda registrado: quién, cuándo, qué había antes y qué quedó."*

Frase final: *"Esto es GestaPro: el local entero en un solo sistema, y el dueño con el negocio en el bolsillo. ¿Preguntas?"*

---

## Preguntas que pueden hacer

- **¿Con qué está hecho?** React en el frontend, Spring Boot (Java) en el backend y PostgreSQL como base de datos. La demo está publicada en Vercel y Render.
- **¿Cómo lo organizaron?** Con Scrum: 142 historias de usuario en 6 épicas y 6 sprints (más el Sprint 0), con el 100% de los puntos comprometidos terminados en cada uno. Está en la carpeta *Seguimiento de Proyecto*.
- **¿Por qué la máquina rota no bloquea la venta?** Lo pidió el negocio: a veces el trabajo se hace en otra máquina o se le avisa al cliente la demora. El sistema avisa y deja registro.
- **¿Las contraseñas se guardan a la vista?** No. Para entrar se usa un hash BCrypt. El dueño puede consultar la clave de un empleado porque el local lo pidió, pero esa copia se guarda cifrada y solo la ve el perfil administrador.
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

