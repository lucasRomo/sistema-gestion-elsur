import React from 'react';
import { useTheme } from '../../../../Context/ThemeContext';

interface FiltrosHistorialProps {
  filtroTexto: string;
  setFiltroTexto: (value: string) => void;
  filtroEstadoHistorial: string;
  setFiltroEstadoHistorial: (value: string) => void;
}

export const FiltrosHistorial: React.FC<FiltrosHistorialProps> = ({
  filtroTexto,
  setFiltroTexto,
  filtroEstadoHistorial,
  setFiltroEstadoHistorial,
}) => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';

  const containerBg = isDark ? '#1b1b1b' : '#ffffff';
  const containerBorder = isDark ? '#3f3f46' : '#cbd5e1';
  const mutedText = isDark ? 'rgba(255,255,255,0.6)' : '#64748b';
  const inputBg = isDark ? '#1b1b1b' : '#ffffff';
  const inputTextColor = isDark ? 'text-white' : 'text-dark';
  const inputBorder = isDark ? '#3f3f46' : '#cbd5e1';

  // Si en la búsqueda hay una fecha dd/mm/aaaa, el calendario la muestra elegida.
  const coincidenciaFecha = filtroTexto.trim().match(/^(\d{1,2})[/-](\d{1,2})[/-](\d{4})$/);
  const fechaElegida = coincidenciaFecha
    ? `${coincidenciaFecha[3]}-${coincidenciaFecha[2].padStart(2, '0')}-${coincidenciaFecha[1].padStart(2, '0')}`
    : '';

  return (
    <div 
      className="row g-3 align-items-center mb-4 p-3 rounded-3 shadow-sm font-monospace d-print-none" 
      style={{ 
        backgroundColor: containerBg, 
        border: `1px solid ${containerBorder}`,
        transition: 'all 0.2s ease-in-out'
      }}
    >
      <div className="col-md-5">
        <label className="form-label small fw-semibold" style={{ color: mutedText }}>
          Filtro por Cliente, Empleado o Fecha:
        </label>
        <input 
          type="text" 
          className={`form-control ${inputTextColor} py-2 font-monospace shadow-none`}
          style={{ backgroundColor: inputBg, borderColor: inputBorder }}
          placeholder="Cliente, empleado, N° de pedido o fecha (ej: 'Juan', '125' o '14/07/2026')..." 
          value={filtroTexto}
          onChange={(e) => setFiltroTexto(e.target.value)}
        />
      </div>

      {/* Calendario: carga la fecha en la búsqueda (dd/mm/aaaa), que el backend filtra por
          fecha de creación o de cierre del pedido. */}
      <div className="col-md-3">
        <label className="form-label small fw-semibold" style={{ color: mutedText }}>
          Fecha:
        </label>
        <input
          type="date"
          className={`form-control ${inputTextColor} py-2 font-monospace shadow-none`}
          style={{ backgroundColor: inputBg, borderColor: inputBorder, colorScheme: isDark ? 'dark' : 'light' }}
          value={fechaElegida}
          onChange={(e) => {
            const [a, m, d] = e.target.value.split('-');
            setFiltroTexto(e.target.value ? `${d}/${m}/${a}` : '');
          }}
          title="Pedidos creados o cerrados ese día"
        />
      </div>

      <div className="col-md-4">
        <label className="form-label small fw-semibold" style={{ color: mutedText }}>
          Estado:
        </label>
        <select 
          className={`form-select ${inputTextColor} py-2 font-monospace shadow-none`}
          style={{ backgroundColor: inputBg, borderColor: inputBorder }}
          value={filtroEstadoHistorial}
          onChange={(e) => setFiltroEstadoHistorial(e.target.value)}
        >
          <option value="TODOS">Todos los concluidos (Cerrados)</option>
          <option value="ENTREGADO">ENTREGADOS</option>
          <option value="CANCELADO">CANCELADOS</option>
        </select>
      </div>
    </div>
  );
};