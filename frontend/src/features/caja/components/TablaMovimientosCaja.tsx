import React, { useState } from 'react';
import type { MovimientoCaja } from '../types/caja';
import { renderBadgeCategoria } from './RenderBadgeCategoria';

import { formatearMonto } from '../../../utils/formato';
interface TablaMovimientosCajaProps {
  movimientos: MovimientoCaja[];
  isDark: boolean;
  tableWrapBg: string;
  cardBorder: string;
  shadowStyle: string;
  theadBg: string;
  onVerComprobante: (url: string) => void;
  onVerTicket: (movimiento: any) => void;
}

export const TablaMovimientosCaja: React.FC<TablaMovimientosCajaProps> = ({
  movimientos,
  isDark,
  tableWrapBg,
  cardBorder,
  shadowStyle,
  theadBg,
  onVerComprobante,
  onVerTicket
}) => {
  // Filtros rápidos: con muchos movimientos en el día costaba encontrar, por ejemplo, solo
  // los egresos o solo las transferencias.
  const [filtroTipo, setFiltroTipo] = useState<'TODOS' | 'INGRESO' | 'EGRESO'>('TODOS');
  const [filtroMetodo, setFiltroMetodo] = useState('TODOS');
  const metodos = Array.from(new Set(movimientos.map((m) => m.metodoPago || 'EFECTIVO')));
  const movimientosVisibles = movimientos.filter((m) =>
    (filtroTipo === 'TODOS' || (filtroTipo === 'EGRESO') === (m.tipoMovimiento === 'EGRESO')) &&
    (filtroMetodo === 'TODOS' || (m.metodoPago || 'EFECTIVO') === filtroMetodo))
    // El último movimiento va arriba: el backend no asegura ningún orden.
    .sort((a, b) => (b.idMovimiento || 0) - (a.idMovimiento || 0));

  const chip = (valor: typeof filtroTipo, texto: string, color: string) => {
    const activo = filtroTipo === valor;
    return (
      <button
        type="button"
        className="btn btn-sm py-0 px-2 fw-semibold"
        style={{ fontSize: '0.75rem', borderRadius: '999px', border: `1px solid ${activo ? color : cardBorder}`, backgroundColor: activo ? color : 'transparent', color: activo ? '#ffffff' : (isDark ? '#d4d4d8' : '#475569') }}
        onClick={() => setFiltroTipo(valor)}
        aria-pressed={activo}
      >
        {texto}
      </button>
    );
  };

  return (
    <div className="col-12 col-xl-9 d-flex flex-column">
      <div className="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
        <h5 className="mb-0 fw-semibold">Registro de Movimientos de Caja</h5>
        <div className="d-flex align-items-center gap-2 flex-wrap">
          {chip('TODOS', 'Todos', '#8e45e0')}
          {chip('INGRESO', 'Ingresos', '#16a34a')}
          {chip('EGRESO', 'Egresos', '#dc3545')}
          <select
            className="form-select form-select-sm py-0"
            style={{ width: 'auto', fontSize: '0.75rem', backgroundColor: tableWrapBg, color: isDark ? '#ffffff' : '#0f172a', borderColor: cardBorder }}
            value={filtroMetodo}
            onChange={(e) => setFiltroMetodo(e.target.value)}
            aria-label="Filtrar por método de pago"
          >
            <option value="TODOS">Todos los métodos</option>
            {metodos.map((m) => <option key={m} value={m}>{m}</option>)}
          </select>
        </div>
      </div>

      <div className="p-3 rounded-3 d-flex flex-column" style={{ backgroundColor: tableWrapBg, border: `1px solid ${cardBorder}`, boxShadow: shadowStyle, height: 'clamp(315px, 45vh, 520px)' }}>
        <div className="table-responsive flex-grow-1" style={{ backgroundColor: tableWrapBg, height: '100%', overflowY: 'auto' }}>
          <table className="table table-hover m-0 align-middle text-center" style={{ '--bs-table-bg': tableWrapBg, '--bs-table-hover-bg': isDark ? 'rgba(255, 255, 255, 0.05)' : 'rgba(0, 0, 0, 0.075)', color: isDark ? '#fff' : 'inherit' } as React.CSSProperties}>
            <thead style={{ position: 'sticky', top: 0, backgroundColor: theadBg, zIndex: 1 }}>
              <tr className="text-muted border-secondary" style={{ fontSize: '0.9rem' }}>
                <th style={{ width: '60px' }}>ID</th>
                <th style={{ width: '85px' }}>Hora</th>
                <th style={{ width: '90px' }}>Monto</th>
                <th style={{ width: '110px' }}>Método</th>
                <th style={{ width: '120px' }}>Categoría</th>
                <th className="text-start">Descripción</th>
                <th style={{ width: '110px' }}>Usuario</th>
                <th style={{ width: '60px' }}>Ped.</th>
                <th style={{ width: '120px' }}>Acciones</th>
              </tr>
            </thead>
            <tbody>
              {movimientosVisibles.length === 0 ? (
                <tr><td colSpan={9} className="py-5 opacity-50">
                  {movimientos.length === 0 ? 'No hay movimientos registrados hoy' : 'Ningún movimiento coincide con el filtro'}
                </td></tr>
              ) : (
                [...movimientosVisibles].reverse().map((m, idx) => {
                  const imagenAdjunta =
                    m.comprobanteImagen ||
                    m.comprobante ||
                    m.imagenComprobante ||
                    m.comprobante_imagen ||
                    m.imagen_comprobante ||
                    m.urlComprobante ||
                    m.url_comprobante;

                  return (
                    <tr key={m.id_movimiento || m.idMovimiento || idx} className="border-secondary" style={{ fontSize: '0.95rem' }}>
                      <td className="fw-bold opacity-75">
                        #{m.id_movimiento || m.idMovimiento || '-'}
                      </td>
                      <td style={{ whiteSpace: 'nowrap' }} title={new Date(m.fecha).toLocaleString('es-AR')}>{new Date(m.fecha).toLocaleTimeString('es-AR', { hour: '2-digit', minute: '2-digit' })}</td>
                      <td className={`fw-bold ${m.tipoMovimiento === 'EGRESO' ? 'text-danger' : 'text-success'}`}>
                        {m.tipoMovimiento === 'EGRESO' ? '-' : '+'}${formatearMonto(Number(m.monto))}
                      </td>
                      <td>
                        <span className="badge bg-secondary font-monospace">
                          {m.metodoPago || 'EFECTIVO'}
                        </span>
                      </td>
                      <td>{renderBadgeCategoria(m, isDark)}</td>

                      <td>
                        <div
                          className="text-start"
                          style={{ wordBreak: 'break-word', minWidth: '130px' }}
                          title={m.descripcion || 'Sin descripción'}
                        >
                          {m.descripcion || '-'}
                        </div>
                      </td>

                      <td>
                        {(() => {
                          const u = m.usuario;

                          if (u && typeof u === 'object') {
                            const nombreCompleto = `${u.nombre || u.first_name || ''} ${u.apellido || u.last_name || ''}`.trim();
                            if (nombreCompleto) return nombreCompleto;

                            if (u.nombreUsuario) return u.nombreUsuario;
                            if (u.username) return u.username;
                            if (u.nombre_usuario) return u.nombre_usuario;
                          }

                          if (typeof u === 'string' && isNaN(Number(u))) {
                            return u;
                          }

                          return 'Usuario no disponible';
                        })()}
                      </td>
                      <td>
                        {m.pedido?.idPedido || m.pedido?.id_pedido
                          ? `#${m.pedido?.idPedido || m.pedido?.id_pedido}`
                          : (m.descripcion?.includes('Pedido #') ? `#${m.descripcion.split('#')[1]?.trim()}` : '-')}
                      </td>
                      <td style={{ backgroundColor: 'transparent' }}>
                        <div className="d-flex justify-content-center gap-1">
                          {imagenAdjunta && (
                            <button
                              type="button"
                              className="btn btn-sm btn-outline-info border-0 p-1"
                              title="Ver Comprobante de Transferencia"
                              onClick={() => onVerComprobante(imagenAdjunta)}
                            >
                              <i className="bi bi-eye fs-5"></i>
                            </button>
                          )}

                          <button
                            type="button"
                            className="btn btn-sm btn-outline-info border-0 p-1"
                            title="Ver Ticket de Comprobante"
                            onClick={() => onVerTicket(m)}
                          >
                            <i className="bi bi-receipt fs-5"></i>
                          </button>
                        </div>
                      </td>
                    </tr>
                  );
                })
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
