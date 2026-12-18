import { useState, useEffect, useMemo } from 'react';
import type { Producto } from '../../productos/types/Producto';
import type { CartItem, Pedido } from '../../pedidos/general/types/Pedido';
import type { CategoriaCliente } from '../../clientes/types/CategoriaCliente';
import type { Maquina } from '../../maquinas/types/Maquina';
import { API_BASE_URL, apiFetch, extraerMensajeError } from '../../../config/api';
import { showLoading, hideLoading } from '../../../config/loadingStore';
import { pedidoService } from '../../pedidos/general/service/pedidoService';

import { formatearMonto, ahoraLocalISO } from '../../../utils/formato';
// Respaldo por merma: 5 unidades del producto, pasadas a la unidad de cada insumo con su consumo de la receta
// (igual que en Crear Pedido). Antes se restaban 5 en la unidad del insumo: 5 cartuchos de tinta.
const MARGEN_MERMA_RESPALDO = 5;
const TOLERANCIA_PRODUCTO_DIRECTO = 3;

export const useVentaRapida = () => {
  const [productosDisponibles, setProductosDisponibles] = useState<Producto[]>([]);
  const [categorias, setCategorias] = useState<CategoriaCliente[]>([]);
  const [maquinas, setMaquinas] = useState<Maquina[]>([]);
  const [pedidosPendientes, setPedidosPendientes] = useState<Pedido[]>([]);
  const [insumosCatalogo, setInsumosCatalogo] = useState<any[]>([]);

  const [productoSeleccionado, setProductoSeleccionado] = useState<string>('');
  const [cantidad, setCantidad] = useState<string>('1');
  const [categoriaSeleccionadaId, setCategoriaSeleccionadaId] = useState<string>('');
  const [carrito, setCarrito] = useState<CartItem[]>([]);

  const [confirmarCancelacion, setConfirmarCancelacion] = useState(false);
  const [suceso, setSuceso] = useState({ show: false, titulo: '', mensaje: '', tipo: 'exito' });
  const [showModalMaquinas, setShowModalMaquinas] = useState(false);
  const [showModalMetodoPago, setShowModalMetodoPago] = useState(false);
  const [showModalStockCritico, setShowModalStockCritico] = useState(false);

  const [confirmarMaquinaNoDisponible, setConfirmarMaquinaNoDisponible] = useState(false);

  const fetchInsumos = async () => {
    try {
      const response = await apiFetch(`${API_BASE_URL}/insumos`);
      if (response.ok) {
        const data = await response.json();
        setInsumosCatalogo(data);
      }
    } catch (error) {
      console.error('Error al obtener insumos:', error);
    }
  };

  const [conflictosMaquinas, setConflictosMaquinas] = useState<{
    productoNombre: string;
    maquinaNombre: string;
    estado: string;
  }[]>([]);

  const [conflictosStockCritico, setConflictosStockCritico] = useState<{
    nombre: string;
    tipo: string;
    quedaran: number;
    tolerancia: number;
    unidad: string;
  }[]>([]);

  const [ultimoPedidoRealizado, setUltimoPedidoRealizado] = useState<any | null>(() => {
    const guardado = localStorage.getItem('ultimo_pedido_venta_rapida');
    return guardado ? JSON.parse(guardado) : null;
  });
  const [verTicketPedido, setVerTicketPedido] = useState<{ pedido: any; tipo: 'cliente' | 'pago' } | null>(null);

  const fetchProductos = async () => {
    try {
      const [resProductos, resRecetas] = await Promise.all([
        apiFetch(`${API_BASE_URL}/productos`),
        apiFetch(`${API_BASE_URL}/producto-insumo`)
      ]);

      if (resProductos.ok) {
        const rawProductos = await resProductos.json();
        const rawRecetas = resRecetas.ok ? await resRecetas.json() : [];

        const productosConReceta = rawProductos
          .filter((p: Producto) => p.estado === 'Activo')
          .map((p: any) => {
            const receta = rawRecetas.filter((r: any) => 
              (r.idProducto ?? r.producto?.idProducto) === p.idProducto
            );
            return {
              ...p,
              receta: receta.length > 0 ? receta : (p.productoInsumos || [])
            };
          });

        setProductosDisponibles(productosConReceta);
      }
    } catch (error) {
      console.error('Error al obtener productos:', error);
    }
  };

  const fetchCategorias = async () => {
    try {
      const response = await apiFetch(`${API_BASE_URL}/categorias-cliente`);
      if (response.ok) {
        const data = await response.json();
        const categoriasNormalizadas = data.map((cat: any) => ({
          idCategoriaCliente: cat.idCategoria ?? cat.id_categoria ?? cat.idCategoriaCliente ?? cat.id,
          nombreCategoria: cat.nombre ?? cat.nombreCategoria ?? cat.nombre_categoria ?? 'Sin nombre',
          porcentajeDescuento: Number(cat.descuentoAutomatico ?? cat.descuento_automatico ?? cat.porcentajeDescuento ?? cat.descuento ?? 0)
        }));
        setCategorias(categoriasNormalizadas);
      }
    } catch (error) {
      console.error('Error al obtener categorías:', error);
    }
  };

  const fetchMaquinas = async () => {
    try {
      const response = await apiFetch(`${API_BASE_URL}/maquinas`);
      if (response.ok) {
        const data = await response.json();
        setMaquinas(data);
      }
    } catch (error) {
      console.error('Error al obtener máquinas:', error);
    }
  };

  const fetchPedidosPendientes = async () => {
    try {
      // Mismo pedido que la tarjeta de pedidos y las notificaciones: si ya está en curso se reusa.
      const data: any[] = await pedidoService.obtenerActivos();
      const ESTADOS_INACTIVOS = ['FINALIZADO', 'ENTREGADO', 'CANCELADO', 'COMPLETADO', 'RECHAZADO'];

      const activos = data.filter((p: any) => {
        const estadoUpper = (p.estado || '').toString().trim().toUpperCase();
        const esPresupuesto = Boolean(p.es_presupuesto || p.esPresupuesto);
        return !esPresupuesto && !ESTADOS_INACTIVOS.includes(estadoUpper);
      });

      setPedidosPendientes(activos);
    } catch (error) {
      console.error('Error al obtener pedidos pendientes:', error);
    }
  };

  useEffect(() => {
    fetchProductos();
    fetchCategorias();
    fetchMaquinas();
    fetchPedidosPendientes();
    fetchInsumos();
  }, []);

  const elementosAfectados = useMemo(() => {
    const mapaElementos = new Map<string, {
      key: string;
      id: string | number;
      nombre: string;
      unidad: string;
      cantPedidoActual: number;
      cantReservadaPendientes: number;
      cantTotalRequerida: number;
      stockActual: number;
      stockMinimo: number;
      respaldoMerma: number;
      tipo: 'Insumo' | 'Producto Directo';
    }>();

    const procesarItem = (prod: any, cantidadReq: number, esPedidoActual: boolean) => {
      if (!prod) return;

      const listaInsumos = Array.isArray(prod.receta) && prod.receta.length > 0 
        ? prod.receta 
        : (Array.isArray(prod.productoInsumos) ? prod.productoInsumos : (prod.insumos || []));

      if (listaInsumos.length > 0) {
        listaInsumos.forEach((pi: any) => {
          if (!pi) return;
          const insumoRaw = pi.insumo || pi;
          const id = insumoRaw?.idInsumo ?? pi?.idInsumo ?? insumoRaw?.id;
          if (id === undefined || id === null) return;

          const key = `INSUMO_${id}`;
          const insumoActualizado = insumosCatalogo.find((i: any) => 
            String(i.idInsumo ?? i.id_insumo ?? i.id) === String(id)
          ) || insumoRaw;

          const nombre = insumoActualizado?.nombreInsumo || insumoActualizado?.nombre_insumo || insumoRaw?.nombreInsumo || 'Insumo';
          const uMedida = insumoActualizado?.unidadMedida || insumoRaw?.unidadMedida;
          const unidad = typeof uMedida === 'object' && uMedida !== null 
            ? (uMedida.nombre || uMedida.simbolo || 'uds') 
            : String(uMedida || 'uds');

          const stockActual = Number(insumoActualizado?.stockActual ?? insumoActualizado?.stock_actual ?? insumoActualizado?.stockSuelto ?? 0);
          const stockMinimo = Number(insumoActualizado?.stockMinimo ?? insumoActualizado?.stock_minimo ?? 0);
          
          const cantUnitaria = Number(pi.cantidadConsumo ?? pi.cantidadProporcion ?? pi.cantidad_proporcion ?? pi.cantidad ?? 1);
          const totalRequerido = cantUnitaria * cantidadReq;

          if (mapaElementos.has(key)) {
            const item = mapaElementos.get(key)!;
            if (esPedidoActual) item.cantPedidoActual += totalRequerido;
            else item.cantReservadaPendientes += totalRequerido;
            item.cantTotalRequerida += totalRequerido;
            item.respaldoMerma = Math.max(item.respaldoMerma, MARGEN_MERMA_RESPALDO * cantUnitaria);
          } else {
            mapaElementos.set(key, {
              key,
              id,
              nombre,
              unidad,
              cantPedidoActual: esPedidoActual ? totalRequerido : 0,
              cantReservadaPendientes: esPedidoActual ? 0 : totalRequerido,
              cantTotalRequerida: totalRequerido,
              stockActual,
              stockMinimo,
              respaldoMerma: MARGEN_MERMA_RESPALDO * cantUnitaria,
              tipo: 'Insumo'
            });
          }
        });
      } else {
        const idProd = prod.idProducto ?? prod.id_producto ?? prod.id;
        if (idProd === undefined || idProd === null) return;

        const insumoCoincidente = insumosCatalogo.find((i: any) => 
          String(i.idInsumo ?? i.id) === String(idProd) ||
          (i.nombreInsumo && prod.nombreProducto && i.nombreInsumo.toLowerCase() === prod.nombreProducto.toLowerCase())
        );

        const key = insumoCoincidente ? `INSUMO_${insumoCoincidente.idInsumo}` : `PROD_${idProd}`;
        const nombre = prod.nombreProducto || prod.nombre || 'Producto Directo';

        const stockActual = insumoCoincidente 
          ? Number(insumoCoincidente.stockActual ?? insumoCoincidente.stockSuelto ?? 0)
          : Number(prod.stockActual ?? prod.stock_actual ?? prod.stock ?? 0);

        const stockMinimoBase = insumoCoincidente
          ? Number(insumoCoincidente.stockMinimo ?? 0)
          : Number(prod.stockMinimo ?? prod.stock_minimo ?? 0);

        const stockMinimo = insumoCoincidente ? stockMinimoBase : Math.max(stockMinimoBase, TOLERANCIA_PRODUCTO_DIRECTO);

        const uMedida = insumoCoincidente ? insumoCoincidente.unidadMedida : 'uds';
        const unidad = typeof uMedida === 'object' && uMedida !== null 
          ? (uMedida.nombre || uMedida.simbolo || 'uds') 
          : String(uMedida || 'uds');

        if (mapaElementos.has(key)) {
          const item = mapaElementos.get(key)!;
          if (esPedidoActual) item.cantPedidoActual += cantidadReq;
          else item.cantReservadaPendientes += cantidadReq;
          item.cantTotalRequerida += cantidadReq;
          item.respaldoMerma = Math.max(item.respaldoMerma, MARGEN_MERMA_RESPALDO);
        } else {
          mapaElementos.set(key, {
            key,
            id: idProd,
            nombre,
            unidad,
            cantPedidoActual: esPedidoActual ? cantidadReq : 0,
            cantReservadaPendientes: esPedidoActual ? 0 : cantidadReq,
            cantTotalRequerida: cantidadReq,
            stockActual,
            stockMinimo,
            respaldoMerma: MARGEN_MERMA_RESPALDO,
            tipo: insumoCoincidente ? 'Insumo' : 'Producto Directo'
          });
        }
      }
    };

    carrito.forEach((item) => {
      procesarItem(item.producto, Number(item.cantidad) || 1, true);
    });

    if (Array.isArray(pedidosPendientes)) {
      pedidosPendientes.forEach((ped) => {
        const detalles = ped.detalles || (ped as any).pedidoDetalles || [];
        detalles.forEach((det: any) => {
          const idProd = det.producto?.idProducto ?? det.idProducto;
          const prodCompleto = productosDisponibles.find((p: any) => p.idProducto === idProd) || det.producto;
          if (prodCompleto) {
            procesarItem(prodCompleto, Number(det.cantidad || 1), false);
          }
        });
      });
    }

    return Array.from(mapaElementos.values()).filter(item => item.cantPedidoActual > 0);
  }, [carrito, pedidosPendientes, productosDisponibles, insumosCatalogo]);

  const handleAgregar = () => {
    if (!productoSeleccionado || !cantidad || parseInt(cantidad) <= 0) return;
    const producto = productosDisponibles.find((p) => p.idProducto?.toString() === productoSeleccionado);
    if (!producto) return;

    const qty = parseInt(cantidad);
    // Si el producto ya está en el carrito se suma a ese renglón en vez de duplicarlo.
    setCarrito((prev) => {
      const existente = prev.findIndex((item) => item.producto.idProducto === producto.idProducto);
      if (existente === -1) {
        return [...prev, { producto, cantidad: qty, subtotal: producto.precioBase * qty }];
      }
      return prev.map((item, i) => {
        if (i !== existente) return item;
        const nuevaCantidad = item.cantidad + qty;
        return { ...item, cantidad: nuevaCantidad, subtotal: item.producto.precioBase * nuevaCantidad };
      });
    });
    setProductoSeleccionado('');
    setCantidad('1');
  };

  const handleEliminarItem = (index: number) => {
    setCarrito((prev) => prev.filter((_, i) => i !== index));
  };

  // Botones − / + del carrito (sin bajar de 1: para sacarlo está la X).
  const handleCambiarCantidad = (index: number, delta: number) => {
    setCarrito((prev) => prev.map((item, i) => {
      if (i !== index) return item;
      const nuevaCantidad = Math.max(1, item.cantidad + delta);
      return { ...item, cantidad: nuevaCantidad, subtotal: item.producto.precioBase * nuevaCantidad };
    }));
  };

  // Stock disponible para mostrar en el buscador. Un producto con receta rinde lo que permita
  // el insumo más escaso; uno sin receta usa su propio stock.
  const stockPorProducto = useMemo(() => {
    const mapa: Record<string, number> = {};
    productosDisponibles.forEach((prod: any) => {
      const id = String(prod.idProducto ?? '');
      const receta = Array.isArray(prod.receta) && prod.receta.length > 0 ? prod.receta : (prod.productoInsumos || []);
      if (receta.length === 0) {
        mapa[id] = Number(prod.stock ?? prod.stockActual ?? 0);
        return;
      }
      let rinde = Infinity;
      receta.forEach((pi: any) => {
        const idInsumo = pi?.insumo?.idInsumo ?? pi?.idInsumo;
        const insumo = insumosCatalogo.find((i: any) => String(i.idInsumo ?? i.id) === String(idInsumo)) || pi?.insumo;
        const consumo = Number(pi.cantidadConsumo ?? pi.cantidad ?? 1) || 1;
        const stockInsumo = Number(insumo?.stockActual ?? insumo?.stockSuelto ?? 0);
        rinde = Math.min(rinde, Math.floor(stockInsumo / consumo));
      });
      mapa[id] = Number.isFinite(rinde) ? Math.max(0, rinde) : 0;
    });
    return mapa;
  }, [productosDisponibles, insumosCatalogo]);

  const vaciarCarrito = () => {
    setCarrito([]);
    setProductoSeleccionado('');
    setCategoriaSeleccionadaId('');
    setCantidad('1');
    setConfirmarMaquinaNoDisponible(false);
  };

  const subtotalVenta = carrito.reduce((acc, item) => acc + item.subtotal, 0);
  const categoriaActual = categorias.find((c) => {
    const id = c.idCategoriaCliente ?? (c as any).idCategoria ?? (c as any).id_categoria ?? (c as any).id;
    return id?.toString() === categoriaSeleccionadaId;
  });
  const porcentajeDescuento = categoriaActual
    ? Number(categoriaActual.porcentajeDescuento ?? (categoriaActual as any).descuentoAutomatico ?? (categoriaActual as any).descuento_automatico ?? 0)
    : 0;
  const montoDescuento = (subtotalVenta * porcentajeDescuento) / 100;
  const totalFinal = subtotalVenta - montoDescuento;

  const handleValidarYCompletarVenta = () => {
    if (carrito.length === 0) {
      setSuceso({
        show: true,
        titulo: 'Carrito vacío',
        mensaje: 'Debes agregar al menos un producto antes de completar la venta.',
        tipo: 'error'
      });
      return;
    }

    for (const item of elementosAfectados) {
      const saldoFisico = item.stockActual - item.cantTotalRequerida;
      if (saldoFisico < 0) {
        const faltante = Math.round(Math.abs(saldoFisico) * 1000) / 1000;
        setSuceso({
          show: true,
          titulo: 'Stock Insuficiente',
          mensaje: `No hay stock suficiente para "${item.nombre}". Faltan ${faltante} ${item.unidad}(s) para completar este pedido.`,
          tipo: 'error',
        });
        return;
      }
    }

    const criticos: { nombre: string; tipo: string; quedaran: number; tolerancia: number; unidad: string }[] = [];

    for (const item of elementosAfectados) {
      const saldoFisico = item.stockActual - item.cantTotalRequerida;
      const stockResultante = Math.round((saldoFisico - item.respaldoMerma) * 1000) / 1000;

      if (saldoFisico >= 0 && stockResultante <= item.stockMinimo) {
        criticos.push({
          nombre: item.nombre,
          tipo: item.tipo,
          quedaran: stockResultante,       
          tolerancia: item.stockMinimo,    
          unidad: item.unidad            
        });
      }
    }

    if (criticos.length > 0) {
      setConflictosStockCritico(criticos);
      setShowModalStockCritico(true);
      return;
    }

    continuarFlujoPostStock();
  };

  const continuarFlujoPostStock = () => {
    setShowModalStockCritico(false);

    const conflictos: { productoNombre: string; maquinaNombre: string; estado: string }[] = [];
    carrito.forEach((item) => {
      const prod = item.producto as any;
      if (!prod) return;

      const maquinaAsociada = prod.maquinaNecesaria || prod.maquina || prod.maquinaAsociada;
      const maquinaId = maquinaAsociada?.idMaquina ?? maquinaAsociada?.id ?? prod.idMaquina;

      let maquinaObj: any = undefined;
      if (maquinaId !== undefined && maquinaId !== null && maquinas.length > 0) {
        maquinaObj = maquinas.find((m) => String(m.idMaquina) === String(maquinaId));
      }

      if (!maquinaObj) maquinaObj = maquinaAsociada;
      if (!maquinaObj) return;

      const nombreMaquina = (maquinaObj.nombre || maquinaObj.nombreMaquina || '').trim();
      const estadoRaw = (maquinaObj.estado || '').trim().toUpperCase();
      const estadoNormalizado = estadoRaw.replace(/_/g, ' ');

      if (!nombreMaquina || nombreMaquina.toLowerCase().includes('no aplica')) return;

      if (
        estadoNormalizado.includes('FUERA DE SERVICIO') ||
        estadoNormalizado.includes('FALLA') ||
        estadoNormalizado.includes('MANTENIMIENTO')
      ) {
        conflictos.push({
          productoNombre: prod.nombreProducto || prod.nombre || 'Producto sin nombre',
          maquinaNombre: nombreMaquina,
          estado: estadoRaw
        });
      }
    });

    if (conflictos.length > 0) {
      setConflictosMaquinas(conflictos);
      setShowModalMaquinas(true);
    } else {
      setShowModalMetodoPago(true);
    }
  };

  const ejecutarCompletarVenta = async (datosPago?: {
    tipoPago: 'EFECTIVO' | 'TRANSFERENCIA' | 'DEBITO' | 'CUENTA_CORRIENTE';
    idCliente?: number;
    comprobanteFile?: File | null;
    montoRecibido?: number;
  }) => {
    const tipoPagoElegido = datosPago?.tipoPago || 'EFECTIVO';

    // Segunda barrera (el modal ya no deja avanzar): en efectivo, lo recibido tiene que cubrir el total.
    const montoRecibido = datosPago?.montoRecibido;
    if (tipoPagoElegido === 'EFECTIVO') {
      if (montoRecibido == null || !Number.isFinite(montoRecibido) || Math.round(montoRecibido * 100) < Math.round(totalFinal * 100)) {
        setSuceso({
          show: true,
          titulo: 'Monto insuficiente',
          mensaje: `El monto recibido no cubre el total de la venta ($${formatearMonto(totalFinal)}). No se registró el cobro.`,
          tipo: 'error'
        });
        return;
      }
    }
    const vueltoEntregado = tipoPagoElegido === 'EFECTIVO' && montoRecibido != null ? montoRecibido - totalFinal : 0;
    const detalleEfectivo = tipoPagoElegido === 'EFECTIVO' && montoRecibido != null
      ? ` | Pagó con $${formatearMonto(montoRecibido)} - Vuelto $${formatearMonto(vueltoEntregado)}`
      : '';
    const esCuentaCorriente = tipoPagoElegido === 'CUENTA_CORRIENTE';
    const idClienteAsignado = esCuentaCorriente && datosPago?.idCliente ? datosPago.idCliente : 1;
    const idUsuarioLogueado = (() => {
      const usuarioJson = localStorage.getItem('usuario_logueado');
      if (usuarioJson) {
        try {
          const usuarioObj = JSON.parse(usuarioJson);
          return usuarioObj.idUsuario ? parseInt(usuarioObj.idUsuario) : null;
        } catch (e) {
          console.error('Error al parsear el usuario_logueado desde localStorage:', e);
        }
      }
      return null;
    })();

    const idUsuario = idUsuarioLogueado || 1;
    const fechaActualIso = ahoraLocalISO();

    const payloadParaBackend = {
      pedido: {
        cliente: { id_cliente: idClienteAsignado },
        fecha_entrega_estimada: fechaActualIso,
        monto_total: totalFinal,
        monto_pago_adelantado: esCuentaCorriente ? 0 : totalFinal,
        es_cuenta_corriente: esCuentaCorriente,
        es_presupuesto: false,
        observaciones: `Venta Rápida ${porcentajeDescuento > 0 ? `(Categoría: ${categoriaActual?.nombreCategoria} - ${porcentajeDescuento}% Desc.)` : ''}`.trim() + detalleEfectivo,
        detalles: carrito.map((item) => ({
          producto: { idProducto: item.producto.idProducto },
          cantidad: item.cantidad,
          precioUnitario: item.producto.precioBase,
          subtotal: item.subtotal
        }))
      },
      idEmpleado: idUsuario,
      idUsuario: idUsuario,
      tipoPago: tipoPagoElegido,
      confirmarMaquinaNoDisponible,
      idCategoriaCliente: categoriaSeleccionadaId ? Number(categoriaSeleccionadaId) : null
    };

    showLoading('Procesando venta...');
    try {
      let resCrear: Response;
      if (datosPago?.comprobanteFile) {
        const formData = new FormData();
        const jsonBlob = new Blob([JSON.stringify(payloadParaBackend)], { type: 'application/json' });
        formData.append('payload', jsonBlob);
        formData.append('comprobante', datosPago.comprobanteFile);

        resCrear = await apiFetch(`${API_BASE_URL}/pedidos`, {
          method: 'POST',
          body: formData,
          skipLoading: true
        });
      } else {
        resCrear = await apiFetch(`${API_BASE_URL}/pedidos`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payloadParaBackend),
          skipLoading: true
        });
      }

      if (!resCrear.ok) throw new Error(await extraerMensajeError(resCrear, 'Error al crear el pedido.'));

      const pedidoGuardado = await resCrear.json();
      const idPedido = pedidoGuardado.id_pedido || pedidoGuardado.idPedido;

      await new Promise((resolve) => setTimeout(resolve, 300));

      const resEstado = await apiFetch(`${API_BASE_URL}/pedidos/${idPedido}/cambiar-estado`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          nuevoEstado: 'FINALIZADO',
          observaciones: `Venta Rápida ${porcentajeDescuento > 0 ? `(Categoría: ${categoriaActual?.nombreCategoria} - ${porcentajeDescuento}% Desc.)` : ''}`,
          idUsuario: idUsuario,
          confirmarMaquinaNoDisponible
        }),
        skipLoading: true
      });

      if (!resEstado.ok) {
        throw new Error(await extraerMensajeError(resEstado, 'Error al actualizar estado del pedido.'));
      }

      await Promise.all([fetchProductos(), fetchPedidosPendientes()]);

      const pedidoParaTicket = {
        ...pedidoGuardado,
        monto_pago_adelantado: esCuentaCorriente ? 0 : totalFinal,
        monto_total: totalFinal,
        estado: 'FINALIZADO'
      };
      setUltimoPedidoRealizado(pedidoParaTicket);
      localStorage.setItem('ultimo_pedido_venta_rapida', JSON.stringify(pedidoParaTicket));

      vaciarCarrito();
      setShowModalMetodoPago(false);

      setSuceso({
        show: true,
        titulo: '¡Éxito!',
        mensaje: `Venta realizada con éxito ($${formatearMonto(totalFinal)}), registrada con método ${tipoPagoElegido} y stock descontado.`
          + (vueltoEntregado > 0 ? ` Vuelto a entregar: $${formatearMonto(vueltoEntregado)}.` : ''),
        tipo: 'exito'
      });
    } catch (error: any) {
      console.error('Error en la venta:', error.message);
      setSuceso({
        show: true,
        titulo: 'Algo ha ido mal',
        mensaje: error.message || 'No se pudo completar la venta.',
        tipo: 'error'
      });
    } finally {
      hideLoading();
    }
  };

  const ejecutarCancelacion = () => {
    vaciarCarrito();
    setConfirmarCancelacion(false);
    setSuceso({
      show: true,
      titulo: '¡Cancelado!',
      mensaje: 'El carrito ha sido borrado con éxito.',
      tipo: 'exito'
    });
  };

  return {
    productosDisponibles,
    categorias,
    productoSeleccionado,
    setProductoSeleccionado,
    cantidad,
    setCantidad,
    categoriaSeleccionadaId,
    setCategoriaSeleccionadaId,
    carrito,
    elementosAfectados,
    
    subtotalVenta,
    montoDescuento,
    totalFinal,

    confirmarCancelacion,
    setConfirmarCancelacion,
    suceso,
    setSuceso,
    showModalMaquinas,
    setShowModalMaquinas,
    showModalMetodoPago,
    setShowModalMetodoPago,
    showModalStockCritico,
    setShowModalStockCritico,
    conflictosStockCritico,
    continuarFlujoPostStock,
    conflictosMaquinas,
    confirmarMaquinaNoDisponible,
    setConfirmarMaquinaNoDisponible,
    ultimoPedidoRealizado,
    verTicketPedido,
    setVerTicketPedido,

    handleAgregar,
    handleEliminarItem,
    handleCambiarCantidad,
    stockPorProducto,
    handleValidarYCompletarVenta,
    ejecutarCompletarVenta,
    ejecutarCancelacion
  };
};