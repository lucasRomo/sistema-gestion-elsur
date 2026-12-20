package com.elsur.sistema_gestion.services.impl;

import com.elsur.sistema_gestion.exceptions.RecursoNoEncontradoException;
import com.elsur.sistema_gestion.exceptions.SolicitudInvalidaException;
import com.elsur.sistema_gestion.models.*;
import com.elsur.sistema_gestion.repositories.*;
import com.elsur.sistema_gestion.services.IncidenciaService;
import com.elsur.sistema_gestion.services.MovimientoCajaService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;
import java.util.Base64;

@Service
public class IncidenciaServiceImpl implements IncidenciaService {

    @Autowired
    private IncidenciaRepository incidenciaRepository;

    @Autowired
    private MaquinaRepository maquinaRepository;

    @Autowired
    private EmpleadoRepository empleadoRepository;

    @Autowired
    private UsuarioRepository usuarioRepository;

    @Autowired
    private TurnoRepository turnoRepository;

    @Autowired
    private MovimientoCajaRepository movimientoCajaRepository;

    @Autowired
    private MovimientoCajaService movimientoCajaService;

    @Autowired(required = false)
    private com.elsur.sistema_gestion.services.SupabaseStorageService supabaseStorageService;

    @Override
    @Transactional
    public Incidencia registrarFalla(Integer idMaquina, String descripcion, String prioridad, Integer idEmpleadoReporta) {

        Maquina maquina = maquinaRepository.findById(idMaquina)
                .orElseThrow(() -> new RecursoNoEncontradoException("No se encontró la máquina con id: " + idMaquina));

        maquina.setEstado("FUERA DE SERVICIO");
        maquina.setActivo(false);
        maquinaRepository.save(maquina);

        Incidencia incidencia = new Incidencia();
        incidencia.setMaquina(maquina);
        incidencia.setDescripcion(descripcion);
        incidencia.setPrioridad(prioridad != null ? prioridad : "MEDIA");
        incidencia.setEstadoIncidencia("PENDIENTE");
        incidencia.setFechaReporte(LocalDateTime.now());

        if (idEmpleadoReporta != null) {
            Empleado emp = empleadoRepository.findById(idEmpleadoReporta).orElse(null);
            incidencia.setEmpleadoReporta(emp);
        }

        return incidenciaRepository.save(incidencia);
    }

    @Override
    @Transactional
    public Incidencia ponerEnMantenimiento(Integer idIncidencia, String notaMantenimiento, Integer idEmpleadoMantenimiento) {
        if (notaMantenimiento == null || notaMantenimiento.trim().isEmpty()) {
            throw new SolicitudInvalidaException("Debe indicar la nota de mantenimiento.");
        }

        Incidencia incidencia = incidenciaRepository.findById(idIncidencia)
                .orElseThrow(() -> new RecursoNoEncontradoException("No se encontró la incidencia con id: " + idIncidencia));

        incidencia.setNotaMantenimiento(notaMantenimiento);
        incidencia.setFechaMantenimiento(LocalDateTime.now());
        incidencia.setEstadoIncidencia("MANTENIMIENTO");

        if (idEmpleadoMantenimiento != null) {
            Empleado emp = empleadoRepository.findById(idEmpleadoMantenimiento).orElse(null);
            incidencia.setEmpleadoMantenimiento(emp);
        }

        Maquina maquina = incidencia.getMaquina();
        maquina.setEstado("MANTENIMIENTO");
        maquina.setActivo(false);
        maquinaRepository.save(maquina);

        return incidenciaRepository.save(incidencia);
    }

    @Override
    @Transactional
    public Incidencia resolverIncidencia(Integer idIncidencia, String resolucion, Integer idEmpleadoResuelve) {
        if (resolucion == null || resolucion.trim().isEmpty()) {
            throw new SolicitudInvalidaException("Debe indicar el detalle de la resolución.");
        }

        Incidencia incidencia = incidenciaRepository.findById(idIncidencia)
                .orElseThrow(() -> new RecursoNoEncontradoException("No se encontró la incidencia con id: " + idIncidencia));

        incidencia.setResolucion(resolucion);
        incidencia.setFechaResolucion(LocalDateTime.now());
        incidencia.setEstadoIncidencia("RESUELTA");

        if (idEmpleadoResuelve != null) {
            Empleado emp = empleadoRepository.findById(idEmpleadoResuelve).orElse(null);
            incidencia.setEmpleadoResuelve(emp);
        }

        Maquina maquina = incidencia.getMaquina();
        List<Incidencia> pendientes = incidenciaRepository
                .findByMaquinaIdMaquinaAndEstadoIncidencia(maquina.getIdMaquina(), "PENDIENTE");

        if (pendientes.size() <= 1) {
            maquina.setEstado("OPERATIVA");
            maquina.setActivo(true);
            maquinaRepository.save(maquina);
        }

        return incidenciaRepository.save(incidencia);
    }

    @Override
    @Transactional
    public MovimientoCaja registrarPagoMantenimiento(
            Integer idIncidencia,
            BigDecimal monto,
            String metodoPago,
            String descripcion,
            Integer idUsuario,
            boolean forzarSaldoInsuficiente,
            MultipartFile comprobante) {

        Incidencia incidencia = incidenciaRepository.findById(idIncidencia)
                .orElseThrow(() -> new RecursoNoEncontradoException("No se encontró la incidencia con id: " + idIncidencia));

        if (monto == null || monto.compareTo(BigDecimal.ZERO) <= 0) {
            throw new SolicitudInvalidaException("El monto del pago debe ser mayor a 0.");
        }
        if (idUsuario == null) {
            throw new SolicitudInvalidaException("Debe indicar el usuario que registra el pago.");
        }

        Turno turnoActivo = turnoRepository.findTopByEstadoOrderByFechaAperturaDesc(EstadoTurno.ABIERTO)
                .orElseThrow(() -> new IllegalStateException("CAJA_CERRADA: La caja debe estar abierta para poder registrar pagos de mantenimiento."));

        if ("EFECTIVO".equalsIgnoreCase(metodoPago) && !forzarSaldoInsuficiente) {
            // Efectivo disponible en la caja del turno abierto: monto inicial + efectivo que entró
            // - efectivo que salió. Antes sumaba los movimientos del día (sin el monto inicial y
            // mezclando transferencias), así que con la caja abierta con plata decía "saldo
            // insuficiente" si ese día todavía no había entrado nada.
            Map<String, Double> desglose = movimientoCajaService.obtenerDesgloseArqueoPorTurno(turnoActivo.getIdTurno());
            double inicial = turnoActivo.getMontoInicial() != null ? turnoActivo.getMontoInicial() : 0.0;
            Double saldoActual = inicial + desglose.getOrDefault("totalEfectivo", 0.0);

            if (monto.doubleValue() > saldoActual) {
                throw new IllegalArgumentException("SALDO_INSUFFICIENT: Saldo actual en caja ($" + saldoActual + ") es menor al monto solicitado ($" + monto + ").");
            }
        }

        Usuario usuario = usuarioRepository.findById(idUsuario)
                .orElseThrow(() -> new SolicitudInvalidaException("El usuario indicado no existe."));

        incidencia.setPagado(true);
        incidencia.setMontoPagado(monto);
        incidenciaRepository.save(incidencia);

        MovimientoCaja movimiento = new MovimientoCaja();
        movimiento.setMonto(monto);
        movimiento.setTipoMovimiento("EGRESO");
        movimiento.setCategoria("EGRESO_MANTENIMIENTO");
        movimiento.setMetodoPago(metodoPago != null ? metodoPago : "EFECTIVO");
        movimiento.setDescripcion(descripcion != null && !descripcion.isBlank()
            ? descripcion
            : "Pago mantenimiento " + incidencia.getMaquina().getNombre() + " (Incidencia #" + idIncidencia + ")");
        movimiento.setFecha(LocalDateTime.now());
        movimiento.setUsuario(usuario);
        movimiento.setTurno(turnoActivo);
        movimiento.setIncidencia(incidencia);

        if (comprobante != null && !comprobante.isEmpty()) {
            try {
                // Al bucket "comprobantes" como el resto de los comprobantes de caja. Antes se
                // guardaba la imagen entera en base64 dentro de la base, y cada consulta de
                // movimientos (caja, informes, respaldos) la arrastraba a memoria.
                if (supabaseStorageService != null) {
                    movimiento.setComprobanteImagen(supabaseStorageService.subirArchivo(comprobante, "comprobantes"));
                } else {
                    String contentType = comprobante.getContentType() != null ? comprobante.getContentType() : "image/jpeg";
                    movimiento.setComprobanteImagen("data:" + contentType + ";base64,"
                            + Base64.getEncoder().encodeToString(comprobante.getBytes()));
                }
            } catch (Exception e) {
                throw new RuntimeException("Error al procesar el archivo de comprobante", e);
            }
        }

        return movimientoCajaRepository.save(movimiento);
    }

    @Override
    public List<Incidencia> obtenerPorMaquina(Integer idMaquina) {
        return incidenciaRepository.findByMaquinaIdMaquinaOrderByFechaReporteDesc(idMaquina);
    }

    @Override
    public List<Incidencia> listarTodas() {
        return incidenciaRepository.findAll();
    }
}