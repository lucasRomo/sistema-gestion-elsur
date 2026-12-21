import { cargarExcel, cargarPdf } from '../../../utils/cargarExportadores';
import type { Producto } from '../types/Producto';

import { formatearMonto } from '../../../utils/formato';
export const exportarProductosExcel = async (productos: Producto[], filtro?: string) => {
  const Excel = await cargarExcel();
  const workbook = new Excel.Workbook();
  const worksheet = workbook.addWorksheet('Gestión de Productos');

  worksheet.columns = [
    { header: 'ID', key: 'id' },
    { header: 'Nombre Producto', key: 'nombre' },
    { header: 'Categoría', key: 'categoria' },
    { header: 'Precio Base ($)', key: 'precio' },
    { header: 'Stock', key: 'stock' },
    { header: 'Máquina Necesaria', key: 'maquina' },
    { header: 'Estado', key: 'estado' },
  ];

  productos.forEach((p) => {
    const maquinaNombre = p.maquinaNecesaria?.nombre || p.maquinaNecesaria?.nombreMaquina || 'No aplica';
    
    worksheet.addRow({
      id: p.idProducto ?? '-',
      nombre: p.nombreProducto,
      categoria: p.categoria?.nombre || '-',
      precio: p.precioBase != null ? Number(p.precioBase) : 0,
      stock: p.stock ?? 0,
      maquina: maquinaNombre,
      estado: p.estado,
    });
  });

  const headerRow = worksheet.getRow(1);
  headerRow.font = { bold: true };
  headerRow.fill = {
    type: 'pattern',
    pattern: 'solid',
    fgColor: { argb: 'E2E8F0' },
  };

  worksheet.columns.forEach((column) => {
    let maxLen = 0;

    if (column.values && Array.isArray(column.values)) {
      column.values.forEach((val) => {
        if (val !== null && val !== undefined) {
          const strVal = typeof val === 'object' ? JSON.stringify(val) : String(val);
          if (strVal.length > maxLen) {
            maxLen = strVal.length;
          }
        }
      });
    }

    column.width = Math.max(maxLen + 6, 15);
  });

  const buffer = await workbook.xlsx.writeBuffer();
  const blob = new Blob([buffer], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
  const url = window.URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  const fecha = new Date().toISOString().slice(0, 10);
  anchor.download = `Gestion_Productos${filtro ? '_' + filtro.replace(/\s+/g, '_') : ''}_${fecha}.xlsx`;
  anchor.click();
  window.URL.revokeObjectURL(url);
};

export const exportarProductosPDF = async (
  productos: Producto[],
  fechaDesde?: string,
  fechaHasta?: string,
  filtro?: string
) => {
  const { jsPDF, autoTable } = await cargarPdf();
  const doc = new jsPDF('landscape');

  const pageWidth = doc.internal.pageSize.getWidth();
  const margin = 14;

  doc.setFillColor(24, 24, 27);
  doc.rect(0, 0, pageWidth, 28, 'F');

  doc.setTextColor(255, 255, 255);
  doc.setFont('helvetica', 'bold');
  doc.setFontSize(14);
  doc.text(filtro ? `INFORME DE GESTIÓN DE PRODUCTOS - ${filtro.toUpperCase()}` : 'INFORME DE GESTIÓN DE PRODUCTOS', margin, 12);

  doc.setFont('helvetica', 'normal');
  doc.setFontSize(9);
  doc.setTextColor(161, 161, 170);

  const rangoTexto = fechaDesde && fechaHasta 
    ? `Rango de datos: ${fechaDesde} al ${fechaHasta}` 
    : `Total de registros: ${productos.length}`;

  doc.text(rangoTexto, margin, 20);
  doc.text(`Generado: ${new Date().toLocaleDateString('es-AR')}`, pageWidth - margin - 35, 20);

  const tableColumn = [
    'ID',
    'Producto',
    'Categoría',
    'Precio ($)',
    'Stock',
    'Máquina Necesaria',
    'Estado',
  ];

  const tableRows = productos.map((p) => [
    `#${p.idProducto ?? '-'}`,
    p.nombreProducto,
    p.categoria?.nombre || '-',
    `$${p.precioBase != null ? formatearMonto(Number(p.precioBase)) : '0,00'}`,
    p.stock ?? 0,
    p.maquinaNecesaria?.nombre || p.maquinaNecesaria?.nombreMaquina || 'No aplica',
    p.estado,
  ]);

  autoTable(doc, {
    head: [tableColumn],
    body: tableRows,
    startY: 34,
    styles: { fontSize: 8 },
    headStyles: { fillColor: [11, 201, 248], textColor: [255, 255, 255], fontStyle: 'bold' },
    alternateRowStyles: { fillColor: [245, 245, 245] },
  });

  const fecha = new Date().toISOString().slice(0, 10);
  doc.save(`Gestion_Productos${filtro ? '_' + filtro.replace(/\s+/g, '_') : ''}_${fecha}.pdf`);
};