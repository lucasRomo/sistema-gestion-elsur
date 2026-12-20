
const RADIAN = Math.PI / 180;
const RADIO_QUIEBRE = 8;    
const RADIO_LABEL = 12; 
const ESPACIO_MIN_VERTICAL = 40;
// Tiene que coincidir con el paddingAngle de las tortas de Informes.
const PADDING_PORCION = 5;

interface EtiquetaCalculada {
  name: string;
  value: number;
  xBorde: number;
  yBorde: number;
  xQuiebre: number;
  yQuiebre: number;
  x: number;
  y: number;
  textAnchor: 'start' | 'end';
}

export function normalizarDatosTorta<T extends Record<string, any>>(
  dataset: T[],
  minFraccion: number = 0.06
): (T & { valorGrafico: number })[] {
  const obtenerValor = (d: T) =>
    Number(d.value ?? d.totalGastado ?? d.saldoDeudor ?? 0);

  const total = dataset.reduce((acc, d) => acc + obtenerValor(d), 0);

  if (total <= 0 || dataset.length === 0) {
    return dataset.map((d) => ({ ...d, valorGrafico: obtenerValor(d) }));
  }

  const minimoAbsoluto = total * minFraccion;

  const chicas = dataset.filter((d) => {
    const v = obtenerValor(d);
    return v > 0 && v < minimoAbsoluto;
  });
  const grandes = dataset.filter((d) => obtenerValor(d) >= minimoAbsoluto);

  const sumaGrandes = grandes.reduce((acc, d) => acc + obtenerValor(d), 0);
  const deficit = chicas.reduce(
    (acc, d) => acc + (minimoAbsoluto - obtenerValor(d)),
    0
  );


  if (deficit <= 0 || sumaGrandes <= 0) {
    return dataset.map((d) => ({ ...d, valorGrafico: obtenerValor(d) }));
  }

  return dataset.map((d) => {
    const valor = obtenerValor(d);
    if (valor <= 0) return { ...d, valorGrafico: 0 };
    if (valor < minimoAbsoluto) return { ...d, valorGrafico: minimoAbsoluto };

    const proporcion = valor / sumaGrandes;
    return { ...d, valorGrafico: Math.max(0, valor - deficit * proporcion) };
  });
}

const calcularPosicionesSinColision = (
  dataset: any[],
  cx: number,
  cy: number,
  outerRadius: number
): Record<number, EtiquetaCalculada> => {
  const valorAnguloDe = (d: any) =>
    Number(d.valorGrafico ?? d.value ?? d.totalGastado ?? d.saldoDeudor ?? 0);
  const total = dataset.reduce((acc, d) => acc + valorAnguloDe(d), 0) || 1;

  // Mismos ángulos que dibuja Recharts: cada porción con valor deja una separación de
  // PADDING_PORCION grados. Sin contarla, con muchas porciones (por ejemplo los estados de un
  // mes) las líneas se iban corriendo y terminaban señalando los huecos entre porciones.
  const conValor = dataset.filter((d) => valorAnguloDe(d) !== 0).length;
  const anguloUtil = 360 - conValor * PADDING_PORCION;
  let finAnterior = 0;

  const crudas = dataset.map((d, i) => {
    const valorReal = Number(d.value ?? d.totalGastado ?? d.saldoDeudor ?? 0);
    const valorAngulo = valorAnguloDe(d);
    const inicio = i === 0 ? 0 : finAnterior + (valorAngulo !== 0 ? PADDING_PORCION : 0);
    const fin = inicio + (valorAngulo / total) * anguloUtil;
    finAnterior = fin;
    const midAngle = (inicio + fin) / 2;

    const anguloRad = -midAngle * RADIAN;
    const xBorde = cx + outerRadius * Math.cos(anguloRad);
    const yBorde = cy + outerRadius * Math.sin(anguloRad);
    const xQuiebre = cx + (outerRadius + RADIO_QUIEBRE) * Math.cos(anguloRad);
    const yObjetivo = cy + (outerRadius + RADIO_LABEL) * Math.sin(anguloRad);
    const lado: 'izquierda' | 'derecha' = Math.cos(anguloRad) >= 0 ? 'derecha' : 'izquierda';

    return { index: i, name: d.name, value: valorReal, valorAngulo, lado, xBorde, yBorde, xQuiebre, yObjetivo };
  }).filter((c) => c.valorAngulo !== 0); // una porción vacía no lleva etiqueta

  const resultado: Record<number, EtiquetaCalculada> = {};

  (['izquierda', 'derecha'] as const).forEach((lado) => {
    const grupo = crudas
      .filter((c) => c.lado === lado)
      .sort((a, b) => a.yObjetivo - b.yObjetivo);

    let yPrevia = -Infinity;
    grupo.forEach((etiqueta) => {
      const yFinal = Math.max(etiqueta.yObjetivo, yPrevia + ESPACIO_MIN_VERTICAL);
      yPrevia = yFinal;

      const xLabel = cx + (lado === 'derecha' ? 1 : -1) * (outerRadius + RADIO_LABEL + 8);

      resultado[etiqueta.index] = {
        name: etiqueta.name,
        value: etiqueta.value,
        xBorde: etiqueta.xBorde,
        yBorde: etiqueta.yBorde,
        xQuiebre: etiqueta.xQuiebre,
        yQuiebre: yFinal,
        x: xLabel,
        y: yFinal,
        textAnchor: lado === 'derecha' ? 'start' : 'end'
      };
    });
  });

  return resultado;
};

// Parte un nombre largo en líneas de hasta "limite" letras, cortando entre palabras; solo una
// palabra que no entra ni sola se corta con guion.
const partirEnLineas = (texto: string, limite: number, maxLineas = 2): string[] => {
  const lineas: string[] = [];
  let actual = '';
  for (const palabra of String(texto ?? '').split(/\s+/).filter(Boolean)) {
    let resto = palabra;
    while (resto.length > limite) {
      if (actual) { lineas.push(actual); actual = ''; }
      lineas.push(resto.slice(0, limite - 1) + '-');
      resto = resto.slice(limite - 1);
    }
    const candidata = actual ? `${actual} ${resto}` : resto;
    if (candidata.length <= limite) actual = candidata;
    else { lineas.push(actual); actual = resto; }
  }
  if (actual) lineas.push(actual);
  if (lineas.length > maxLineas) {
    const recortadas = lineas.slice(0, maxLineas);
    const ultima = recortadas[maxLineas - 1];
    recortadas[maxLineas - 1] = (ultima.length >= limite ? ultima.slice(0, limite - 1) : ultima) + '…';
    return recortadas;
  }
  return lineas;
};

// Ancho aproximado de una letra en negrita, en proporción al tamaño de la fuente.
const ANCHO_LETRA = 0.64;
const FUENTE_MAX = 11;
const FUENTE_MIN_LEGIBLE = 9;

// Elige el tamaño de letra y las líneas para que el nombre entre entero en el lugar libre al costado
// de la torta (antes iba en una sola línea y se cortaba en el borde del gráfico, en pantalla y en el
// PDF). Si ni con letra chica entra sin partir palabras, devuelve null: la etiqueta muestra solo el
// número y el nombre queda en la leyenda, con el mismo color.
const ajustarNombre = (texto: string, anchoLibre: number) => {
  const palabraMasLarga = Math.max(1, ...String(texto ?? '').split(/\s+/).map((p) => p.length));
  for (let fuente = FUENTE_MAX; fuente >= FUENTE_MIN_LEGIBLE; fuente -= 0.5) {
    const letras = Math.floor(anchoLibre / (fuente * ANCHO_LETRA));
    if (letras >= Math.min(palabraMasLarga, 12) && letras >= 6) {
      return { fuente, lineas: partirEnLineas(texto, letras) };
    }
  }
  return null;
};

export const crearRendererEtiquetasSinColision = (
  dataset: any[],
  formatearTexto: (name: string, value: number) => { linea1: string, linea2: string } | string,
  isDark: boolean = true
) => {
  let cache: Record<number, EtiquetaCalculada> | null = null;
  let ultimoCx = 0;
  let ultimoCy = 0;
  let ultimoRadio = 0;

  const colorTexto = isDark ? '#e4e4e7' : '#0f172a';
  const colorLinea = isDark ? '#a1a1aa' : '#64748b';

  const RendererEtiqueta = (props: any) => {
    const { cx, cy, outerRadius, index } = props;

    if (!cache || cx !== ultimoCx || cy !== ultimoCy || outerRadius !== ultimoRadio) {
      ultimoCx = cx;
      ultimoCy = cy;
      ultimoRadio = outerRadius;
      cache = calcularPosicionesSinColision(dataset, cx, cy, outerRadius);
    }

    const pos = cache[index];
    if (!pos) return null;

    const textoFormat = formatearTexto(pos.name, pos.value);
    const esMultilinea = typeof textoFormat === 'object';
    // Lugar libre entre la etiqueta y el borde del gráfico (cx es la mitad del ancho).
    const anchoLibre = cx - (outerRadius + RADIO_LABEL + 8) - 4;
    const ajuste = ajustarNombre(esMultilinea ? textoFormat.linea1 : textoFormat, anchoLibre);
    const fuente = ajuste?.fuente ?? FUENTE_MAX;
    const lineasNombre = ajuste ? ajuste.lineas : esMultilinea ? [] : partirEnLineas(textoFormat, 12);
    const totalLineas = lineasNombre.length + (esMultilinea ? 1 : 0);

    return (
      <g>
        <polyline
          points={`${pos.xBorde},${pos.yBorde} ${pos.xQuiebre},${pos.yQuiebre} ${pos.x},${pos.y}`}
          className="im-pie-label-line"
          stroke={colorLinea}
          fill="none"
          strokeWidth={1}
        />
        <text
          x={pos.x}
          y={pos.y}
          textAnchor={pos.textAnchor}
          dominantBaseline="central"
          className="im-pie-label-text"
          fill={colorTexto} 
          fontSize={fuente}
          fontWeight="bold"
        >
          {lineasNombre.map((linea, i) => (
            <tspan key={i} x={pos.x} dy={i === 0 ? `${-0.6 * (totalLineas - 1)}em` : '1.2em'}>
              {linea}
            </tspan>
          ))}
          {esMultilinea && (
            <tspan x={pos.x} dy={lineasNombre.length ? '1.2em' : 0}>
              {textoFormat.linea2}
            </tspan>
          )}
        </text>
      </g>
    );
  };

  return RendererEtiqueta;
};

export const formatearDinero = (name: string, value: number) => ({
  linea1: name,
  linea2: `$${Number(value || 0).toLocaleString('es-AR')}`
});

export const formatearCantidad = (name: string, value: number) => ({
  linea1: name,
  linea2: `${value}`
});