package com.elsur.sistema_gestion.models.json;

import com.elsur.sistema_gestion.models.Empleado;
import com.elsur.sistema_gestion.models.Persona;
import com.elsur.sistema_gestion.models.Usuario;
import tools.jackson.core.JsonGenerator;
import tools.jackson.databind.SerializationContext;
import tools.jackson.databind.ValueSerializer;

import java.util.LinkedHashMap;
import java.util.Map;

/**
 * Versión corta de un usuario o empleado cuando aparece adentro de otro objeto (historial de un
 * pedido, movimiento de caja, turno, asignación). Antes cada una de esas filas traía la persona
 * completa con dirección, tipo de documento y tipo de persona: con muchos pedidos la respuesta de
 * Informes pesaba varios MB y tardaba segundos. Las pantallas solo muestran el nombre.
 */
public final class ResumenPersona {

    private ResumenPersona() {}

    static Map<String, Object> persona(Persona p) {
        if (p == null) return null;
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("idPersona", p.getIdPersona());
        m.put("nombre", p.getNombre());
        m.put("apellido", p.getApellido());
        m.put("numeroDocumento", p.getNumeroDocumento());
        m.put("email", p.getEmail());
        m.put("telefono", p.getTelefono());
        return m;
    }

    public static class DeUsuario extends ValueSerializer<Usuario> {
        @Override
        public void serialize(Usuario u, JsonGenerator g, SerializationContext ctx) {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("idUsuario", u.getIdUsuario());
            m.put("nombreUsuario", u.getNombreUsuario());
            m.put("persona", persona(u.getPersona()));
            g.writePOJO(m);
        }
    }

    public static class DeEmpleado extends ValueSerializer<Empleado> {
        @Override
        public void serialize(Empleado e, JsonGenerator g, SerializationContext ctx) {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("idEmpleado", e.getIdEmpleado());
            m.put("cargo", e.getCargo());
            m.put("estado", e.getEstado());
            m.put("persona", persona(e.getPersona()));
            g.writePOJO(m);
        }
    }
}
