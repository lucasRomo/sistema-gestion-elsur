// Algunos registros viejos (y la baja de productos/apuntes hasta dic. 2026) guardaban "Inactivo"
// en vez de "Desactivado": para los filtros y las etiquetas son lo mismo.
export const normalizarEstado = (estado?: string | null): string => {
  const valor = (estado ?? '').trim();
  return valor.toLowerCase() === 'inactivo' ? 'Desactivado' : valor;
};

// ¿El estado del registro coincide con el elegido en el filtro? (sin distinguir mayúsculas)
export const coincideEstado = (estado: string | null | undefined, filtro: string): boolean =>
  normalizarEstado(estado).toLowerCase() === normalizarEstado(filtro).toLowerCase();
