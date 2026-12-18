package com.elsur.sistema_gestion.models;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.persistence.*;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;
import lombok.*;
import java.math.BigDecimal;
import java.time.LocalDateTime;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name = "movimientos_caja")
public class MovimientoCaja {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id_movimiento;

    @Column(columnDefinition = "TIMESTAMP DEFAULT CURRENT_TIMESTAMP")   
    private LocalDateTime fecha = LocalDateTime.now();

    @Column(precision = 10, scale = 2, nullable = false)
    @NotNull(message = "El monto es obligatorio.")
    @Positive(message = "El monto debe ser mayor a 0.")
    private BigDecimal monto;

    @Column(length = 20, nullable = false)
    private String tipoMovimiento; 

    @Column(length = 50)
    private String categoria;

    @Column(columnDefinition = "TEXT")
    private String descripcion;

    @ManyToOne
    @JoinColumn(name = "id_usuario", nullable = false)
    @ToString.Exclude
    @EqualsAndHashCode.Exclude
    // Solo el nombre: antes cada fila repetía el rol con sus permisos y la persona con su dirección.
    @tools.jackson.databind.annotation.JsonSerialize(using = com.elsur.sistema_gestion.models.json.ResumenPersona.DeUsuario.class)
    private Usuario usuario;

    @ManyToOne
    @JoinColumn(name = "id_pedido", nullable = true)
    // El pedido va resumido (completo pesaba ~10 KB por movimiento). Las asignaciones quedan: Informes las usa para el rendimiento por empleado.
    @JsonIgnoreProperties({"detalles", "comprobantes", "historiales", "movimientos"})
    @ToString.Exclude
    @EqualsAndHashCode.Exclude
    private Pedido pedido;

    @ManyToOne
    @JoinColumn(name = "id_incidencia", nullable = true)
    @ToString.Exclude
    @EqualsAndHashCode.Exclude
    private Incidencia incidencia;

    @ManyToOne
    @JoinColumn(name = "id_turno", nullable = true)
    @ToString.Exclude
    @EqualsAndHashCode.Exclude
    private Turno turno;

    @Column(length = 20, nullable = true) 
    private String metodoPago; 

    @Column(name = "comprobante_imagen", columnDefinition = "TEXT")
    private String comprobanteImagen;
}