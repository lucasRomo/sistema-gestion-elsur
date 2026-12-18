import React from 'react';
import { useTheme } from '../../../Context/ThemeContext';
import { useRepositorioDigital } from '../hooks/useRepositorioDigital';
import { FiltrosRepositorio } from '../components/FiltrosRepositorio';
import { TablaDocumentos } from '../components/TablaDocumentos';
import { DetalleDocumento } from '../components/DetalleDocumento';
import { ModalAgregarDocumento } from '../modals/ModalAgregarDocumento';
import { ModalCrearInstitucion } from '../modals/ModalCrearInstitucion';
import { ModalCrearArea } from '../modals/ModalCrearArea';
import { ModalPrevisualizar } from '../modals/ModalPrevisualizar';
import { SuccesModal } from '../../../components/layouts/SuccesModal';
import { RecetaModal } from '../../productos/components/RecetaModal';
import { mostrarAviso } from '../../../config/dialogStore';

export const RepositorioDigitalView: React.FC = () => {
  const { theme } = useTheme();
  const isDarkMode = theme === 'dark';

  const pageBg = isDarkMode ? '#1b1b1b' : '#e5e7eb';
  const cardBg = isDarkMode ? '#1b1b1b' : '#ffffff';
  const textColor = isDarkMode ? 'text-white' : 'text-dark';
  const cardBorder = isDarkMode ? '#3f3f46' : '#dee2e6';
  const inputBg = isDarkMode ? '#1b1b1b' : '#ffffff';

  const {
    documentosFiltrados,
    areas,
    instituciones,
    cargando,
    busqueda,
    setBusqueda,
    filtroMateria,
    setFiltroMateria,
    filtroInstitucion,
    setFiltroInstitucion,
    documentoSeleccionado,
    setDocumentoSeleccionado,
    modalAgregar,
    setModalAgregar,
    modalPrevisualizar,
    setModalPrevisualizar,
    modalNuevaInst,
    setModalNuevaInst,
    modalNuevaArea,
    setModalNuevaArea,
    guardando,
    nombreInstNueva,
    setNombreInstNueva,
    tipoInstNueva,
    setTipoInstNueva,
    nombreAreaNueva,
    setNombreAreaNueva,
    idInstParaArea,
    setIdInstParaArea,
    cerrarModalNuevaInst,
    cerrarModalNuevaArea,
    solicitarEliminar,
    confirmarEliminar,
    mostrarConfirmarEliminar,
    setMostrarConfirmarEliminar,
    mostrarExitoEliminar,
    setMostrarExitoEliminar,
    handleGuardarNuevo,
    handleCrearInstitucionRapida,
    handleCrearAreaRapida,
    showRecetaModal,
    productoParaReceta,
    handleAbrirReceta,
    handleCerrarReceta,
  } = useRepositorioDigital();

  const getIconoArchivo = (tipo: string) => {
    const ext = tipo?.toUpperCase();
    if (ext === 'PDF') return <i className="bi bi-file-earmark-pdf-fill text-danger fs-3"></i>;
    if (ext === 'DOCX' || ext === 'DOC') return <i className="bi bi-file-earmark-word-fill text-primary fs-3"></i>;
    if (ext === 'JPG' || ext === 'PNG' || ext === 'JPEG') return <i className="bi bi-file-earmark-image-fill text-warning fs-3"></i>;
    return <i className="bi bi-file-earmark-text-fill text-secondary fs-3"></i>;
  };

  return (
    <div 
      className={`container-fluid p-3 font-monospace ${textColor} d-flex flex-column`} 
      style={{ backgroundColor: pageBg, height: '100vh', overflow: 'hidden' }}
    >
      <div className="d-flex justify-content-between align-items-center mb-2">
        <h2 className="fw-bold mb-0">Repositorio Digital</h2>
      </div>

      <div className="row g-3 flex-grow-1 overflow-hidden" style={{ minHeight: 0 }}>
        {/* La lista ocupa todo el alto disponible (antes la tabla se cortaba en 420 px y quedaba
            mucho espacio vacío debajo, al lado de la vista previa). */}
        <div className="col-lg-7 d-flex flex-column" style={{ minHeight: 0, maxHeight: '100%' }}>
  <div
    className="card p-3 rounded-3 d-flex flex-column overflow-hidden flex-grow-1"
    style={{
      backgroundColor: cardBg,
      borderColor: cardBorder,
      color: 'inherit',
      minHeight: 0,
      maxHeight: 'calc(100vh - 140px)',
    }}
  >
            <FiltrosRepositorio
              busqueda={busqueda}
              setBusqueda={setBusqueda}
              filtroMateria={filtroMateria}
              setFiltroMateria={setFiltroMateria}
              filtroInstitucion={filtroInstitucion}
              setFiltroInstitucion={setFiltroInstitucion}
              areas={areas}
              instituciones={instituciones}
              onAgregarDocumento={() => setModalAgregar(true)}
              textColor={textColor}
              inputBg={inputBg}
              cardBorder={cardBorder}
            />
            <div className="flex-grow-1 d-flex flex-column" style={{ minHeight: 0 }}>
              <TablaDocumentos
                documentos={documentosFiltrados}
                cargando={cargando}
                documentoSeleccionado={documentoSeleccionado}
                onSelectDocumento={setDocumentoSeleccionado}
                onEliminar={solicitarEliminar}
                onAbrirReceta={handleAbrirReceta}
                getIconoArchivo={getIconoArchivo}
                isDarkMode={isDarkMode}
                cardBg={cardBg}
                cardBorder={cardBorder}
              />
            </div>
          </div>
        </div>

        <div className="col-lg-5" style={{ alignSelf: 'flex-start' }}>
          <DetalleDocumento
            documento={documentoSeleccionado}
            getIconoArchivo={getIconoArchivo}
            onPrevisualizar={() => setModalPrevisualizar(true)}
            isDarkMode={isDarkMode}
            cardBg={cardBg}
            cardBorder={cardBorder}
          />
        </div>
      </div>

      <ModalAgregarDocumento 
        show={modalAgregar}
        areas={areas}
        guardando={guardando}
        onClose={() => setModalAgregar(false)}
        onGuardar={handleGuardarNuevo}
        onAbrirNuevaArea={() => setModalNuevaArea(true)}
        onAbrirNuevaInst={() => setModalNuevaInst(true)}
      />

      <ModalCrearInstitucion
        show={modalNuevaInst}
        onClose={cerrarModalNuevaInst}
        onSubmit={handleCrearInstitucionRapida}
        instituciones={instituciones}
        nombre={nombreInstNueva}
        setNombre={setNombreInstNueva}
        tipo={tipoInstNueva}
        setTipo={setTipoInstNueva}
        textColor={textColor}
        cardBg={cardBg}
        inputBg={inputBg}
        cardBorder={cardBorder}
        isDarkMode={isDarkMode}
      />

      <ModalCrearArea
        show={modalNuevaArea}
        onClose={cerrarModalNuevaArea}
        onSubmit={handleCrearAreaRapida}
        instituciones={instituciones}
        areas={areas}
        idInst={idInstParaArea}
        setIdInst={setIdInstParaArea}
        nombre={nombreAreaNueva}
        setNombre={setNombreAreaNueva}
        textColor={textColor}
        cardBg={cardBg}
        inputBg={inputBg}
        cardBorder={cardBorder}
        isDarkMode={isDarkMode}
      />

      <ModalPrevisualizar
        show={modalPrevisualizar}
        documento={documentoSeleccionado}
        onClose={() => setModalPrevisualizar(false)}
        textColor={textColor}
        cardBg={cardBg}
        isDarkMode={isDarkMode}
      />

      {showRecetaModal && productoParaReceta && (
        <RecetaModal
          show={showRecetaModal}
          producto={productoParaReceta}
          onClose={handleCerrarReceta}
          onGuardado={() => {
            handleCerrarReceta();
            mostrarAviso(`La receta de "${productoParaReceta?.nombreProducto ?? 'el producto'}" se guardó correctamente.`, { tipo: 'exito', titulo: '¡Receta guardada!' });
          }}
        />
      )}

      {mostrarConfirmarEliminar && (
        <div className="modal d-block" style={{ backgroundColor: 'rgba(0,0,0,0.85)', zIndex: 1080 }}>
          <div className="modal-dialog modal-dialog-centered modal-sm">
            <div className="modal-content shadow-lg font-monospace text-white p-3" style={{ backgroundColor: '#18181b', border: '1px solid #dc3545', borderRadius: '12px' }}>
              <div className="modal-body text-center py-3">
                <div className="d-flex justify-content-center mb-3">
                  <div className="rounded-circle d-flex align-items-center justify-content-center" style={{ width: '60px', height: '60px', border: '2px solid #dc3545' }}>
                    <i className="bi bi-trash-fill text-danger" style={{ fontSize: '1.8rem' }}></i>
                  </div>
                </div>
                <h6 className="fw-bold my-2 text-white">¿Deseas eliminar este archivo del repositorio?</h6>
                <div className="d-flex justify-content-center gap-2 mt-4">
                  <button type="button" className="btn btn-secondary btn-sm px-3 fw-semibold" onClick={() => setMostrarConfirmarEliminar(false)}>
                    Volver
                  </button>
                  <button type="button" className="btn btn-sm btn-danger text-white px-3 fw-bold" onClick={confirmarEliminar}>
                    Eliminar
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      <SuccesModal
        show={mostrarExitoEliminar}
        title="¡Archivo Eliminado!"
        message="El documento ha sido borrado del repositorio digital con éxito."
        onClose={() => setMostrarExitoEliminar(false)}
      />
    </div>
  );
};