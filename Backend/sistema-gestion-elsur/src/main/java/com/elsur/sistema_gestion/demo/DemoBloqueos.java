package com.elsur.sistema_gestion.demo;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Component;
import org.springframework.util.AntPathMatcher;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.List;

/**
 * En la DEMO pública todo se puede usar (contraseñas, usuarios, respaldos...): los datos vuelven a
 * cargarse en cada arranque (demo/datos.sql). Solo se protegen los permisos del rol Dueño, porque
 * si un visitante se los saca, la cuenta del Dueño se queda sin módulos hasta el próximo arranque.
 */
@Component
@Profile("demo")
public class DemoBloqueos extends OncePerRequestFilter {

    private static final List<String[]> BLOQUEADOS = List.of(
            // rol 1 = ADMIN (Dueño) en los datos de prueba
            new String[]{"POST", "/api/permisos/rol/1/actualizar"},
            new String[]{"DELETE", "/api/permisos/roles/1"});

    private final AntPathMatcher rutas = new AntPathMatcher();

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain chain)
            throws ServletException, IOException {
        String ruta = request.getRequestURI();
        for (String[] bloqueo : BLOQUEADOS) {
            if (bloqueo[0].equalsIgnoreCase(request.getMethod()) && rutas.match(bloqueo[1], ruta)) {
                response.setStatus(HttpServletResponse.SC_FORBIDDEN);
                response.setContentType("application/json");
                response.setCharacterEncoding(StandardCharsets.UTF_8.name());
                response.getWriter().write("{\"status\":403,\"error\":\"Forbidden\",\"mensaje\":"
                        + "\"Esta acción está deshabilitada en la demo.\",\"path\":\"" + ruta + "\"}");
                return;
            }
        }
        chain.doFilter(request, response);
    }
}
