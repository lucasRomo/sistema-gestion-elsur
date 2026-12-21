# Guion corto de la demo (lista de acciones)

Entrada: **gestapro-demo.vercel.app → "Entrar como Dueño"**. Los datos vuelven a cero cada vez que arranca el servidor, así que se puede ensayar todas las veces que haga falta.
Imagen para la carga con IA: `docs/presentacion/remito_carga_ia.jpg`. Tenela abierta o en el escritorio.

PPT: 0:00 a 6:30. Demo: 6:30 a 29:00.

---

## 1. Caja y pedido (6:30 a 10:00)
1. **Crear Pedido**: agregar 1 "Anillado hasta 100 hojas", Siguiente, cliente **Sofía Cabrera**, empleado cualquiera, **Confirmar Pedido**, Finalizar.
2. Sale el aviso **"La Caja No está Abierta"**: sin turno no se puede vender.
3. Ir a **Caja** (avisa que el carrito se pierde: **Salir igual**), **Iniciar Caja del Día**, monto $30.000, **Abrir**.
4. Volver a **Crear Pedido**, cargar el mismo anillado y confirmar: ahora sí se crea.

## 2. Presupuesto, taller y cobros (10:00 a 14:30)
5. **Pedidos Pendientes**, pestaña **Presupuestos**: **#1939 Rocío Maciel** ($35.720), cambiar estado a **Pendiente** (el cliente aprobó).
6. Pestaña Taller: el mismo pedido, cambiar a **En proceso**.
7. **Más → Cobrar / Pago**: seña de **$15.000** (si es transferencia, se puede adjuntar la foto del comprobante).
8. **Cobrar / Pago** otra vez: el sistema muestra el saldo, **$20.720**. Se cobra y queda **PAGADO**.
9. Ahora el botón dice **"Pagado"** y está deshabilitado: no deja cobrar de más.
10. **Más → Comprobantes**: se ven los dos cobros (seña y saldo).
11. Mostrar uno con foto: buscar **Esteban** (#1852), Comprobantes, **Ver comprobante**: dos transferencias con su imagen.

## 3. Retiro y crédito (14:30 a 16:30)
12. **#1914 Consumidor Final**, pasar a Entregado: lo **bloquea** porque debe $11.800.
13. **#1849 Andrés Villalba**, pasar a Entregado: **"Límite de Crédito Superado"**, con la opción de **Autorizar solo esta vez**.

## 4. Stock e insumos (16:30 a 21:30)
14. **Insumos → botón Stock Crítico** (abajo, con el número 15): se abre la lista con filtros **Todos (25) · Sin stock (3) · Crítico (12) · Próximo (10)**.
15. Tocar **Crítico** (por ejemplo **Espiral 20 mm**, 22 de 30) y después **PDF**: baja el informe de los críticos.
16. Tocar **Sin stock** y después **Excel**: baja la planilla de lo que falta.
17. **Productos → Stock Crítico**: el mismo modal, con los artículos de librería que se están por terminar.
18. **Compra de Insumos → Cargar con IA**: subir `remito_carga_ia.jpg`, **Escanear Comprobante**.
19. La IA detecta los **4 ítems** (Espiral 20 mm, Espiral 33 mm, Film A4 y Tapa térmica), todos **"Existe en BD"**. **Cargar ítems a la Compra**.
20. Proveedor **Encuadernación Total**, método **Transferencia**, total **$124.700**, **Confirmar compra**.
21. Volver a **Insumos**: Espiral 20 mm tiene las cajas nuevas. **Abrir / Convertir Bulto** las pasa a unidades sueltas y sale del rojo.

## 5. Máquinas y asistente (21:30 a 24:30)
22. **Asistente** (botón violeta "?"): preguntar *"¿Cómo reporto una máquina rota?"*. La respuesta sale del manual de usuario.
23. **Equipos / Máquinas**: reportar una falla en la anilladora, después **Pasar a Mantenimiento** y **Resolver / Operativa**. Se ve el historial de la incidencia.
24. Intentar vender **Ploteo A1 color** con el plotter fuera de servicio: avisa **"Maquinaria Fuera de Servicio"**.

## 6. Administración y cierre (24:30 a 29:00)
25. **Clientes**: **Germán Luque** aparece en rojo (está en su límite). El filtro **Desactivado** muestra los clientes dados de baja.
26. **Informes → Mes**: gráficos de ventas y pedidos, y **Exportar PDF**.
27. **Caja → Cerrar Turno y Arqueo**: poner **$500 menos** de lo esperado, y queda registrado el **faltante de $500**.
28. **Historial de Actividad**: aparece todo lo que hicimos, con usuario y hora.

---

### Si algo falla
- Si la IA tarda, volver a tocar Escanear; si no responde, cargar la Espiral 20 mm a mano.
- Si Render estaba dormido, la primera carga tarda unos 30 segundos (el cron lo mantiene despierto).
- El guion largo, con más detalle y respuestas para las preguntas, está en `Guion_Demo.md`.
