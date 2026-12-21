import React, { useState, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';

import { ProductoTabla } from '../components/ProductoTabla';
import { ProductoRegistroModal } from '../components/ProductoRegistroModal';
import { ProductosFiltros } from '../components/ProductosFiltros';
import { AumentoMasivoModal } from '../components/AumentoMasivoModal';
import { RecetaModal } from '../components/RecetaModal';
import { RecetasGlobalModal } from '../components/RecetasGlobalModal';
import { ModalMermasProductos } from '../modals/ModalMermasProductos';
import { useProductos } from '../hooks/useProductos';
import { 
  actualizarPreciosMasivo, 
  toggleStockVinculado, 
  getRecetaPorProducto, 
  type ActualizarPreciosPayload 
} from '../services/productoService';
import type { Producto } from '../types/Producto';
import { exportarProductosExcel, exportarProductosPDF } from '../utils/exportProductosUtils';
import { ModalStockCriticoList, type ItemStockCritico } from '../../insumos/modals/ModalStockCriticoList';

import { SuccesModal } from '../../../components/layouts/SuccesModal';
import { useTheme } from '../../../Context/ThemeContext';
import { showLoading, hideLoading } from '../../../config/loadingStore';
import { useIsMobile } from '../../../hook/useIsMobile';
import { confirmarAccion, mostrarError } from '../../../config/dialogStore';
import { SkeletonTabla } from '../../../components/common/SkeletonCarga';

import { normalizarTexto } from '../../../utils/formato';
import { MasAcciones } from '../../../components/common/MasAcciones';
import { coincideEstado } from '../../../utils/estado';
import { FiltroNivelStock, nivelDeStock, NOMBRE_NIVEL, type NivelStock } from '../../../components/common/FiltroNivelStock';
export const Productos: React.FC = () => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';
  const isMobile = useIsMobile();
  const titleColor = isDark ? '#ffffff' : '#0f172a';
  const textColor = isDark ? '#ffffff' : '#0f172a';
  const mainCardBg = isDark ? '#1d1d1d' : '#ffffff';
  const cardBorder = isDark ? '#27272a' : '#cbd5e1';
  const mutedText = isDark ? 'rgba(255,255,255,0.6)' : '#64748b';

  const { productos, guardar, cargar, cargando } = useProductos();
  
  const [showModal, setShowModal] = useState(false);
  const [showAumentoModal, setShowAumentoModal] = useState(false);
  const [showRecetaModal, setShowRecetaModal] = useState(false);
  const [showRecetasGlobalModal, setShowRecetasGlobalModal] = useState(false);
  const [showMermasModal, setShowMermasModal] = useState(false);
  const [showStockCriticoModal, setShowStockCriticoModal] = useState(false);
  
  const [productoEditando, setProductoEditando] = useState<Producto | null>(null);
  const [productoSeleccionadoReceta, setProductoSeleccionadoReceta] = useState<Producto | null>(null);
  
  const navigate = useNavigate();
  const location = useLocation();

  const [mostrarConfirmacion, setMostrarConfirmacion] = useState(false);
  const [guardandoEdicion, setGuardandoEdicion] = useState(false);
  const [mostrarExito, setMostrarExito] = useState(false);
  const [mensajeExito, setMensajeExito] = useState('');
  const [filtroNombre, setFiltroNombre] = useState('');
  const [filtroEstado, setFiltroEstado] = useState('Sin Filtro');
  const [filtroNivel, setFiltroNivel] = useState<NivelStock>('todos');
  const [showSinRecetaModal, setShowSinRecetaModal] = useState(false);
  const [productoSinReceta, setProductoSinReceta] = useState<Producto | null>(null);

  useEffect(() => {
    const state = location.state as { productoEditar?: Producto };
    if (state?.productoEditar && productos.length > 0) {
      const targetId = state.productoEditar.idProducto;
      const prodEncontrado = productos.find(
        (p) => p.idProducto === targetId
      ) || state.productoEditar;

      setProductoEditando(prodEncontrado);
      setShowModal(true);
      navigate(location.pathname, { replace: true, state: null });
    }
  }, [location.state, productos]);

  // Los productos no tienen stock mínimo propio: se usa la misma tolerancia (5) que el modal de Stock Crítico.
  const nivelProducto = (p: Producto) => nivelDeStock(Number(p.stock ?? 0), 5);
  const productosSinNivel = productos.filter((p: Producto) => {
    const cumpleNombre = normalizarTexto(p.nombreProducto).includes(normalizarTexto(filtroNombre));
    const cumpleEstado = filtroEstado === 'Sin Filtro' || coincideEstado(p.estado, filtroEstado);
    return cumpleNombre && cumpleEstado;
  });
  const productosFiltrados = productosSinNivel.filter((p) => filtroNivel === 'todos' || nivelProducto(p) === filtroNivel);
  const conteosNivel = productosSinNivel.reduce(
    (acc, p) => ({ ...acc, [nivelProducto(p)]: acc[nivelProducto(p)] + 1 }),
    { todos: productosSinNivel.length, ok: 0, proximo: 0, critico: 0, sin: 0 } as Record<NivelStock, number>
  );
  const nombreFiltro = filtroNivel === 'todos' ? undefined : NOMBRE_NIVEL[filtroNivel];

  const itemsStockCritico: ItemStockCritico[] = productos.map((p: any) => ({
    id: p.idProducto || p.id || p.nombreProducto,
    nombre: p.nombreProducto || p.nombre || 'Producto',
    stockActual: p.stockActual ?? p.stock ?? p.cantidad ?? 0,
    stockMinimoOTolerancia: p.stockMinimo ?? p.tolerancia ?? p.stockMinimoTolerado ?? 5,
    unidadMedida: p.unidadMedida || 'unid'
  }));

  const cantidadCriticos = itemsStockCritico.filter(
    (item) => item.stockActual <= item.stockMinimoOTolerancia + 5
  ).length;

  const handleAplicarAumentoMasivo = async (data: ActualizarPreciosPayload) => {
    showLoading('Aplicando cambios de precio...');
    try {
      await actualizarPreciosMasivo(data);
      await cargar();
      const accion = data.porcentaje >= 0 ? 'Aumento' : 'Descuento';
      setMensajeExito(`${accion} de ${Math.abs(data.porcentaje)}% aplicado a los productos seleccionados`);
      setMostrarExito(true);
    } finally {
      hideLoading();
    }
  };

  const handleToggleVinculo = async (producto: Producto) => {
    if (!producto.idProducto) return;
    if (!producto.stockVinculado) {
      try {
        const recetaData = await getRecetaPorProducto(producto.idProducto);
        if (!recetaData || recetaData.length === 0) {
          setProductoSinReceta(producto);
          setShowSinRecetaModal(true);
          return; 
        }
      } catch (err) {
        console.error("Error al verificar la receta del producto:", err);
      }
    }
    if (!(await confirmarAccion(producto.stockVinculado
      ? `¿Desvincular el stock de "${producto.nombreProducto}"? Su stock pasará a cargarse manualmente.`
      : `¿Vincular el stock de "${producto.nombreProducto}" a sus insumos? Su stock se calculará según la receta.`, { titulo: 'Vínculo de stock', textoConfirmar: 'Confirmar' }))) return;
    showLoading('Actualizando vínculo de stock...');
    try {
     const estabaVinculado = !!producto.stockVinculado;
     await toggleStockVinculado(producto.idProducto);
     await cargar();
     setMensajeExito(
       estabaVinculado
       ? 'Stock desvinculado de los insumos exitosamente'
       : 'Stock vinculado a los insumos exitosamente'
      );
     setMostrarExito(true);
     } catch (err: any) {
     mostrarError(err?.message || 'Error al cambiar el vínculo de stock del producto.');
    } finally {
      hideLoading();
    }};

  const handleRecetaGuardada = async () => {
  showLoading('Guardando receta...');
  try {
    setShowRecetaModal(false);
    setProductoSeleccionadoReceta(null);
    await cargar();
    setMensajeExito('Receta guardada exitosamente');
    setMostrarExito(true);
  } finally {
    hideLoading();
  }
  };

  return (
    <div className="container-fluid px-0 h-100 d-flex flex-column font-monospace" style={{ color: textColor }}>
      
      <div className="d-flex justify-content-center align-items-center mb-4">
        <h2 className="fw-bold fs-2 m-0 text-center font-monospace" style={{ color: titleColor }}>
          Gestión de Productos
        </h2>
      </div>
      
      <ProductosFiltros 
        filtroNombre={filtroNombre} 
        setFiltroNombre={setFiltroNombre}
        filtroEstado={filtroEstado} 
        setFiltroEstado={setFiltroEstado}
      />

      <FiltroNivelStock
        nivel={filtroNivel}
        setNivel={setFiltroNivel}
        conteos={conteosNivel}
        hayFilas={productosFiltrados.length > 0}
        isDark={theme === 'dark'}
        onExcel={() => exportarProductosExcel(productosFiltrados, nombreFiltro)}
        onPdf={() => exportarProductosPDF(productosFiltrados, undefined, undefined, nombreFiltro)}
      />

      <div 
        className="rounded-3 border mb-3 font-monospace" 
        style={{ 
          backgroundColor: mainCardBg, 
          borderColor: cardBorder,
          height: 'clamp(240px, calc(100vh - 340px), calc(65.3vh - 46px))', // deja lugar a los botones de nivel de stock y a los de abajo
          overflowY: 'auto',
          overflowX: 'auto', // si la tabla no entra (pantallas angostas), se desplaza en vez de cortar columnas
          display: 'block'
        }}
      >
        {cargando ? (
          <SkeletonTabla />
        ) : (
          <ProductoTabla
            productos={productosFiltrados}
            onEditar={(p) => {
              setProductoEditando(p);
              setShowModal(true);
            }}
            onConfigurarReceta={(p) => {
              setProductoSeleccionadoReceta(p);
              setShowRecetaModal(true);
            }}
            onToggleStockVinculado={handleToggleVinculo}
          />
        )}
      </div>

      <div className={`barra-acciones d-flex align-items-stretch mt-3 mb-4 font-monospace ${isMobile ? 'justify-content-stretch' : 'justify-content-between'}`}>
        {!isMobile && (
          <button 
            onClick={() => navigate('/dashboard')} 
            className="btn btn-secondary px-4 py-2 fw-semibold shadow-sm font-monospace d-inline-flex align-items-center justify-content-center" 
            style={{ color: '#ffffff' }}
          >
            Volver
          </button>
        )}

        <div className={`d-flex flex-wrap gap-2 ${isMobile ? 'w-100' : ''}`}>
          <button 
            type="button"
            className={`btn btn-outline-warning fw-bold d-flex align-items-center justify-content-center px-3 py-2 shadow-sm position-relative ${isMobile ? 'flex-fill text-nowrap' : ''}`}
            style={{ '--bs-btn-hover-color': '#ffffff', '--bs-btn-active-color': '#ffffff' } as React.CSSProperties}
            onClick={() => setShowStockCriticoModal(true)}
            title="Ver insumos con stock al límite o crítico"
          >
            <i className="bi bi-exclamation-triangle-fill fs-6 me-2"></i>
            Stock Crítico
            {cantidadCriticos > 0 && (
              <span className="badge bg-danger rounded-pill ms-2">
                {cantidadCriticos}
              </span>
            )}
          </button>

          <MasAcciones acciones={[
            { texto: 'Mermas', icono: 'bi-trash3', onClick: () => setShowMermasModal(true), estilo: { padding: '0.7rem clamp(0.75rem, 1.1vw, 1.4rem)', fontSize: '1rem', color: '#ffffff', backgroundColor: '#eab308', borderColor: '#eab308' } },
            { texto: 'Modificar Varios Precios', icono: 'bi-percent', onClick: () => setShowAumentoModal(true), estilo: { padding: '0.7rem clamp(0.75rem, 1.1vw, 1.4rem)', fontSize: '1rem', color: '#ffffff', backgroundColor: '#c27a0d', borderColor: '#c27a0d' } },
            { texto: 'Ver Productos con Receta', icono: 'bi-journal-text', onClick: () => setShowRecetasGlobalModal(true), estilo: { padding: '0.7rem clamp(0.75rem, 1.1vw, 1.4rem)', fontSize: '1rem', color: '#ffffff', backgroundColor: '#6f42c1', borderColor: '#6f42c1' } },
          ]} />

          <button 
            className={`btn btn-success px-4 py-2 fw-semibold shadow-sm d-inline-flex align-items-center justify-content-center ${isMobile ? 'flex-fill text-nowrap' : ''}`} 
            style={{ color: '#ffffff' }} 
            onClick={() => { setProductoEditando(null); setShowModal(true); }}
          >
            Registrar Nuevo Producto
          </button>
        </div>
      </div>

      <ModalStockCriticoList
        show={showStockCriticoModal}
        titulo="Stock Crítico de Productos"
        items={itemsStockCritico}
        onClose={() => setShowStockCriticoModal(false)}
      />

      <ProductoRegistroModal 
        show={showModal}
        producto={productoEditando}
        onClose={() => setShowModal(false)}
        onGuardar={async (data) => {
          if (productoEditando) {
            setProductoEditando(data);
            setMostrarConfirmacion(true);
          } else {
            if (!(await confirmarAccion(`¿Registrar el producto "${(data as any).nombreProducto ?? ''}"?`, { titulo: 'Nuevo producto', textoConfirmar: 'Registrar' }))) return;
            showLoading('Guardando producto...');
            try {
              await guardar(data);
              setShowModal(false);
              setMensajeExito('Producto Guardado Exitosamente');
              setMostrarExito(true);
            } catch (err: any) {
              mostrarError(err?.message || 'No se pudo registrar el producto.');
            } finally {
              hideLoading();
            }
          }
        }}
      />

      <AumentoMasivoModal
        show={showAumentoModal}
        productos={productos}
        onClose={() => setShowAumentoModal(false)}
        onConfirmar={handleAplicarAumentoMasivo}
      />

      {showRecetaModal && productoSeleccionadoReceta && (
        <RecetaModal
          show={showRecetaModal}
          producto={productoSeleccionadoReceta}
          onClose={() => {
            setShowRecetaModal(false);
            setProductoSeleccionadoReceta(null);
            cargar();
          }}
          onGuardado={handleRecetaGuardada}
        />
      )}

      {showRecetasGlobalModal && (
        <RecetasGlobalModal
          show={showRecetasGlobalModal}
          productos={productos}
          onClose={() => setShowRecetasGlobalModal(false)}
          onEditarReceta={(p) => {
            setShowRecetasGlobalModal(false);
            setProductoSeleccionadoReceta(p);
            setShowRecetaModal(true);
          }}
        />
      )}

      {showSinRecetaModal && (
        <div className="modal d-block" style={{ backgroundColor: 'rgba(0,0,0,0.85)', zIndex: 1060 }}>
          <div className="modal-dialog modal-dialog-centered">
            <div 
              className="modal-content p-4 text-center shadow-lg font-monospace" 
              style={{ 
                border: '2px solid #ef4444', 
                backgroundColor: isDark ? '#1a1a1c' : '#ffffff', 
                color: isDark ? '#ffffff' : '#0f172a', 
                borderRadius: '12px' 
              }}
            >
              <i className="bi bi-exclamation-triangle-fill fs-1 text-danger mb-2"></i>
              <h5 className="fw-bold text-danger">No se puede vincular el stock</h5>
              <p className="small my-3" style={{ color: mutedText }}>
                El producto <strong className="text-warning">"{productoSinReceta?.nombreProducto}"</strong> no tiene asignada ninguna receta ni insumos registrados. Configura su receta antes de vincular el stock.
              </p>
              
              <div className="d-flex justify-content-center gap-2 mt-2">
                <button 
                  className="btn btn-secondary btn-sm px-4 fw-semibold" 
                  onClick={() => {
                    setShowSinRecetaModal(false);
                    setProductoSinReceta(null);
                  }}
                >
                  Cerrar
                </button>
                
                <button 
                  className="btn btn-warning btn-sm px-4 fw-bold" 
                  style={{ color: '#ffffff' }}
                  onClick={() => {
                    const prod = productoSinReceta;
                    setShowSinRecetaModal(false);
                    setProductoSinReceta(null);
                    if (prod) {
                      setProductoSeleccionadoReceta(prod);
                      setShowRecetaModal(true);
                    }
                  }}
                >
                  Configurar Receta
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      <ModalMermasProductos
        show={showMermasModal}
        productos={productos}
        onClose={() => setShowMermasModal(false)}
        onExito={async () => {
          await cargar();
          setShowMermasModal(false);
          setMensajeExito('Merma registrada con éxito');
          setMostrarExito(true);
        }}
      />

      {mostrarConfirmacion && (
        <div className="modal d-block" style={{ backgroundColor: 'rgba(0,0,0,0.7)', zIndex: 1060 }}>
          <div className="modal-dialog modal-sm modal-dialog-centered">
            <div className="modal-content p-4 text-center shadow-lg" style={{ border: `2px solid ${isDark ? '#8e45e0' : '#a855f7'}`, backgroundColor: isDark ? '#1a1a1c' : '#ffffff', color: isDark ? '#ffffff' : '#0f172a', borderRadius: '12px' }}>
              <i className="bi bi-shield-lock-fill fs-1 mb-2" style={{ color: '#8e45e0' }}></i>
              <h5 className="fw-bold">¿Confirmar Modificaciones?</h5>
              <p className="small m-0" style={{ color: mutedText }}>Se sobreescribirán los datos del producto.</p>
              
              <div className="d-flex justify-content-center gap-2 mt-4">
                <button className="btn btn-secondary btn-sm px-3 fw-semibold" disabled={guardandoEdicion} onClick={() => setMostrarConfirmacion(false)}>Volver</button>
                <button
                  className="btn btn-success btn-sm px-3 fw-semibold text-white"
                  disabled={guardandoEdicion}
                  onClick={async () => {
                    if (guardandoEdicion || !productoEditando) return;
                    setGuardandoEdicion(true);
                    showLoading('Guardando cambios...');
                    try {
                      await guardar(productoEditando);
                      setMostrarConfirmacion(false);
                      setShowModal(false);
                      setMensajeExito('Modificación hecha exitosamente');
                      setMostrarExito(true);
                    } catch (err: any) {
                      mostrarError(err?.message || 'Error al modificar el producto.');
                    } finally {
                      setGuardandoEdicion(false);
                      hideLoading();
                    }
                  }}
                >
                  {guardandoEdicion ? 'Guardando...' : 'Confirmar'}
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {mostrarExito && (
        <SuccesModal 
          show={mostrarExito} 
          onClose={() => setMostrarExito(false)} 
          message={mensajeExito} 
        />
      )}
    </div>
  );
};