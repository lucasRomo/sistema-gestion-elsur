package com.elsur.sistema_gestion.models;

import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;

import com.fasterxml.jackson.annotation.JsonBackReference;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;

@Data
@Entity
@Table(name = "AsignacionPedido")
public class AsignacionPedido {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id_asignacion;

    @Column(columnDefinition = "TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
    private LocalDateTime fecha_asignacion;

    @ManyToOne(optional = false)
    @JoinColumn(name = "id_pedido", nullable = false) 
    @JsonIgnoreProperties({"detalles", "asignaciones", "comprobantes", "historiales"})
    private Pedido pedido;

    @ManyToOne
    @JoinColumn(name = "id_empleado", nullable = false)
    @tools.jackson.databind.annotation.JsonSerialize(using = com.elsur.sistema_gestion.models.json.ResumenPersona.DeEmpleado.class)
    private Empleado empleado;
}