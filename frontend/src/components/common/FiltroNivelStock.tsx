import React from 'react';

export type NivelStock = 'todos' | 'ok' | 'proximo' | 'critico' | 'sin';

/** Mismo criterio que el modal de Stock Crítico: crítico = en el mínimo o debajo; por agotarse = hasta 5 unidades arriba. */
export const nivelDeStock = (actual: number, minimo: number): Exclude<NivelStock, 'todos'> => {
  if (actual <= 0) return 'sin';
  if (actual <= minimo) return 'critico';
  if (actual <= minimo + 5) return 'proximo';
  return 'ok';
};

export const NOMBRE_NIVEL: Record<NivelStock, string> = {
  todos: 'Todos',
  ok: 'Con stock',
  proximo: 'Por agotarse',
  critico: 'Stock crítico',
  sin: 'Sin stock',
};

const BOTONES: { nivel: NivelStock; icono: string; color: string }[] = [
  { nivel: 'todos', icono: 'bi-list-ul', color: 'secondary' },
  { nivel: 'ok', icono: 'bi-check-circle', color: 'success' },
  { nivel: 'proximo', icono: 'bi-hourglass-split', color: 'warning' },
  { nivel: 'critico', icono: 'bi-exclamation-triangle', color: 'danger' },
  { nivel: 'sin', icono: 'bi-x-octagon', color: 'dark' },
];

interface Props {
  nivel: NivelStock;
  setNivel: (n: NivelStock) => void;
  conteos: Record<NivelStock, number>;
  onExcel: () => void;
  onPdf: () => void;
  hayFilas: boolean;
  isDark: boolean;
}

/** Botones para ver el listado por nivel de stock y descargar lo que se está viendo en Excel o PDF. */
export const FiltroNivelStock: React.FC<Props> = ({ nivel, setNivel, conteos, onExcel, onPdf, hayFilas, isDark }) => (
  <div className="d-flex flex-wrap align-items-center justify-content-between gap-2 mb-2 font-monospace">
    <div className="d-flex flex-wrap gap-2" role="group" aria-label="Filtrar por nivel de stock">
      {BOTONES.map(({ nivel: n, icono, color }) => {
        const activo = nivel === n;
        const c = color === 'dark' && isDark ? 'light' : color;
        return (
          <button
            key={n}
            type="button"
            className={`btn btn-sm fw-semibold d-inline-flex align-items-center gap-1 ${activo ? `btn-${c}` : `btn-outline-${c}`}`}
            aria-pressed={activo}
            onClick={() => setNivel(n)}
          >
            <i className={`bi ${icono}`}></i>
            {NOMBRE_NIVEL[n]}
            <span className={`badge rounded-pill ms-1 ${activo ? 'bg-light text-dark' : `bg-${c} ${c === 'warning' || c === 'light' ? 'text-dark' : 'text-white'}`}`}>
              {conteos[n]}
            </span>
          </button>
        );
      })}
    </div>
    <div className="d-flex gap-2">
      <button
        type="button"
        className="btn btn-sm btn-outline-success fw-semibold d-inline-flex align-items-center gap-1"
        onClick={onExcel}
        disabled={!hayFilas}
        title="Descargar en Excel lo que se ve en la tabla"
      >
        <i className="bi bi-file-earmark-excel-fill"></i> Excel
      </button>
      <button
        type="button"
        className="btn btn-sm btn-outline-danger fw-semibold d-inline-flex align-items-center gap-1"
        onClick={onPdf}
        disabled={!hayFilas}
        title="Descargar en PDF lo que se ve en la tabla"
      >
        <i className="bi bi-file-earmark-pdf-fill"></i> PDF
      </button>
    </div>
  </div>
);
