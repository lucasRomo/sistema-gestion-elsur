import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { SidebarLayout } from '../../../components/layouts/SidebarLayout';
import { UsuarioEditModal } from '../components/UsuarioEditModal';
import { VerPasswordModal } from '../components/VerPasswordModal';
import { useUsuarios } from '../hooks/useUsuarios';
import { UbicacionViewModal } from '../../../components/modals/UbicacionViewModal';
import { SuccesModal } from '../../../components/layouts/SuccesModal';
import { UsuariosFiltros } from '../components/UsuariosFiltros';
import { RegisterView } from '../../primermenu/view/RegisterView';
import { useTheme } from '../../../Context/ThemeContext';
import { mostrarError } from '../../../config/dialogStore';
import { SkeletonFilasTabla } from '../../../components/common/SkeletonCarga';
import { ThOrdenable } from '../../../components/common/ThOrdenable';
import { useOrdenTabla } from '../../../hook/useOrdenTabla';
import { formatearMonto, normalizarTexto } from '../../../utils/formato';
import { coincideEstado } from '../../../utils/estado';

export const GestionUsuariosView: React.FC = () => {
  const { theme } = useTheme();
  const isDark = theme === 'dark';
  const titleColor = isDark ? '#ffffff' : '#0f172a';
  const tableContainerBg = isDark ? '#1d1d1d' : '#ffffff';
  const tableText = isDark ? '#ffffff' : '#0f172a';
  const tableContainerBorder = isDark ? '#2d2d30' : '#e2e8f0';
  const tableHeaderBorder = isDark ? '#3f3f46' : '#cbd5e1';
  const tableRowBorder = isDark ? '#2d2d30' : '#e2e8f0';
  const hoverRowBg = isDark ? 'rgba(255, 255, 255, 0.03)' : '#f8fafc';
  const emptyTextColor = isDark ? 'text-white-50' : 'text-muted';
  const theadBg = isDark ? '#1d1d1d' : '#f6f9fc';
  const theadText = isDark ? '#ffffff' : '#334155';

  const { usuarios, guardar, cargar, cargando } = useUsuarios();
  const [filtroTexto, setFiltroTexto] = useState('');
  const [filtroEstado, setFiltroEstado] = useState('Sin Filtro');
  const [usuarioAEditar, setUsuarioAEditar] = useState<any | null>(null);
  const [usuarioConUbicacion, setUsuarioConUbicacion] = useState<any | null>(null);
  const [usuarioAVerPassword, setUsuarioAVerPassword] = useState<any | null>(null);

  const usuarioLogueadoRaw = localStorage.getItem('usuario_logueado');
  const esAdmin = (() => {
    try {
      const u = usuarioLogueadoRaw ? JSON.parse(usuarioLogueadoRaw) : null;
      return (u?.rol?.nombreRol || '').toUpperCase() === 'ADMIN';
    } catch {
      return false;
    }
  })();
  const [mostrarExito, setMostrarExito] = useState(false);
  const [mensajeExito, setMensajeExito] = useState('');
  const [vistaActual, setVistaActual] = useState<'gestion' | 'registro'>('gestion');
  const navigate = useNavigate();

  const estadoMostrar = (u: any) => u.estado || 'Activo';

  const usuariosFiltrados = usuarios.filter(u => {
    const busqueda = normalizarTexto(filtroTexto);

    const coincideTexto = normalizarTexto(u.nombreUsuario).includes(busqueda) ||
                          normalizarTexto(u.persona?.nombre).includes(busqueda) ||
                          normalizarTexto(u.persona?.apellido).includes(busqueda);

    const pasaEstado = filtroEstado === 'Sin Filtro' || coincideEstado(estadoMostrar(u), filtroEstado);
    return coincideTexto && pasaEstado;
  });
  const { ordenados: usuariosOrdenados, orden, alternar } = useOrdenTabla(usuariosFiltrados, {
    id: (u) => u.idUsuario ?? 0,
    usuario: (u) => u.nombreUsuario,
    nombre: (u) => u.persona?.nombre,
    apellido: (u) => u.persona?.apellido,
    documento: (u) => u.persona?.numeroDocumento,
    cargo: (u) => u.cargo,
    salario: (u) => Number(u.salario || 0),
    estado: (u) => estadoMostrar(u),
  }, { clave: 'id', direccion: 'asc' });
  // Los salarios no quedan a la vista de cualquiera que pase frente a la pantalla.
  const [salariosVisibles, setSalariosVisibles] = useState(false);

  return (
    <SidebarLayout activeItem="Gestión de Usuarios">
      {vistaActual === 'gestion' ? (
        <div className="container-fluid px-0 h-100 d-flex flex-column font-monospace">
          
          <div className="d-flex justify-content-center align-items-center mb-4 position-relative">
            <h1 
              className="fw-bold m-0 text-center font-monospace" 
              style={{ fontSize: '2.25rem', color: titleColor }}
            >
              Gestión de Usuarios
            </h1>
          </div>

          <UsuariosFiltros 
            filtroTexto={filtroTexto}
            setFiltroTexto={setFiltroTexto}
            filtroEstado={filtroEstado}
            setFiltroEstado={setFiltroEstado}
          />

          <div 
            className="table-responsive rounded-3 border mb-3 font-monospace" 
            style={{ 
              backgroundColor: tableContainerBg, 
              borderColor: tableContainerBorder,
              height: '64.8vh',
              overflowY: 'auto',
              display: 'block'
            }}
          >
            <table 
              className="table-hover m-0 align-middle w-100" 
              style={{ borderCollapse: 'collapse', color: tableText, backgroundColor: tableContainerBg }}
            >
              <thead style={{ position: 'sticky', top: 0, backgroundColor: theadBg, zIndex: 1, color: theadText }}>
                <tr style={{ backgroundColor: theadBg, borderBottom: `2px solid ${tableHeaderBorder}`, color: theadText, fontSize: '0.85rem', textTransform: 'uppercase' }}>
                  <ThOrdenable clave="id" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-center">ID</ThOrdenable>
                  <ThOrdenable clave="usuario" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-start">Usuario</ThOrdenable>
                  <th className="py-3 px-3 text-start">Contraseña</th>
                  <ThOrdenable clave="nombre" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-start">Nombre</ThOrdenable>
                  <ThOrdenable clave="apellido" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-start">Apellido</ThOrdenable>
                  <ThOrdenable clave="documento" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-start">Documento</ThOrdenable>
                  <ThOrdenable clave="cargo" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-start">Cargo</ThOrdenable>
                  <th className="py-3 px-3 text-end" style={{ whiteSpace: 'nowrap' }}>
                    <span style={{ cursor: 'pointer' }} onClick={() => alternar('salario')} title="Ordenar por salario">Salario</span>
                    <button
                      type="button"
                      className="btn btn-sm p-0 ms-2 border-0"
                      style={{ color: 'inherit', lineHeight: 1 }}
                      onClick={() => setSalariosVisibles(v => !v)}
                      title={salariosVisibles ? 'Ocultar salarios' : 'Mostrar salarios'}
                      aria-label={salariosVisibles ? 'Ocultar salarios' : 'Mostrar salarios'}
                    >
                      <i className={`bi ${salariosVisibles ? 'bi-eye-slash' : 'bi-eye'}`}></i>
                    </button>
                  </th>
                  <ThOrdenable clave="estado" orden={orden} onOrdenar={alternar} className="py-3 px-3 text-center">Estado</ThOrdenable>
                  <th className="py-3 px-3 text-center">Opciones</th>
                </tr>
              </thead>
              <tbody style={{ fontSize: '0.9rem' }}>
                {cargando ? (
                  <SkeletonFilasTabla columnas={10} />
                ) : usuariosOrdenados && usuariosOrdenados.length > 0 ? (
                  usuariosOrdenados.map((u, index) => (
                    <tr 
                      key={u.idUsuario} 
                      style={{ borderBottom: index === usuariosOrdenados.length - 1 ? 'none' : `1px solid ${tableRowBorder}` }}
                      onMouseEnter={(e) => e.currentTarget.style.backgroundColor = hoverRowBg} 
                      onMouseLeave={(e) => e.currentTarget.style.backgroundColor = 'transparent'}
                    >
                      <td className="py-3 px-3 text-center text-info-custom fw-bold">#{u.idUsuario}</td>
                      <td className="py-3 px-3 fw-bold" style={{ color: tableText }}>{u.nombreUsuario}</td>
                      <td className="py-3 px-3" style={{ color: tableText }}>
                        {esAdmin ? (
                          <button
                            className="btn btn-outline-secondary btn-sm d-inline-flex align-items-center gap-1"
                            onClick={() => setUsuarioAVerPassword(u)}
                            title="Ver o restablecer contraseña"
                          >
                            <i className="bi bi-eye"></i> Ver / Restablecer
                          </button>
                        ) : (
                          <span style={{ color: isDark ? '#71717a' : '#94a3b8' }}>••••••</span>
                        )}
                      </td>
                      <td className="py-3 px-3" style={{ color: tableText }}>{u.persona?.nombre || '-'}</td>
                      <td className="py-3 px-3" style={{ color: tableText }}>{u.persona?.apellido || '-'}</td>
                      <td className="py-3 px-3" style={{ color: tableText }}>{u.persona?.numeroDocumento || '-'}</td>
                      <td className="py-3 px-3" style={{ color: tableText }}>{u.cargo || '-'}</td>
                      <td className="py-3 px-3 text-end fw-semibold" style={{ color: tableText }}>
                        {salariosVisibles ? `$${formatearMonto(u.salario)}` : '$ ••••••'}
                      </td>
                      <td className="py-3 px-3 text-center">
                        <span
                          className={`badge rounded-pill px-3 py-2 font-monospace ${
                            estadoMostrar(u) === 'Activo'
                              ? 'bg-success bg-opacity-75'
                              : estadoMostrar(u) === 'Pendiente'
                              ? 'bg-warning bg-opacity-75'
                              : 'bg-danger bg-opacity-75'
                          }`}
                          style={{
                            fontSize: '0.8rem',
                            color: '#ffffff'
                          }}
                        >
                          {estadoMostrar(u)}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-center">
                        <div className="d-flex justify-content-center gap-2">
                          <button 
                            className="btn btn-outline-info btn-sm d-flex align-items-center justify-content-center rounded-2" 
                            style={{ width: '34px', height: '34px' }}
                            onClick={() => setUsuarioAEditar(u)}
                            title="Editar Usuario"
                          >
                            <i className="bi bi-pencil-square"></i>
                          </button>
                          <button 
                            className="btn btn-outline-warning btn-sm d-flex align-items-center justify-content-center rounded-2" 
                            style={{ width: '34px', height: '34px' }}
                            onClick={() => setUsuarioConUbicacion(u)}
                            title="Ver Ubicación"
                          >
                            <i className="bi bi-house-door"></i>
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))
                ) : (
                  <tr>
                    <td colSpan={10} className={`text-center py-5 border-0 ${emptyTextColor}`}>
                      <i className="bi display-5 d-block mb-2 opacity-50"></i>
                      <span>No se encontraron usuarios registrados o no coinciden con la búsqueda.</span>
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>

          <div className="barra-acciones d-flex align-items-center justify-content-between mt-3 mb-4 font-monospace">
            <button 
              onClick={() => navigate('/dashboard')} 
              className="btn btn-secondary fw-bold shadow-sm font-monospace d-inline-flex align-items-center justify-content-center"
              style={{
                color: '#ffffff',
                padding: '0.7rem clamp(0.75rem, 1.1vw, 1.4rem)',
                fontSize: '1rem',
                minWidth: '5.5rem'
              }}
            >
              Volver
            </button>

            <button 
              onClick={() => setVistaActual('registro')} 
              className="btn btn-success fw-bold shadow-sm d-inline-flex align-items-center justify-content-center"
              style={{
                color: '#ffffff',
                padding: '0.7rem clamp(0.75rem, 1.1vw, 1.4rem)',
                fontSize: '1rem',
                minWidth: '5.5rem'
              }}
            >
              Crear Nuevo Usuario
            </button>
          </div>
        </div>
      ) : (
        <div className="transparente-registro" style={{ minHeight: '80vh' }}>
          <RegisterView 
            onVolver={() => {
              setVistaActual('gestion'); 
              cargar();                  
            }}
          />
        </div>
      )}

      {usuarioAEditar && (
        <UsuarioEditModal 
          usuario={usuarioAEditar} 
          onCerrar={() => setUsuarioAEditar(null)} 
          onConfirmar={async (u) => { 
            try {
              const usuarioFormateado = {
                ...u,
                salario: u.salario ? Number(u.salario) : 0, 
                estado: u.estado || 'Activo'                
              };
              
              await guardar(usuarioFormateado); 
              setUsuarioAEditar(null); 
              cargar();
              setMensajeExito(u.idUsuario ? 'Usuario modificado correctamente' : 'Usuario creado correctamente');
              setMostrarExito(true); 
            } catch (error: any) {
              mostrarError(error?.message || "Error al guardar el usuario. Verificá los datos ingresados.");
              console.error(error);
            }
          }} 
        />
      )}

      {usuarioConUbicacion && (
        <UbicacionViewModal 
          cliente={usuarioConUbicacion} 
          onCerrar={() => setUsuarioConUbicacion(null)}
          onConfirmar={async (usuarioActualizado) => {
            try {
              await guardar(usuarioActualizado);
              setUsuarioConUbicacion(null);
              cargar(); 
              setMensajeExito('Usuario modificado correctamente');
              setMostrarExito(true);
            } catch (error: any) {
              mostrarError(error?.message || "Error al actualizar la ubicación en el servidor.");
              console.error(error);
            }
          }}
        />
      )}
      
      {usuarioAVerPassword && (
        <VerPasswordModal
          usuario={usuarioAVerPassword}
          onCerrar={() => setUsuarioAVerPassword(null)}
        />
      )}

      {mostrarExito && (
        <SuccesModal 
          show={mostrarExito} 
          onClose={() => setMostrarExito(false)} 
          message={mensajeExito} 
        />
      )}

    </SidebarLayout>
  );
};