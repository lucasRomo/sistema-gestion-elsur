package com.elsur.sistema_gestion.services.impl;

import com.elsur.sistema_gestion.exceptions.RecursoDuplicadoException;
import com.elsur.sistema_gestion.exceptions.RecursoNoEncontradoException;
import com.elsur.sistema_gestion.exceptions.SolicitudInvalidaException;
import com.elsur.sistema_gestion.models.Producto;
import com.elsur.sistema_gestion.models.ProductoInsumo;
import com.elsur.sistema_gestion.models.Usuario;
import com.elsur.sistema_gestion.repositories.ProductoInsumoRepository;
import com.elsur.sistema_gestion.repositories.ProductoRepository;
import com.elsur.sistema_gestion.repositories.UsuarioRepository;
import com.elsur.sistema_gestion.services.ProductoService;
import com.elsur.sistema_gestion.services.RegistroActividadService;
import com.elsur.sistema_gestion.models.DocumentoDigital;
import com.elsur.sistema_gestion.repositories.DocumentoDigitalRepository;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.stream.Collectors;
import java.util.Optional;
import com.elsur.sistema_gestion.exceptions.ConflictoDeIntegridadException;
import org.springframework.dao.DataIntegrityViolationException;

@Service
public class ProductoServiceImpl implements ProductoService {

    @Autowired
    private ProductoRepository productoRepository;

    @Autowired
    private ProductoInsumoRepository productoInsumoRepository;

    @Autowired
    private RegistroActividadService registroActividadService;

    @Autowired
    private UsuarioRepository usuarioRepository;

    @Autowired
    private DocumentoDigitalRepository documentoDigitalRepository;

    @Override
    public List<Producto> listarTodos() {
        List<Producto> productos = productoRepository.findAll();

        // Antes se hacían 2 consultas POR PRODUCTO (receta + documento del repositorio): con
        // Supabase eran cientos de viajes a la base y Crear Pedido tardaba ~8 segundos en cargar.
        // Ahora se traen todas las recetas y todos los documentos de una vez.
        Map<Integer, List<ProductoInsumo>> recetasPorProducto = productoInsumoRepository.findAllConInsumo().stream()
                .collect(Collectors.groupingBy(pi -> pi.getId().getIdProducto()));
        Map<Integer, DocumentoDigital> documentoPorProducto = documentoDigitalRepository.findAll().stream()
                .filter(d -> d.getProducto() != null && d.getProducto().getIdProducto() != null)
                .collect(Collectors.toMap(d -> d.getProducto().getIdProducto(), d -> d, (a, b) -> a));

        for (Producto p : productos) {
            if (Boolean.TRUE.equals(p.getStockVinculado())) {
                p.setStock(calcularStock(recetasPorProducto.getOrDefault(p.getIdProducto(), List.of())));
            }
            sincronizarEstadoConRepositorioDigital(p, Optional.ofNullable(documentoPorProducto.get(p.getIdProducto())));
        }
        return productos;
    }

    private void sincronizarEstadoConRepositorioDigital(Producto p, Optional<DocumentoDigital> doc) {
        if (!"Activo".equalsIgnoreCase(p.getEstado())) return;

        if (doc.isPresent() && !"Activo".equalsIgnoreCase(doc.get().getEstado())) {
            p.setEstado("Desactivado");
            productoRepository.save(p);
        }
    }

    private Integer calcularStockDesdeInsumos(Integer idProducto) {
        return calcularStock(productoInsumoRepository.findByIdIdProducto(idProducto));
    }

    private Integer calcularStock(List<ProductoInsumo> receta) {
        if (receta.isEmpty()) return 0;

        int minStockCalculado = Integer.MAX_VALUE;

        for (ProductoInsumo pi : receta) {
            if (pi.getInsumo() == null || pi.getCantidadConsumo() == null || pi.getCantidadConsumo().compareTo(BigDecimal.ZERO) <= 0) {
                continue;
            }

            BigDecimal stockInsumo = pi.getInsumo().getStockActual() != null 
                    ? pi.getInsumo().getStockActual() 
                    : BigDecimal.ZERO;

            BigDecimal consumo = pi.getCantidadConsumo();

            int posiblesUnidades = stockInsumo.divide(consumo, 0, RoundingMode.FLOOR).intValue();
            if (posiblesUnidades < minStockCalculado) {
                minStockCalculado = posiblesUnidades;
            }
        }

        return minStockCalculado == Integer.MAX_VALUE ? 0 : Math.max(0, minStockCalculado);
    }

    @Override
    public Producto buscarPorId(Integer id) {
        Producto p = productoRepository.findById(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("Producto no encontrado con id: " + id));
        if (Boolean.TRUE.equals(p.getStockVinculado())) {
            p.setStock(calcularStockDesdeInsumos(p.getIdProducto()));
        }
        return p;
    }

    @Override
    @Transactional
    public Producto guardar(Producto producto, Integer idUsuario) {
        if (producto.getNombreProducto() == null || producto.getNombreProducto().trim().isEmpty()) {
            throw new SolicitudInvalidaException("El nombre del producto es obligatorio");
        }
        String nombreNormalizado = producto.getNombreProducto().trim();
        Integer idActual = producto.getIdProducto() != null ? producto.getIdProducto() : -1;
        if (productoRepository.existsByNombreProductoIgnoreCaseAndIdProductoNot(nombreNormalizado, idActual)) {
            throw new RecursoDuplicadoException("Ya existe un producto registrado con ese nombre");
        }
        producto.setNombreProducto(nombreNormalizado);

        if (producto.getPrecioBase() != null && producto.getPrecioBase().compareTo(BigDecimal.ZERO) < 0) {
            throw new SolicitudInvalidaException("El precio base no puede ser negativo");
        }

        if (producto.getStock() != null && producto.getStock() < 0) {
            throw new SolicitudInvalidaException("El stock no puede ser negativo");
        }

        if (producto.getEstado() == null || producto.getEstado().trim().isEmpty()) {
            producto.setEstado("Activo");
        }
        if (Boolean.TRUE.equals(producto.getStockVinculado())) {
            producto.setStock(calcularStockDesdeInsumos(producto.getIdProducto()));
        }

        if (producto.getIdProducto() != null && productoRepository.existsById(producto.getIdProducto())) {
            Producto productoViejo = productoRepository.findById(producto.getIdProducto()).orElse(null);

            if (productoViejo != null) {
                Usuario usuarioActual = obtenerUsuarioOperador(idUsuario);

                compararYRegistrar(usuarioActual, "Producto", "nombreProducto", producto.getIdProducto(),
                        productoViejo.getNombreProducto(), producto.getNombreProducto());

                compararYRegistrar(usuarioActual, "Producto", "precioBase", producto.getIdProducto(),
                        productoViejo.getPrecioBase(), producto.getPrecioBase());

                compararYRegistrar(usuarioActual, "Producto", "stock", producto.getIdProducto(),
                        productoViejo.getStock(), producto.getStock());

                compararYRegistrar(usuarioActual, "Producto", "estado", producto.getIdProducto(),
                        productoViejo.getEstado(), producto.getEstado());
            }
        }

        return productoRepository.save(producto);
    }

    @Override
    @Transactional
    public void eliminar(Integer id) {
        if (!productoRepository.existsById(id)) {
            throw new RecursoNoEncontradoException("No se encontró el producto con id: " + id);
        }
        try {
            productoRepository.deleteById(id);
            productoRepository.flush();
        } catch (DataIntegrityViolationException e) {
            throw new ConflictoDeIntegridadException(
                "No se puede eliminar el producto porque tiene pedidos, recetas o mermas registradas. Podés desactivarlo para que deje de ofrecerse.");
        }
    }

    @Override
    @Transactional
    public void actualizarPreciosMasivo(double porcentaje, Integer idCategoria, Integer idProveedor, List<Integer> idsProductos, String criterio, Integer idUsuario) {
        List<Producto> todos = productoRepository.findAll();
        List<Producto> aModificar;

        if ("SELECCION".equalsIgnoreCase(criterio)) {
            if (idsProductos == null || idsProductos.isEmpty()) return;
            aModificar = todos.stream()
                    .filter(p -> idsProductos.contains(p.getIdProducto()))
                    .collect(Collectors.toList());
        } else if ("CATEGORIA".equalsIgnoreCase(criterio)) {
            if (idCategoria == null || idCategoria <= 0) return;
            aModificar = todos.stream()
                    .filter(p -> p.getCategoria() != null && idCategoria.equals(p.getCategoria().getIdCategoria()))
                    .collect(Collectors.toList());
        } else {
            aModificar = todos;
        }

        if (aModificar.isEmpty()) return;

        Usuario usuarioActual = obtenerUsuarioOperador(idUsuario);
        BigDecimal factor = BigDecimal.valueOf(1.0 + (porcentaje / 100.0));

        for (Producto p : aModificar) {
            if (p.getPrecioBase() != null) {
                BigDecimal precioAnterior = p.getPrecioBase();
                BigDecimal nuevoPrecio = precioAnterior.multiply(factor).setScale(2, RoundingMode.HALF_UP);

                if (nuevoPrecio.compareTo(BigDecimal.ZERO) < 0) {
                    nuevoPrecio = BigDecimal.ZERO;
                }

                p.setPrecioBase(nuevoPrecio);
                compararYRegistrar(usuarioActual, "Producto", "precioBase (Modificación Masiva)", p.getIdProducto(), precioAnterior, nuevoPrecio);
            }
        }

        productoRepository.saveAll(aModificar);
    }

    private Usuario obtenerUsuarioOperador(Integer idUsuario) {
        if (idUsuario == null) {
            throw new SolicitudInvalidaException("No se detectó un usuario logueado activo.");
        }
        return usuarioRepository.findById(idUsuario)
                .orElseThrow(() -> new SolicitudInvalidaException("El usuario indicado no existe."));
    }

    private void compararYRegistrar(Usuario usuario, String tabla, String columna, Integer idReg, Object viejoVal, Object nuevoVal) {
        if (viejoVal == null && nuevoVal == null) return;

        boolean sonIguales = false;
        if (viejoVal instanceof Number || nuevoVal instanceof Number) {
            try {
                BigDecimal bdViejo = viejoVal != null ? new BigDecimal(viejoVal.toString()) : BigDecimal.ZERO;
                BigDecimal bdNuevo = nuevoVal != null ? new BigDecimal(nuevoVal.toString()) : BigDecimal.ZERO;
                sonIguales = bdViejo.compareTo(bdNuevo) == 0;
            } catch (Exception e) {
                sonIguales = Objects.equals(viejoVal, nuevoVal);
            }
        } else {
            String stringViejo = viejoVal != null ? viejoVal.toString().trim() : "";
            String stringNuevo = nuevoVal != null ? nuevoVal.toString().trim() : "";
            sonIguales = Objects.equals(stringViejo, stringNuevo);
        }

        if (!sonIguales) {
            registroActividadService.registrarCambio(
                usuario, "UPDATE", tabla, columna, idReg,
                viejoVal != null ? viejoVal.toString() : "",
                nuevoVal != null ? nuevoVal.toString() : ""
            );
        }
    }
}