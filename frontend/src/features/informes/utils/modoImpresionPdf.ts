

const ID_ESTILO = 'modo-impresion-pdf-informes';
const CLASE_ACTIVA = 'pdf-export-mode';

const asegurarEstiloInyectado = () => {
  if (document.getElementById(ID_ESTILO)) return;

  const style = document.createElement('style');
  style.id = ID_ESTILO;
  style.innerHTML = `
    /* Texto de ejes, leyendas y etiquetas: oscuro con halo blanco */
    /* AÑADIDO tspan AL SELECTOR */
    .${CLASE_ACTIVA} svg text,
    .${CLASE_ACTIVA} svg text tspan {
      fill: #18181b !important;
      stroke: #ffffff !important;
      stroke-width: 3px !important;
      paint-order: stroke !important;
    }

    /* Texto de la leyenda (se renderiza como <span>, no como SVG) */
    .${CLASE_ACTIVA} .recharts-legend-item-text {
      color: #18181b !important;
    }

    /* Líneas guía de las etiquetas de las tortas y grilla: gris oscuro
       visible sobre blanco (en vez del gris claro pensado para fondo oscuro) */
    .${CLASE_ACTIVA} svg polyline,
    .${CLASE_ACTIVA} .recharts-cartesian-grid line,
    .${CLASE_ACTIVA} .recharts-cartesian-axis-line,
    .${CLASE_ACTIVA} .recharts-cartesian-axis-tick-line {
      stroke: #71717a !important;
    }

    /* Oculta cualquier tooltip que haya quedado activo por el mouse: nunca
       queremos que el "cartel" de hover salga en la imagen del PDF. */
    .${CLASE_ACTIVA} .recharts-tooltip-wrapper {
      display: none !important;
      visibility: hidden !important;
      opacity: 0 !important;
    }
  `;
  document.head.appendChild(style);
};
export const capturarElementoParaPdf = async (
  elementoOriginal: HTMLElement
): Promise<HTMLCanvasElement> => {
  asegurarEstiloInyectado();

  // Recharts dibuja las etiquetas de las tortas recién cuando termina la animación: si se exporta
  // justo después de cambiar un filtro o cerrar la comparación, la torta salía sin etiquetas.
  const inicioEspera = Date.now();
  while (
    elementoOriginal.querySelector('.recharts-pie') &&
    !elementoOriginal.querySelector('.recharts-pie-labels') &&
    Date.now() - inicioEspera < 3000
  ) {
    await new Promise((resolver) => setTimeout(resolver, 100));
  }

  const rect = elementoOriginal.getBoundingClientRect();

  // En pantalla la leyenda de las tortas tiene alto fijo con scroll; en el PDF no se puede
  // scrollear, así que se muestra entera debajo del gráfico (antes salía cortada).
  const leyendasOriginales = Array.from(elementoOriginal.querySelectorAll<HTMLElement>('.recharts-legend-wrapper'));
  const altoExtra = leyendasOriginales.reduce((max, el) => Math.max(max, el.scrollHeight - el.clientHeight), 0);
  // scrollHeight: el gráfico (360 px) es más alto que su tarjeta (340 px) y la leyenda queda abajo de todo.
  // En las tortas, la leyenda baja un poco para no pisar la etiqueta de la porción de más abajo
  // (pasaba cuando el nombre ocupa dos líneas, por ejemplo con la ventana de una tablet).
  const separacionLeyenda = elementoOriginal.querySelector('.recharts-pie') ? 16 : 0;
  const altoFinal = Math.max(rect.height, elementoOriginal.scrollHeight) + altoExtra + separacionLeyenda;

  const clon = elementoOriginal.cloneNode(true) as HTMLElement;
  clon.style.width = `${rect.width}px`;
  clon.style.height = `${altoFinal}px`;
  clon.classList.add(CLASE_ACTIVA);
  clon.querySelectorAll<HTMLElement>('.recharts-legend-wrapper').forEach((el, i) => {
    const original = leyendasOriginales[i];
    if (!original) return;
    if (separacionLeyenda) {
      el.style.top = `${original.offsetTop + separacionLeyenda}px`;
      el.style.bottom = 'auto';
    }
    if (original.scrollHeight <= original.clientHeight) return;
    el.style.top = `${original.offsetTop + separacionLeyenda}px`;
    el.style.bottom = 'auto';
    el.style.height = 'auto';
    el.style.maxHeight = 'none';
    el.style.overflow = 'visible';
  });

  clon.querySelectorAll('.recharts-tooltip-wrapper').forEach((el) => el.remove());

  const contenedorOffscreen = document.createElement('div');
  contenedorOffscreen.style.position = 'fixed';
  contenedorOffscreen.style.top = '0';
  contenedorOffscreen.style.left = '-99999px';
  contenedorOffscreen.style.width = `${rect.width}px`;
  contenedorOffscreen.style.height = `${altoFinal}px`;
  contenedorOffscreen.style.backgroundColor = '#ffffff';
  contenedorOffscreen.style.pointerEvents = 'none';

  contenedorOffscreen.appendChild(clon);
  document.body.appendChild(contenedorOffscreen);

  try {
    // Se descarga recién al exportar el informe (~200 KB).
    const { default: html2canvas } = await import('html2canvas');
    const canvas = await html2canvas(clon, {
      scale: 3,
      useCORS: true,
      logging: false,
      backgroundColor: '#ffffff'
    });
    return canvas;
  } finally {
    document.body.removeChild(contenedorOffscreen);
  }
};
