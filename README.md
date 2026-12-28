# GestaPro

Sistema web de gestión para centros de copiado. Reemplaza el cuaderno y los mensajes sueltos por un solo lugar para pedidos, taller, caja, cuentas corrientes, stock e informes.

Es el proyecto final de la Tecnicatura Superior en Desarrollo de Software del ISAUI (Villa Carlos Paz, Córdoba), hecho en equipo para El Sur Centro de Copiado.

**[Probar la demo](https://gestapro-demo.vercel.app/)**: corre en el navegador con datos inventados, no hace falta cuenta.

![Panel de GestaPro](https://lucasromo.github.io/images/demos/gestapro-panel.webp)

## Qué resuelve

| Área | Qué hace |
| --- | --- |
| Pedidos | Presupuesto, seña, estados, asignación a empleados y entrega con control de deuda |
| Taller | Máquinas e incidencias: cada falla se registra con prioridad, estado y quién la reportó |
| Caja | Turnos con apertura y cierre, movimientos y comprobantes |
| Clientes | Cuentas corrientes, límites de crédito y categorías |
| Stock | Insumos, mermas, compras a proveedores y carga de compras a partir de remitos |
| Repositorio digital | Apuntes de cada institución, listos para imprimir |
| Informes | Ventas, caja y producción, con exportación a PDF y Excel |
| Seguridad | Usuarios, roles, matriz de permisos e historial de actividad |
| Asistente | Ayuda con IA dentro del sistema |

## Tecnología

- **Backend:** Java 25, Spring Boot 4, Spring Security con JWT, JPA y PostgreSQL.
- **Frontend:** React 19, TypeScript, Vite, Bootstrap y Recharts.
- **Archivos:** Supabase Storage.
- **Pruebas:** JUnit, REST Assured y H2, con más de 350 casos en el backend.
- **Publicación:** backend en Render con Docker, frontend en Vercel.

## Estructura

```
Backend/sistema-gestion-elsur   API REST
  controllers                   rutas por módulo
  services                      reglas de negocio
  repositories, models, dto     datos
  security                      JWT y permisos
frontend/src
  features                      una carpeta por módulo
  components, hook, services    piezas compartidas
docs                            historias de usuario y pruebas
```

## Correrlo en tu computadora

Hace falta Java 25, Node 20.19 o más nuevo y una base PostgreSQL.

**Backend**

Definí estas variables de entorno antes de arrancar:

| Variable | Para qué |
| --- | --- |
| `DB_URL`, `DB_USERNAME`, `DB_PASSWORD` | Conexión a PostgreSQL |
| `JWT_SECRET`, `CRYPTO_SECRET` | Firma de sesiones y cifrado |
| `CLAVE_ACCESO` | Clave del portón de acceso |
| `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` | Guardado de archivos |
| `GEMINI_API_KEY` | Asistente con IA (opcional) |

```bash
cd Backend/sistema-gestion-elsur
./mvnw spring-boot:run
```

**Frontend**

Usa `VITE_API_URL`, `VITE_SUPABASE_URL` y `VITE_SUPABASE_ANON_KEY` en `frontend/.env.local`.

```bash
cd frontend
npm install
npm run dev
```

**Pruebas del backend**

```bash
cd Backend/sistema-gestion-elsur
./mvnw test
```

## Equipo

Desarrollado con Scrum. [Quiénes participaron](https://github.com/lucasRomo/sistema-gestion-elsur/graphs/contributors).
