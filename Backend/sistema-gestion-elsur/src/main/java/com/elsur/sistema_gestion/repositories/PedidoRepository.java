package com.elsur.sistema_gestion.repositories;

import com.elsur.sistema_gestion.models.Pedido;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.time.LocalDateTime;
import java.util.Collection;
import java.util.List;

@Repository
public interface PedidoRepository extends JpaRepository<Pedido, Integer> {

    List<Pedido> findByEstadoIn(Collection<String> estados);

    // Las ventas rápidas ya cobradas se guardan como pedido (con "Venta Rápida" en las
    // observaciones) y algunas quedan con otro estado que VENTA_RAPIDA: no son trabajo del
    // taller. Mismo criterio que la pantalla de Pedidos Pendientes.
    String SIN_VENTAS_RAPIDAS_CERRADAS =
            " AND NOT (LOWER(COALESCE(p.observaciones, '')) LIKE '%venta rápida%' AND p.estado <> 'PENDIENTE')";

    @Query("SELECT COUNT(p) FROM Pedido p WHERE p.estado NOT IN :excluidos" + SIN_VENTAS_RAPIDAS_CERRADAS)
    long contarConEstadoFueraDe(@Param("excluidos") Collection<String> excluidos);

    @Query("SELECT COUNT(p) FROM Pedido p WHERE p.estado NOT IN :excluidos AND p.fecha_entrega_estimada < :ahora" + SIN_VENTAS_RAPIDAS_CERRADAS)
    long contarAtrasados(@Param("excluidos") Collection<String> excluidos, @Param("ahora") java.time.LocalDateTime ahora);

    @Query("SELECT p FROM Pedido p WHERE p.estado NOT IN :excluidos" + SIN_VENTAS_RAPIDAS_CERRADAS)
    List<Pedido> buscarActivos(@Param("excluidos") Collection<String> excluidos);

    // Mismos pedidos que buscarActivos pero solo con lo que muestran las notificaciones: no carga
    // detalles, historial, movimientos ni comprobantes (el panel lo consulta cada minuto).
    @Query("SELECT p.id_pedido, p.estado, p.fecha_entrega_estimada, p.observaciones, p.ubicacion_estante, "
            + "pe.nombre, pe.apellido, c.razonSocial "
            + "FROM Pedido p JOIN p.cliente c LEFT JOIN c.persona pe "
            + "WHERE p.estado NOT IN :excluidos" + SIN_VENTAS_RAPIDAS_CERRADAS)
    List<Object[]> buscarResumenActivos(@Param("excluidos") Collection<String> excluidos);

    @Query("SELECT p FROM Pedido p WHERE p.fecha_creacion >= :desde")
    List<Pedido> buscarCreadosDesde(@Param("desde") java.time.LocalDateTime desde);

    List<Pedido> findByEstadoNotIn(Collection<String> estados);

    // Historial paginado: busca por cliente (razón social o nombre completo), por número de
    // pedido o por el empleado asignado. Los más recientes primero.
    @Query(value = "SELECT p FROM Pedido p LEFT JOIN p.cliente c LEFT JOIN c.persona pe " +
            "WHERE p.estado IN :estados AND (" +
            " :texto = '' " +
            " OR LOWER(COALESCE(c.razonSocial, '')) LIKE :patron " +
            " OR LOWER(CONCAT(COALESCE(pe.nombre, ''), ' ', COALESCE(pe.apellido, ''))) LIKE :patron " +
            " OR CAST(p.id_pedido AS string) = :texto " +
            " OR EXISTS (SELECT a FROM AsignacionPedido a JOIN a.empleado e JOIN e.persona ep " +
            "            WHERE a.pedido = p AND LOWER(CONCAT(COALESCE(ep.nombre, ''), ' ', COALESCE(ep.apellido, ''))) LIKE :patron)" +
            ") ORDER BY p.id_pedido DESC",
           countQuery = "SELECT COUNT(p) FROM Pedido p LEFT JOIN p.cliente c LEFT JOIN c.persona pe " +
            "WHERE p.estado IN :estados AND (" +
            " :texto = '' " +
            " OR LOWER(COALESCE(c.razonSocial, '')) LIKE :patron " +
            " OR LOWER(CONCAT(COALESCE(pe.nombre, ''), ' ', COALESCE(pe.apellido, ''))) LIKE :patron " +
            " OR CAST(p.id_pedido AS string) = :texto " +
            " OR EXISTS (SELECT a FROM AsignacionPedido a JOIN a.empleado e JOIN e.persona ep " +
            "            WHERE a.pedido = p AND LOWER(CONCAT(COALESCE(ep.nombre, ''), ' ', COALESCE(ep.apellido, ''))) LIKE :patron)" +
            ")")
    Page<Pedido> buscarHistorial(@Param("estados") Collection<String> estados,
                                 @Param("texto") String texto,
                                 @Param("patron") String patron,
                                 Pageable pageable);

    // Historial paginado filtrando por fecha: entra el pedido creado ese día o cerrado ese día.
    // Antes se miraba solo la fecha de cierre, pero la tabla muestra la de creación: al buscar
    // una fecha que se veía en la tabla, el pedido no aparecía (cerró otro día).
    @Query(value = "SELECT p FROM Pedido p WHERE p.estado IN :estados AND (" +
            "(p.fecha_creacion >= :desde AND p.fecha_creacion < :hasta) OR " +
            "(p.fecha_finalizacion >= :desde AND p.fecha_finalizacion < :hasta)) ORDER BY p.id_pedido DESC",
           countQuery = "SELECT COUNT(p) FROM Pedido p WHERE p.estado IN :estados AND (" +
            "(p.fecha_creacion >= :desde AND p.fecha_creacion < :hasta) OR " +
            "(p.fecha_finalizacion >= :desde AND p.fecha_finalizacion < :hasta))")
    Page<Pedido> buscarHistorialPorFecha(@Param("estados") Collection<String> estados,
                                         @Param("desde") LocalDateTime desde,
                                         @Param("hasta") LocalDateTime hasta,
                                         Pageable pageable);
}
