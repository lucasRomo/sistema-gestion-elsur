package com.elsur.sistema_gestion.services;

import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Pedidos y movimientos de caja para Informes, con solo los campos que usa esa pantalla.
 *
 * Antes Informes recibía las entidades completas. Como las relaciones @ManyToOne se cargan siempre
 * (EAGER), mil movimientos arrastraban su pedido con detalles, historiales y usuarios, y cada
 * pedido sus movimientos, comprobantes y turnos: en el plan gratis de Render armar dos meses
 * tardaba 5 a 7 segundos de CPU. Estas consultas piden columnas sueltas (Hibernate no arma
 * entidades ni sigue relaciones) y devuelven el JSON con las mismas claves que antes, sin lo que
 * Informes no lee (movimientos y comprobantes del pedido, usuario del historial, turno del
 * movimiento, dirección de las personas).
 */
@Service
public class InformeDatosService {

    @PersistenceContext
    private EntityManager em;

    @Transactional(readOnly = true)
    public List<Map<String, Object>> pedidosDesde(LocalDate fecha) {
        LocalDateTime desde = fecha.atStartOfDay();
        Map<Integer, Map<String, Object>> porId = new LinkedHashMap<>();

        for (Object[] f : filas("""
                SELECT p.id_pedido, p.fecha_creacion, p.fecha_entrega_estimada, p.fecha_finalizacion, p.estado,
                       p.monto_total, p.monto_pago_adelantado, p.observaciones, p.ubicacion_estante,
                       p.es_cuenta_corriente, p.es_presupuesto, p.stockDescontado,
                       c.idCliente, c.razonSocial, c.saldoDeudor, c.limiteCredito, c.estado, c.personaDeContacto,
                       c.condicionDePago, pc.idPersona, pc.nombre, pc.apellido
                FROM Pedido p LEFT JOIN p.cliente c LEFT JOIN c.persona pc
                WHERE p.fecha_creacion >= :desde ORDER BY p.id_pedido""", desde)) {
            Map<String, Object> p = new LinkedHashMap<>();
            p.put("id_pedido", f[0]);
            p.put("fecha_creacion", f[1]);
            p.put("fecha_entrega_estimada", f[2]);
            p.put("fecha_finalizacion", f[3]);
            p.put("estado", f[4]);
            p.put("monto_total", f[5]);
            p.put("monto_pago_adelantado", f[6]);
            p.put("observaciones", f[7]);
            p.put("ubicacion_estante", f[8]);
            p.put("es_cuenta_corriente", f[9]);
            p.put("es_presupuesto", f[10]);
            p.put("stockDescontado", f[11]);
            p.put("cliente", cliente(f, 12));
            p.put("detalles", new ArrayList<>());
            p.put("historiales", new ArrayList<>());
            p.put("asignaciones", new ArrayList<>());
            porId.put((Integer) f[0], p);
        }
        if (porId.isEmpty()) return new ArrayList<>();

        for (Object[] f : filas("""
                SELECT p.id_pedido, d.id_detalle, d.cantidad, d.precioUnitario, d.subtotal,
                       pr.idProducto, pr.nombreProducto, pr.precioBase, pr.estado, cat.idCategoria, cat.nombre
                FROM DetallePedido d JOIN d.pedido p LEFT JOIN d.producto pr LEFT JOIN pr.categoria cat
                WHERE p.fecha_creacion >= :desde ORDER BY d.id_detalle""", desde)) {
            Map<String, Object> producto = null;
            if (f[5] != null) {
                producto = new LinkedHashMap<>();
                producto.put("idProducto", f[5]);
                producto.put("nombreProducto", f[6]);
                producto.put("precioBase", f[7]);
                producto.put("estado", f[8]);
                producto.put("categoria", f[9] == null ? null : mapa("idCategoria", f[9], "nombre", f[10]));
            }
            Map<String, Object> d = new LinkedHashMap<>();
            d.put("id_detalle", f[1]);
            d.put("cantidad", f[2]);
            d.put("precioUnitario", f[3]);
            d.put("subtotal", f[4]);
            d.put("producto", producto);
            agregar(porId, f[0], "detalles", d);
        }

        for (Object[] f : filas("""
                SELECT p.id_pedido, h.id_historial, h.estado_anterior, h.estado_nuevo, h.fecha_cambio, h.observaciones
                FROM HistorialEstadoPedido h JOIN h.pedido p
                WHERE p.fecha_creacion >= :desde ORDER BY h.id_historial""", desde)) {
            Map<String, Object> h = new LinkedHashMap<>();
            h.put("id_historial", f[1]);
            h.put("estado_anterior", f[2]);
            h.put("estado_nuevo", f[3]);
            h.put("fecha_cambio", f[4]);
            h.put("observaciones", f[5]);
            agregar(porId, f[0], "historiales", h);
        }

        for (Object[] f : filas("""
                SELECT p.id_pedido, a.id_asignacion, a.fecha_asignacion,
                       e.idEmpleado, e.cargo, e.estado, pe.idPersona, pe.nombre, pe.apellido
                FROM AsignacionPedido a JOIN a.pedido p LEFT JOIN a.empleado e LEFT JOIN e.persona pe
                WHERE p.fecha_creacion >= :desde ORDER BY a.id_asignacion""", desde)) {
            Map<String, Object> empleado = null;
            if (f[3] != null) {
                empleado = new LinkedHashMap<>();
                empleado.put("idEmpleado", f[3]);
                empleado.put("cargo", f[4]);
                empleado.put("estado", f[5]);
                empleado.put("persona", persona(f, 6));
            }
            Map<String, Object> a = new LinkedHashMap<>();
            a.put("id_asignacion", f[1]);
            a.put("fecha_asignacion", f[2]);
            a.put("empleado", empleado);
            agregar(porId, f[0], "asignaciones", a);
        }

        return new ArrayList<>(porId.values());
    }

    @Transactional(readOnly = true)
    public List<Map<String, Object>> movimientosDesde(LocalDate fecha) {
        List<Map<String, Object>> lista = new ArrayList<>();
        Map<Integer, Map<String, Object>> pedidos = new HashMap<>();
        for (Object[] f : filas("""
                SELECT m.id_movimiento, m.fecha, m.monto, m.tipoMovimiento, m.categoria, m.descripcion,
                       m.metodoPago, m.comprobanteImagen,
                       u.idUsuario, u.nombreUsuario, pu.idPersona, pu.nombre, pu.apellido,
                       p.id_pedido, p.estado, p.monto_total,
                       c.idCliente, c.razonSocial, c.saldoDeudor, c.limiteCredito, c.estado, c.personaDeContacto,
                       c.condicionDePago, pc.idPersona, pc.nombre, pc.apellido
                FROM MovimientoCaja m LEFT JOIN m.usuario u LEFT JOIN u.persona pu
                     LEFT JOIN m.pedido p LEFT JOIN p.cliente c LEFT JOIN c.persona pc
                WHERE m.fecha >= :desde ORDER BY m.id_movimiento""", fecha.atStartOfDay())) {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("id_movimiento", f[0]);
            m.put("fecha", f[1]);
            m.put("monto", f[2]);
            m.put("tipoMovimiento", f[3]);
            m.put("categoria", f[4]);
            m.put("descripcion", f[5]);
            Map<String, Object> usuario = null;
            if (f[8] != null) {
                usuario = new LinkedHashMap<>();
                usuario.put("idUsuario", f[8]);
                usuario.put("nombreUsuario", f[9]);
                usuario.put("persona", persona(f, 10));
            }
            m.put("usuario", usuario);
            Map<String, Object> pedido = null;
            if (f[13] != null) {
                pedido = pedidos.computeIfAbsent((Integer) f[13], id -> {
                    Map<String, Object> p = new LinkedHashMap<>();
                    p.put("id_pedido", id);
                    p.put("estado", f[14]);
                    p.put("monto_total", f[15]);
                    p.put("cliente", cliente(f, 16));
                    return p;
                });
            }
            m.put("pedido", pedido);
            m.put("metodoPago", f[6]);
            m.put("comprobanteImagen", f[7]);
            lista.add(m);
        }
        return lista;
    }

    @SuppressWarnings("unchecked")
    private List<Object[]> filas(String jpql, LocalDateTime desde) {
        return em.createQuery(jpql, Object[].class).setParameter("desde", desde).getResultList();
    }

    @SuppressWarnings("unchecked")
    private static void agregar(Map<Integer, Map<String, Object>> porId, Object idPedido, String lista, Map<String, Object> item) {
        Map<String, Object> p = porId.get((Integer) idPedido);
        if (p != null) ((List<Object>) p.get(lista)).add(item);
    }

    /** Cliente a partir de la columna i: id, razón social, saldo, límite, estado, contacto, condición y persona. */
    private static Map<String, Object> cliente(Object[] f, int i) {
        if (f[i] == null) return null;
        Map<String, Object> c = new LinkedHashMap<>();
        c.put("id_cliente", f[i]);
        c.put("razonSocial", f[i + 1]);
        c.put("saldoDeudor", f[i + 2]);
        c.put("limiteCredito", f[i + 3]);
        c.put("estado", f[i + 4]);
        c.put("personaDeContacto", f[i + 5]);
        c.put("condicionDePago", f[i + 6]);
        c.put("persona", persona(f, i + 7));
        return c;
    }

    private static Map<String, Object> persona(Object[] f, int i) {
        if (f[i] == null) return null;
        return mapa("idPersona", f[i], "nombre", f[i + 1], "apellido", f[i + 2]);
    }

    private static Map<String, Object> mapa(Object... claveValor) {
        Map<String, Object> m = new LinkedHashMap<>();
        for (int i = 0; i < claveValor.length; i += 2) m.put((String) claveValor[i], claveValor[i + 1]);
        return m;
    }
}
