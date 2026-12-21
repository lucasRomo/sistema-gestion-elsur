import React, { useEffect } from 'react';
import { FaltaStockCard } from '../components/FaltaStockCard';
import { SelectorProducto } from '../components/SelectorProducto';
import { CarritoLista } from '../components/CarritoLista';
import { ResumenVenta } from '../components/ResumenVenta';
import { PedidosPendientesCard } from '../components/PedidosPendientesCard';
import { VistaTicketModal } from '../../pedidos/general/modals/VistaTicketModal';
import { VistaTicketPagoModal } from '../../../components/modals/VistaTicketPagoModal';
import { NotificacionesCard } from '../components/NotificacionesCard';
import { useTheme } from '../../../Context/ThemeContext';
import { useVentaRapida } from '../hooks/useVentaRapida';
import { ModalElegirMetodoPago } from '../components/ModalElegirMetodoPago';

import { useAvisoCambiosSinGuardar } from '../../../hook/useAvisoCambiosSinGuardar';
export const DashboardPrincipal: React.FC = () => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';

  const {
    productosDisponibles,
    categorias,
    productoSeleccionado,
    setProductoSeleccionado,
    cantidad,
    setCantidad,
    categoriaSeleccionadaId,
    setCategoriaSeleccionadaId,
    carrito,
    subtotalVenta,
    montoDescuento,
    totalFinal,
    confirmarCancelacion,
    setConfirmarCancelacion,
    suceso,
    setSuceso,
    showModalMaquinas,
    showModalMetodoPago,
    setShowModalMetodoPago,
    setShowModalMaquinas,
    showModalStockCritico,
    setShowModalStockCritico,
    conflictosStockCritico,
    continuarFlujoPostStock,
    conflictosMaquinas,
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
  } = useVentaRapida();

  useAvisoCambiosSinGuardar(
    carrito.length > 0,
    'Hay productos en la venta rápida sin cobrar. Si salís ahora se pierde el carrito.'
  );

  // Atajos globales de Venta Rápida (solo si no hay un modal abierto, para no interferir).
  useEffect(() => {
    const manejarTecla = (e: KeyboardEvent) => {
      if (e.defaultPrevented || document.querySelector('.modal.d-block')) return;
      if (e.key === 'F2' && carrito.length > 0) {
        e.preventDefault();
        handleValidarYCompletarVenta();
      } else if (e.key === 'Escape' && carrito.length > 0) {
        e.preventDefault();
        setConfirmarCancelacion(true);
      }
    };
    window.addEventListener('keydown', manejarTecla);
    return () => window.removeEventListener('keydown', manejarTecla);
  }, [carrito.length, handleValidarYCompletarVenta, setConfirmarCancelacion]);

  return (
    <div
      className={`container-fluid font-monospace d-flex flex-column justify-content-between ${isDark ? 'text-white' : 'text-dark'}`}
      style={{ minHeight: 'calc(100vh - 40px)', paddingBottom: '10px' }}
    >
      {!isDark && (
        <style>{`
          select.form-select,
          input.form-control {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border-color: #cbd5e1 !important;
          }

          select.form-select:focus,
          select.form-select:focus-visible,
          select.form-select:active,
          input.form-control:focus,
          input.form-control:focus-visible,
          input.form-control:active {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border-color: #8e45e0 !important;
            box-shadow: 0 0 0 0.25rem rgba(142, 69, 224, 0.2) !important;
            outline: none !important;
          }

          select.form-select option {
            background-color: #ffffff !important;
            color: #0f172a !important;
          }
        `}</style>
      )}

      <div className="d-flex justify-content-between align-items-center mb-3">
        <div className="w-100 text-center position-relative">
          <h1 className="fw-bold tracking-wider font-monospace m-0" style={{ fontSize: '2.3rem', color: isDark ? '#ffffff' : '#ac76d8' }}>
            Panel principal
          </h1>
        </div>
      </div>

      {/* Cada tarjeta mantiene el ancho que tiene en una pantalla común (mínimo 320 px). En pantallas
          angostas, como una tablet o la ventana achicada, la fila se desplaza de costado en vez de apretar
          las tarjetas y cortar los textos. */}
      <div className="d-flex gap-3 mb-3 pb-1 flex-grow-0" style={{ minHeight: '220px', overflowX: 'auto' }}>
        <div style={{ flex: '1 0 320px', minWidth: 0 }}><PedidosPendientesCard /></div>
        <div style={{ flex: '1 0 320px', minWidth: 0 }}><NotificacionesCard /></div>
        <div style={{ flex: '1 0 320px', minWidth: 0 }}><FaltaStockCard /></div>
      </div>

      <div
        className="card p-4 flex-grow-1 d-flex flex-column justify-content-between"
        style={{
          backgroundColor: isDark ? '#1E1E1F' : '#ffffff',
          border: isDark ? '1px solid #3f3f46' : '1px solid #cbd5e1',
          borderRadius: '14px',
          boxShadow: isDark ? '0 4px 12px rgba(0,0,0,0.3)' : '0 10px 25px -5px rgba(0,0,0,0.1), 0 8px 10px -6px rgba(0,0,0,0.05)'
        }}
      >
        <div>
          <SelectorProducto
            productos={productosDisponibles}
            productoId={productoSeleccionado}
            setProductoId={setProductoSeleccionado}
            cantidad={cantidad}
            setCantidad={setCantidad}
            onAgregar={handleAgregar}
            stockPorProducto={stockPorProducto}
          />
          <CarritoLista carrito={carrito} onEliminar={handleEliminarItem} onCambiarCantidad={handleCambiarCantidad} />
        </div>

        {showModalMetodoPago && (
          <ModalElegirMetodoPago
            show={showModalMetodoPago}
            onClose={() => setShowModalMetodoPago(false)}
            total={totalFinal}
            onConfirmarPago={(datosPago) => ejecutarCompletarVenta(datosPago)}
          />
        )}

        <ResumenVenta
          subtotal={subtotalVenta}
          montoDescuento={montoDescuento}
          total={totalFinal}
          categorias={categorias}
          categoriaSeleccionadaId={categoriaSeleccionadaId}
          onSeleccionarCategoria={setCategoriaSeleccionadaId}
          onCancelar={() => setConfirmarCancelacion(true)}
          onCompletar={handleValidarYCompletarVenta}
          ultimoPedido={ultimoPedidoRealizado}
          onImprimirTicketCliente={() => setVerTicketPedido({ pedido: ultimoPedidoRealizado, tipo: 'cliente' })}
          onImprimirTicketPago={() => setVerTicketPedido({ pedido: ultimoPedidoRealizado, tipo: 'pago' })}
        />
      </div>

      {verTicketPedido?.tipo === 'cliente' && (
        <VistaTicketModal
          pedido={verTicketPedido.pedido}
          onClose={() => setVerTicketPedido(null)}
          esVentaRapida={true}
        />
      )}

      {verTicketPedido?.tipo === 'pago' && (
        <VistaTicketPagoModal
          pedido={verTicketPedido.pedido}
          tipo="pago"
          onClose={() => setVerTicketPedido(null)}
        />
      )}

      {showModalStockCritico && (
        <div className="modal d-block font-monospace" style={{ backgroundColor: 'rgba(0,0,0,0.85)', zIndex: 1060 }}>
          <div className="modal-dialog modal-dialog-centered" style={{ maxWidth: '480px' }}>
            <div
              className="modal-content p-4 shadow-lg"
              style={{
                border: '2px solid #ffc107',
                backgroundColor: isDark ? '#1a1a1c' : '#ffffff',
                borderRadius: '16px',
                color: isDark ? '#ffffff' : '#0f172a'
              }}
            >
              <div className="text-center mb-2">
                <i className="bi bi-exclamation-triangle-fill fs-1" style={{ color: '#ffc107' }}></i>
                <h4 className="fw-bold mt-2 mb-1" style={{ color: '#ffc107' }}>Stock Restante Crítico</h4>
              </div>

              <p className="text-center small mb-3" style={{ color: isDark ? '#f4f4f5' : '#334155' }}>
                El stock disponible quedará dentro del límite de tolerancia para los siguientes ítems teniendo en cuenta las 5 unidades de respaldo:
              </p>

              <div className="d-flex flex-column gap-2 mb-3" style={{ maxHeight: '200px', overflowY: 'auto' }}>
                {conflictosStockCritico.map((item, idx) => (
                  <div
                    key={idx}
                    className="p-3 rounded-3 d-flex justify-content-between align-items-center"
                    style={{
                      backgroundColor: isDark ? '#262629' : '#f8fafc',
                      border: `1px solid ${isDark ? '#3f3f46' : '#cbd5e1'}`
                    }}
                  >
                    <div>
                      <div className="fw-bold small" style={{ color: isDark ? '#ffffff' : '#0f172a' }}>{item.nombre}</div>
                      <small style={{ color: isDark ? '#a1a1aa' : '#64748b', fontSize: '0.75rem' }}>{item.tipo}</small>
                    </div>
                    <span
                      className="badge text-dark fw-bold px-2 py-1"
                      style={{ backgroundColor: '#eab308', fontSize: '0.75rem' }}
                    >
                      Quedarán {item.quedaran} {item.unidad} (Tolerancia: {item.tolerancia} {item.unidad})
                    </span>
                  </div>
                ))}
              </div>

              <p className="text-center small mb-4" style={{ color: isDark ? '#a1a1aa' : '#64748b', fontSize: '0.8rem' }}>
                Se recomienda reponer stock. ¿Deseas continuar con el pedido de todas formas?
              </p>

              <div className="d-flex gap-2 justify-content-center">
                <button
                  type="button"
                  className="btn btn-danger btn-sm flex-fill py-2 font-monospace fw-bold"
                  onClick={() => setShowModalStockCritico(false)}
                >
                  Cancelar y revisar
                </button>
                <button
                  type="button"
                  className="btn btn-sm flex-fill py-2 font-monospace fw-bold"
                  style={{ backgroundColor: '#eab308', color: '#ffff', border: 'none' }}
                  onClick={continuarFlujoPostStock}
                >
                  Continuar de todas formas
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {showModalMaquinas && (
        <div className="modal d-block font-monospace" style={{ backgroundColor: 'rgba(0,0,0,0.85)', zIndex: 1060 }}>
          <div className="modal-dialog modal-dialog-centered">
            <div
              className="modal-content p-4 shadow-lg"
              style={{
                border: '2px solid #ffc107',
                backgroundColor: isDark ? '#1a1a1c' : '#ffffff',
                borderRadius: '16px',
                color: isDark ? '#ffffff' : '#0f172a'
              }}
            >
              <div className="text-center mb-3">
                <i className="bi bi-exclamation-triangle-fill fs-1 text-warning"></i>
                <h5 className="fw-bold mt-2 text-warning">¡Atención! Maquinaria Fuera de Servicio</h5>
              </div>

              <p className="small" style={{ color: isDark ? '#f4f4f5' : '#334155' }}>
                Los siguientes productos seleccionados requieren maquinaria que actualmente no está operativa:
              </p>

              <div className="list-group mb-3" style={{ maxHeight: '200px', overflowY: 'auto' }}>
                {conflictosMaquinas.map((conf, idx) => (
                  <div
                    key={idx}
                    className="list-group-item d-flex justify-content-between align-items-center"
                    style={{
                      backgroundColor: isDark ? '#262629' : '#f8fafc',
                      color: isDark ? '#ffffff' : '#0f172a',
                      borderColor: isDark ? '#3f3f46' : '#cbd5e1'
                    }}
                  >
                    <div>
                      <div className="fw-bold">{conf.productoNombre}</div>
                      <small style={{ color: isDark ? '#a1a1aa' : '#64748b' }}>Equipo: {conf.maquinaNombre}</small>
                    </div>
                    <span className="badge bg-danger">{conf.estado}</span>
                  </div>
                ))}
              </div>

              <div className="d-flex gap-2 justify-content-center">
                <button
                  className="btn btn-sm px-3 text-white"
                  style={{ backgroundColor: '#e22e2e', border: '1px solid #e22e2e', borderRadius: '6px' }}
                  onClick={() => setShowModalMaquinas(false)}
                >
                  Cancelar / Volver
                </button>
                <button
                  className="btn btn-sm px-3 font-weight-bold"
                  style={{ backgroundColor: '#eab308', color: '#ffff', border: '1px solid #eab308', borderRadius: '6px', fontWeight: 'bold' }}
                  onClick={() => {
                    setShowModalMaquinas(false);
                    setConfirmarMaquinaNoDisponible(true);
                    setShowModalMetodoPago(true);
                  }}
                >
                  Continuar de todos modos
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {suceso.show && (
        <div className="modal d-block font-monospace" style={{ backgroundColor: 'rgba(0,0,0,0.85)', zIndex: 1060 }}>
          <div className="modal-dialog modal-sm modal-dialog-centered">
            <div
              className="modal-content p-4 text-center shadow-lg"
              style={{
                border: '2px solid #8e45e0',
                backgroundColor: isDark ? '#1a1a1c' : '#ffffff',
                borderRadius: '16px',
                color: isDark ? '#ffffff' : '#0f172a'
              }}
            >
              <i className={`bi ${suceso.tipo === 'exito' ? 'bi-check-circle' : 'bi-x-circle'} fs-1 mb-2`} style={{ color: '#8e45e0' }}></i>
              <h5 className="fw-bold">{suceso.titulo}</h5>
              <p className="small" style={{ color: isDark ? '#a1a1aa' : '#64748b' }}>{suceso.mensaje}</p>

              <div className="d-flex flex-column gap-2 mt-3">
                {suceso.tipo === 'exito' && suceso.titulo === '¡Éxito!' && ultimoPedidoRealizado && (
                  <div className="d-flex gap-2 justify-content-center">
                    <button
                      className="btn fw-bold text-dark btn-sm flex-fill py-2"
                      style={{ backgroundColor: '#eab308' }}
                      onClick={() => {
                        setSuceso({ ...suceso, show: false });
                        setVerTicketPedido({ pedido: ultimoPedidoRealizado, tipo: 'cliente' });
                      }}
                    >
                      <i className="bi bi-printer-fill me-1"></i> T. Cliente
                    </button>
                    <button
                      className="btn fw-bold text-dark btn-sm flex-fill py-2"
                      style={{ backgroundColor: '#38bdf8' }}
                      onClick={() => {
                        setSuceso({ ...suceso, show: false });
                        setVerTicketPedido({ pedido: ultimoPedidoRealizado, tipo: 'pago' });
                      }}
                    >
                      <i className="bi bi-receipt me-1"></i> T. Pago
                    </button>
                  </div>
                )}
                <button className="btn btn-secondary px-4 fw-semibold mt-1" onClick={() => setSuceso({ ...suceso, show: false })}>
                  Cerrar
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {confirmarCancelacion && (
        <div className="modal d-block font-monospace" style={{ backgroundColor: 'rgba(0,0,0,0.85)', zIndex: 1060 }}>
          <div className="modal-dialog modal-sm modal-dialog-centered">
            <div
              className="modal-content p-4 text-center shadow-lg"
              style={{
                border: '2px solid #8e45e0',
                backgroundColor: isDark ? '#1a1a1c' : '#ffffff',
                borderRadius: '16px',
                color: isDark ? '#ffffff' : '#0f172a'
              }}
            >
              <i className="bi bi-exclamation-triangle fs-1 mb-2" style={{ color: '#8e45e0' }}></i>
              <h5 className="fw-bold">¿Cancelar venta?</h5>
              <p className="small" style={{ color: isDark ? '#a1a1aa' : '#64748b' }}>Esta acción vaciará el carrito. ¿Estás seguro?</p>
              <div className="d-flex gap-2 justify-content-center mt-3">
                <button className="btn btn-secondary btn-sm px-3" onClick={() => setConfirmarCancelacion(false)}>Cerrar</button>
                <button className="btn btn-danger btn-sm px-3" onClick={ejecutarCancelacion}>Sí, cancelar</button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};