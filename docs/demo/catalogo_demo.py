"""Listas fijas de la demo de GestaPro: personas, productos, insumos, equipos, apuntes y frases.

Todo es inventado. Los documentos, teléfonos (342 555-xxxx) y correos (.test) no pertenecen a nadie.
Las usa generar_datos_demo.py.
"""

# (usuario, nombre, apellido, dni, cargo, estado, contratación, salario, id_rol)
# id_usuario == id_empleado: la venta rápida usa el id del usuario como id de empleado.
USUARIOS = [
    ('dueno.demo', 'Lucía', 'Ferreyra', '30111222', 'ADMINISTRADOR', 'Activo', '2019-03-01', 1450000, 1),
    ('operario.demo', 'Tomás', 'Aguirre', '35222333', 'Operario de mostrador', 'Activo', '2021-08-02', 890000, 2),
    ('nuevo.demo', 'Valentina', 'Sosa', '40333444', 'Operario de taller', 'Pendiente', '2026-12-01', 780000, 2),
    ('german.ibanez', 'Germán', 'Ibáñez', '28555104', 'Gerente de operaciones', 'Activo', '2019-03-01', 1180000, 3),
    ('camila.duarte', 'Camila', 'Duarte', '37555218', 'Cajera', 'Activo', '2022-02-14', 870000, 4),
    ('nicolas.benitez', 'Nicolás', 'Benítez', '38555327', 'Operario de taller', 'Activo', '2022-09-05', 860000, 2),
    ('julieta.rios', 'Julieta', 'Ríos', '41555436', 'Operario de taller', 'Activo', '2023-04-10', 840000, 2),
    ('franco.medina', 'Franco', 'Medina', '36555549', 'Operario de ploteo', 'Activo', '2023-11-20', 880000, 2),
    ('agustina.paz', 'Agustina', 'Paz', '42555651', 'Operario de mostrador', 'Activo', '2025-02-03', 810000, 2),
    ('brenda.acosta', 'Brenda', 'Acosta', '39555762', 'Operario de mostrador', 'Desactivado', '2021-05-17', 700000, 2),
    ('ezequiel.toledo', 'Ezequiel', 'Toledo', '43555873', 'Operario de mostrador', 'Pendiente', '2026-12-01', 780000, 2),
]

# El 5 es un perfil personalizado que quedó sin usuario (a Camila se le personalizaron los permisos y después
# se la volvió a pasar a CAJERO): así "Perfiles huérfanos" de la Matriz de permisos tiene algo para mostrar.
ROLES = [(1, 'ADMIN'), (2, 'OPERARIO'), (3, 'GERENTE'), (4, 'CAJERO'), (5, 'PERFIL_CAMILA.DUARTE')]
PERMISOS_ROL = {
    1: range(1, 18),
    2: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 16, 17],
    3: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17],
    4: [1, 2, 3, 4, 5, 10, 16],
    5: [1, 2, 3, 4, 5, 6, 10, 16],
}

CATEGORIAS_CLIENTE = [(1, 10, 'Estudiante'), (2, 15, 'Docente'), (3, 5, 'Judicial'), (4, 20, 'Mayorista'),
                      (5, 12, 'Institución educativa'), (6, 8, 'Empresa')]

# (nombre, apellido, dni/cuit, razón social o None, perfil, límite de cuenta corriente (0 = contado), peso, estado)
# perfil: estudiante, docente, judicial, mayorista, escuela, empresa, particular
CLIENTES = [
    ('Martina', 'López', '44555101', None, 'estudiante', 25000, 5, 'Activo'),
    ('Facundo', 'Gómez', '42555102', None, 'estudiante', 0, 5, 'Activo'),
    ('Carla', 'Peralta', '38555103', None, 'docente', 60000, 5, 'Activo'),
    ('Joaquín', 'Molina', '41555104', None, 'estudiante', 0, 4, 'Activo'),
    ('Rocío', 'Maciel', '30-70555105-1', 'Estudio Jurídico Maciel & Asociados', 'judicial', 350000, 9, 'Activo'),
    ('Andrés', 'Villalba', '30-70555106-2', 'Librería Punto y Aparte', 'mayorista', 250000, 9, 'Activo'),
    ('Sofía', 'Cabrera', '45555107', None, 'estudiante', 0, 4, 'Activo'),
    ('Mateo', 'Figueroa', '44555108', None, 'estudiante', 0, 4, 'Activo'),
    ('Abril', 'Domínguez', '46555109', None, 'estudiante', 20000, 3, 'Activo'),
    ('Ignacio', 'Bravo', '43555110', None, 'estudiante', 0, 3, 'Activo'),
    ('Milagros', 'Godoy', '45555111', None, 'estudiante', 0, 3, 'Activo'),
    ('Thiago', 'Ledesma', '46555112', None, 'estudiante', 0, 3, 'Activo'),
    ('Candela', 'Ojeda', '44555113', None, 'estudiante', 15000, 3, 'Activo'),
    ('Bautista', 'Correa', '45555114', None, 'estudiante', 0, 3, 'Activo'),
    ('Pilar', 'Escobar', '43555115', None, 'estudiante', 0, 2, 'Activo'),
    ('Lautaro', 'Vega', '44555116', None, 'estudiante', 0, 2, 'Activo'),
    ('Morena', 'Quiroga', '46555117', None, 'estudiante', 0, 2, 'Activo'),
    ('Santino', 'Luna', '45555118', None, 'estudiante', 0, 2, 'Activo'),
    ('Delfina', 'Navarro', '42555119', None, 'estudiante', 0, 2, 'Activo'),
    ('Ramiro', 'Cáceres', '40555120', None, 'estudiante', 0, 2, 'Desactivado'),
    ('Silvina', 'Bustos', '27555121', None, 'docente', 80000, 4, 'Activo'),
    ('Horacio', 'Méndez', '22555122', None, 'docente', 50000, 3, 'Activo'),
    ('Patricia', 'Rolón', '25555123', None, 'docente', 0, 3, 'Activo'),
    ('Gustavo', 'Arce', '24555124', None, 'docente', 70000, 2, 'Activo'),
    ('Natalia', 'Ponce', '31555125', None, 'docente', 0, 2, 'Activo'),
    ('Verónica', 'Salinas', '29555126', None, 'docente', 40000, 2, 'Activo'),
    ('Esteban', 'Roldán', '30-70555127-3', 'Estudio Roldán y Paredes Abogados', 'judicial', 300000, 6, 'Activo'),
    ('Claudia', 'Werner', '30-70555128-4', 'Estudio Contable Werner', 'empresa', 200000, 5, 'Activo'),
    ('Mariano', 'Funes', '23555129', None, 'judicial', 120000, 4, 'Activo'),
    ('Laura', 'Céspedes', '26555130', None, 'judicial', 150000, 4, 'Activo'),
    ('Daniela', 'Krause', '28555131', None, 'judicial', 0, 3, 'Activo'),
    ('Fernando', 'Ocampo', '30-70555132-5', 'Escribanía Ocampo', 'judicial', 180000, 4, 'Activo'),
    ('Graciela', 'Monzón', '30-70555133-6', 'Escuela Secundaria Los Ceibos', 'escuela', 400000, 5, 'Activo'),
    ('Raúl', 'Acevedo', '30-70555134-7', 'Instituto Superior del Litoral Norte', 'escuela', 450000, 5, 'Activo'),
    ('Adriana', 'Kloster', '30-70555135-8', 'Jardín de Infantes Semillitas', 'escuela', 90000, 3, 'Activo'),
    ('Pablo', 'Zárate', '30-70555136-9', 'Centro de Estudiantes La Esquina', 'escuela', 150000, 4, 'Activo'),
    ('Marcela', 'Bianchi', '30-70555137-0', 'Academia de Inglés Bridge', 'escuela', 120000, 3, 'Activo'),
    ('Sergio', 'Pagani', '30-70555138-1', 'Constructora Pagani SRL', 'empresa', 500000, 5, 'Activo'),
    ('Florencia', 'Oliva', '30-70555139-2', 'Oliva Arquitectura', 'empresa', 280000, 5, 'Activo'),
    ('Hernán', 'Schmidt', '30-70555140-3', 'Schmidt Ingeniería', 'empresa', 220000, 3, 'Activo'),
    ('Cecilia', 'Barrios', '30-70555141-4', 'Inmobiliaria Barrios', 'empresa', 160000, 3, 'Activo'),
    ('Diego', 'Lencina', '30-70555142-5', 'Panadería La Espiga', 'empresa', 60000, 2, 'Activo'),
    ('Romina', 'Tissera', '30-70555143-6', 'Estética Romina', 'empresa', 0, 2, 'Activo'),
    ('Walter', 'Gamarra', '30-70555144-7', 'Gimnasio Punto Fit', 'empresa', 70000, 2, 'Activo'),
    ('Elena', 'Rossi', '30-70555145-8', 'Consultorios Rossi', 'empresa', 110000, 3, 'Activo'),
    ('Jorge', 'Almada', '30-70555146-9', 'Kiosco y Librería El Recreo', 'mayorista', 130000, 4, 'Activo'),
    ('Beatriz', 'Coria', '30-70555147-0', 'Papelería Colores', 'mayorista', 170000, 3, 'Activo'),
    ('Leandro', 'Suárez', '33555148', None, 'particular', 0, 3, 'Activo'),
    ('Micaela', 'Torres', '36555149', None, 'particular', 0, 3, 'Activo'),
    ('Oscar', 'Barreto', '18555150', None, 'particular', 0, 2, 'Activo'),
    ('Susana', 'Vallejos', '16555151', None, 'particular', 0, 2, 'Activo'),
    ('Emiliano', 'Frías', '34555152', None, 'particular', 0, 2, 'Activo'),
    ('Paula', 'Noriega', '35555153', None, 'particular', 30000, 2, 'Activo'),
    ('Iván', 'Cardozo', '37555154', None, 'particular', 0, 2, 'Activo'),
    ('Teresa', 'Maidana', '17555155', None, 'particular', 0, 1, 'Desactivado'),
    ('Cristian', 'Blanco', '32555156', None, 'particular', 0, 2, 'Activo'),
    ('Noelia', 'Segovia', '33555157', None, 'particular', 0, 2, 'Activo'),
    ('Rodrigo', 'Paredes', '30-70555158-1', 'Imprenta Paredes Hnos.', 'mayorista', 90000, 1, 'Desactivado'),
    ('Alejandra', 'Nieto', '30-70555159-2', 'Viajes Nieto', 'empresa', 80000, 1, 'Desactivado'),
]

CALLES = ['Bv. Gálvez', 'San Martín', 'Rivadavia', 'Bv. Pellegrini', 'Av. Freyre', 'Urquiza', 'Mendoza', '25 de Mayo',
          'San Jerónimo', 'Av. Aristóbulo del Valle', '9 de Julio', 'Francia', 'Saavedra', 'Crespo', 'La Rioja',
          'Catamarca', 'Tucumán', 'Salta', '4 de Enero', 'San Lorenzo', 'Monseñor Zaspe', 'Entre Ríos', 'Corrientes',
          'Hipólito Yrigoyen', 'Suipacha', 'Junín', 'Obispo Gelabert', 'Santiago del Estero', 'Pedro Vittori', 'Belgrano']

TIPOS_PROVEEDOR = ['Papelería', 'Tintas y tóner', 'Encuadernación', 'Librería mayorista', 'Gran formato',
                   'Servicio técnico', 'Artículos personalizables']
# (comercial, contacto, email, tipo, estado)
PROVEEDORES = [
    ('Papelera Litoral', 'Sergio Vidal', 'ventas@papeleralitoral.test', 1, 'Activo'),
    ('Tóner Express', 'Paula Reyes', 'pedidos@tonerexpress.test', 2, 'Activo'),
    ('Anillados del Centro', 'Marcos Ferrari', 'info@anilladoscentro.test', 3, 'Activo'),
    ('Distribuidora Escolar Norte', 'Liliana Prado', 'ventas@escolarnorte.test', 4, 'Activo'),
    ('Gran Formato Insumos', 'Damián Castro', 'damian@granformato.test', 5, 'Activo'),
    ('Resmas y Más', 'Viviana Soto', 'contacto@resmasymas.test', 1, 'Activo'),
    ('Cartuchos del Litoral', 'Ariel Núñez', 'ariel@cartuchoslitoral.test', 2, 'Activo'),
    ('Servicio Técnico CopyFix', 'Rubén Galarza', 'taller@copyfix.test', 6, 'Activo'),
    ('Sublimar Mayorista', 'Daiana Ortiz', 'pedidos@sublimar.test', 7, 'Activo'),
    ('Librería Mayorista Mitre', 'Hugo Casas', 'mayorista@mitre.test', 4, 'Activo'),
    ('Encuadernación Total', 'Mónica Leiva', 'ventas@encuadernaciontotal.test', 3, 'Activo'),
    ('Vinilos del Paraná', 'Federico Luján', 'hola@vinilosparana.test', 5, 'Activo'),
    ('Mantenimiento Gráfico SF', 'Osvaldo Brites', 'service@graficosf.test', 6, 'Activo'),
    ('Papeles Especiales Duarte', 'Nora Duarte', 'nora@papelesespeciales.test', 1, 'Activo'),
    ('Tintas Económicas', 'Luis Moreno', 'luis@tintaseco.test', 2, 'Desactivado'),
]

UNIDADES = ['Hoja', 'Resma', 'Unidad', 'Caja', 'Cartucho', 'Paquete', 'Metro', 'Rollo', 'Bolsa']
# (id, nombre, precio del bulto, stock suelto, bultos, mínimo, factor, proveedor, unidad de compra, unidad suelta, estado)
INSUMOS = [
    (1, 'Papel A4 75 g', 9500, 18460, 46, 5000, 500, 1, 2, 1, 'Activo'),
    (2, 'Papel A3 80 g', 21000, 1150, 1, 1500, 500, 1, 2, 1, 'Activo'),            # bajo
    (3, 'Papel fotográfico 10x15', 9000, 35, 0, 50, 100, 1, 6, 1, 'Activo'),         # bajo
    (4, 'Tóner negro Ricoh', 85000, 6, 2, 2, 1, 2, 4, 3, 'Activo'),
    (5, 'Tinta color Epson', 14000, 1, 0, 2, 4, 2, 4, 5, 'Activo'),                  # bajo
    (6, 'Espiral 12 mm', 9800, 43, 1, 40, 100, 3, 4, 3, 'Activo'),                   # a punto de quedar bajo
    (7, 'Tapa transparente A4', 12000, 320, 3, 100, 100, 3, 6, 3, 'Activo'),
    (8, 'Contratapa A4', 10500, 290, 3, 100, 100, 3, 6, 3, 'Activo'),
    (9, 'Espiral 7 mm', 7200, 210, 2, 50, 100, 3, 4, 3, 'Activo'),
    (10, 'Espiral 20 mm', 13500, 22, 0, 30, 50, 11, 4, 3, 'Activo'),                 # bajo
    (11, 'Espiral 33 mm', 18900, 64, 1, 20, 50, 11, 4, 3, 'Activo'),
    (12, 'Papel ilustración 150 g A4', 16800, 940, 5, 200, 100, 14, 6, 1, 'Activo'),
    (13, 'Papel ilustración 300 g A4', 24500, 118, 0, 150, 100, 14, 6, 1, 'Activo'), # bajo
    (14, 'Papel autoadhesivo A4', 15200, 410, 2, 100, 100, 14, 6, 1, 'Activo'),
    (15, 'Papel obra rollo 91 cm', 38000, 132, 2, 50, 50, 5, 8, 7, 'Activo'),
    (16, 'Vinilo autoadhesivo', 96000, 9, 0, 15, 50, 12, 8, 7, 'Activo'),            # bajo
    (17, 'Lona front 13 oz', 120000, 36, 1, 10, 50, 5, 8, 7, 'Activo'),
    (18, 'Film para plastificar A4', 14300, 380, 3, 100, 100, 11, 6, 3, 'Activo'),
    (19, 'Film para plastificar A3', 22600, 95, 1, 50, 100, 11, 6, 3, 'Activo'),
    (20, 'Tóner Kyocera', 78000, 4, 1, 2, 1, 7, 4, 3, 'Activo'),
    (21, 'Tóner láser color (juego)', 164000, 3, 1, 1, 1, 7, 4, 3, 'Activo'),
    (22, 'Broches 24/6', 3900, 14200, 6, 2000, 1000, 10, 4, 3, 'Activo'),
    (23, 'Tapa térmica 4 mm', 17800, 60, 2, 25, 25, 11, 4, 3, 'Activo'),
    (24, 'Cartulina 180 g A4', 8900, 260, 3, 100, 50, 4, 6, 1, 'Activo'),
    (25, 'Papel color pastel A4', 13200, 0, 0, 200, 500, 6, 2, 1, 'Activo'),         # sin stock
    (26, 'Tinta para plotter', 72000, 5, 1, 2, 1, 5, 4, 5, 'Activo'),
    (27, 'Papel de sublimación A4', 11800, 160, 1, 50, 100, 9, 6, 1, 'Activo'),
    (28, 'Taza blanca para sublimar', 41000, 38, 1, 12, 12, 9, 4, 3, 'Activo'),
    (29, 'Sobre papel madera A4', 10400, 450, 4, 100, 50, 10, 6, 3, 'Activo'),
    (30, 'Papel obra A4 90 g', 12700, 3900, 7, 1000, 500, 6, 2, 1, 'Activo'),
    (31, 'Imán para publicidad', 19500, 84, 1, 40, 50, 9, 9, 3, 'Activo'),
    (32, 'Papel carbónico', 6400, 12, 0, 0, 100, 10, 6, 1, 'Desactivado'),
]

MAQUINAS = [
    (1, 'OPERATIVA', 'Fotocopiadora Ricoh MP 5055'), (2, 'OPERATIVA', 'Impresora color Epson L8180'),
    (3, 'OPERATIVA', 'Anilladora eléctrica'), (4, 'FUERA DE SERVICIO', 'Plotter HP T830'),
    (5, 'OPERATIVA', 'Fotocopiadora Kyocera M3655'), (6, 'OPERATIVA', 'Impresora láser color Xerox C70'),
    (7, 'MANTENIMIENTO', 'Laminadora A3'), (8, 'OPERATIVA', 'Guillotina eléctrica'),
    (9, 'OPERATIVA', 'Plancha de sublimación'), (10, 'OPERATIVA', 'Termoencuadernadora'),
]

CATEGORIAS_PRODUCTO = ['Fotocopias', 'Impresiones', 'Encuadernación', 'Apuntes', 'Ploteos', 'Librería', 'Plastificados',
                       'Personalizados']
# (id, nombre, precio, stock, vinculado, categoría, máquina, receta, (cantidad mín, máx), perfiles que lo piden)
T = 'estudiante docente judicial mayorista escuela empresa particular'.split()
PRODUCTOS = [
    (1, 'Fotocopia B/N A4 simple faz', 80, 100000, True, 1, 1, {1: 1}, (20, 260), T),
    (2, 'Fotocopia B/N A4 doble faz', 130, 100000, True, 1, 1, {1: 1}, (15, 180), T),
    (3, 'Fotocopia B/N A3', 220, 100000, True, 1, 5, {2: 1}, (4, 40), ['judicial', 'empresa', 'escuela', 'docente']),
    (4, 'Impresión color A4', 350, 100000, True, 2, 2, {1: 1, 5: .002}, (4, 60), T),
    (5, 'Foto 10x15', 600, 100000, True, 2, 2, {3: 1, 5: .004}, (4, 30), ['particular', 'estudiante', 'escuela']),
    (6, 'Anillado hasta 100 hojas', 1800, 100000, True, 3, 3, {6: 1, 7: 1, 8: 1}, (1, 5), T),
    (7, 'Ploteo A1 color', 4500, 500, False, 5, 4, {}, (1, 8), ['empresa', 'estudiante']),
    # 8 a 12 son apuntes del repositorio
    (13, 'Espiralado hasta 50 hojas', 1300, 100000, True, 3, 3, {9: 1, 7: 1, 8: 1}, (1, 6), T),
    (14, 'Espiralado hasta 200 hojas', 2600, 100000, True, 3, 3, {10: 1, 7: 1, 8: 1}, (1, 4), T),
    (15, 'Espiralado hasta 350 hojas', 3900, 100000, True, 3, 3, {11: 1, 7: 1, 8: 1}, (1, 3), ['judicial', 'estudiante']),
    (16, 'Encuadernación térmica', 4200, 100000, True, 3, 10, {23: 1}, (1, 4), ['estudiante', 'empresa', 'docente']),
    (17, 'Impresión B/N A4 desde archivo', 110, 100000, True, 2, 5, {1: 1}, (10, 320), T),
    (18, 'Impresión láser color A4 150 g', 620, 100000, True, 2, 6, {12: 1}, (5, 80), ['empresa', 'escuela', 'mayorista']),
    (19, 'Impresión láser color A3', 980, 100000, True, 2, 6, {2: 1}, (2, 25), ['empresa', 'escuela', 'estudiante']),
    (20, 'Tarjetas personales x100', 14500, 100000, True, 2, 6, {13: 10}, (1, 3), ['empresa', 'particular']),
    (21, 'Volantes A5 x100', 11800, 100000, True, 2, 6, {30: 50}, (1, 8), ['empresa', 'escuela']),
    (22, 'Afiche A3 ilustración', 1750, 100000, True, 2, 6, {12: 2}, (2, 15), ['empresa', 'escuela']),
    (23, 'Ploteo plano A1 B/N', 3200, 100000, True, 5, 4, {15: .9}, (1, 10), ['empresa']),
    (24, 'Ploteo plano A0 B/N', 5400, 100000, True, 5, 4, {15: 1.3}, (1, 8), ['empresa']),
    (25, 'Banner lona (m²)', 16500, 100000, True, 5, 4, {17: 1}, (1, 3), ['empresa', 'escuela']),
    (26, 'Vinilo impreso (m²)', 14200, 100000, True, 5, 4, {16: 1}, (1, 3), ['empresa']),
    (27, 'Plastificado A4', 1200, 100000, True, 7, 7, {18: 1}, (1, 12), ['escuela', 'particular', 'empresa']),
    (28, 'Plastificado A3', 2100, 100000, True, 7, 7, {19: 1}, (1, 5), ['escuela', 'empresa']),
    (29, 'Plastificado DNI / carnet', 700, 100000, True, 7, 7, {18: .25}, (1, 4), ['particular']),
    (30, 'Taza personalizada', 7800, 100000, True, 8, 9, {28: 1, 27: 1}, (1, 6), ['particular', 'empresa', 'escuela']),
    (31, 'Imanes publicitarios x50', 18500, 100000, True, 8, 8, {31: 50}, (1, 1), ['empresa']),
    (32, 'Stickers A4 troquelados', 2400, 100000, True, 8, 8, {14: 1}, (2, 15), ['empresa', 'particular', 'escuela']),
    (33, 'Cuaderno tapa dura A5', 5200, 34, False, 6, None, {}, (1, 2), ['particular', 'estudiante', 'mostrador']),
    (34, 'Resma A4 75 g', 12500, 58, False, 6, None, {}, (1, 4), ['empresa', 'judicial', 'mayorista', 'mostrador']),
    (35, 'Lapicera azul', 450, 210, False, 6, None, {}, (1, 10), ['mostrador']),
    (36, 'Resaltador', 980, 74, False, 6, None, {}, (1, 4), ['mostrador']),
    (37, 'Carpeta N° 3 con elástico', 2900, 8, False, 6, None, {}, (1, 3), ['mostrador']),
    (38, 'Folios A4 x10', 1500, 96, False, 6, None, {}, (1, 4), ['mostrador']),
    (39, 'Caja archivo', 3600, 6, False, 6, None, {}, (1, 6), ['judicial', 'empresa']),
    (40, 'Pendrive 32 GB', 11900, 14, False, 6, None, {}, (1, 1), ['mostrador']),
    (41, 'Cartulina de color', 400, 140, False, 6, None, {}, (1, 10), ['mostrador', 'escuela']),
    (42, 'Sobre papel madera A4', 320, 100000, True, 6, None, {29: 1}, (1, 20), ['judicial', 'mostrador']),
    (43, 'Expediente: armado y foliado', 3400, 400, False, 3, None, {}, (1, 4), ['judicial']),
    (44, 'Escaneo a PDF (por hoja)', 90, 9000, False, 2, 1, {}, (10, 150), ['judicial', 'empresa', 'docente']),
]

INSTITUCIONES = [
    (1, 'Facultad de Ingeniería', 'Universidad'), (2, 'Facultad de Derecho', 'Universidad'),
    (3, 'Instituto de Profesorado', 'Terciario'), (4, 'Facultad de Arquitectura', 'Universidad'),
    (5, 'Facultad de Ciencias Económicas', 'Universidad'), (6, 'Escuela de Enfermería', 'Terciario'),
    (7, 'Instituto Superior de Informática', 'Terciario'),
]
# (id, área, institución)
AREAS = [
    (1, 'Análisis Matemático I', 1), (2, 'Física I', 1), (3, 'Derecho Constitucional', 2), (4, 'Didáctica General', 3),
    (5, 'Álgebra y Geometría', 1), (6, 'Química General', 1), (7, 'Derecho Romano', 2), (8, 'Derecho Penal I', 2),
    (9, 'Obligaciones', 2), (10, 'Psicología Educacional', 3), (11, 'Historia de la Educación', 3),
    (12, 'Historia de la Arquitectura', 4), (13, 'Diseño I', 4), (14, 'Contabilidad Básica', 5),
    (15, 'Microeconomía', 5), (16, 'Estadística', 5), (17, 'Anatomía y Fisiología', 6), (18, 'Enfermería Básica', 6),
    (19, 'Programación I', 7), (20, 'Bases de Datos', 7), (21, 'Ingeniería de Software', 7), (22, 'Redes', 7),
]
# (título, autor, área, precio, temas). Los cinco primeros son los productos 8 a 12; el resto sigue en el 45.
APUNTES = [
    ('Unidad 1 — Límites y continuidad', 'Prof. García', 1, 2400, ['Noción intuitiva de límite', 'Límites laterales', 'Propiedades de los límites', 'Continuidad en un punto']),
    ('Guía de trabajos prácticos', 'Prof. García', 1, 1800, ['Dominio e imagen', 'Cálculo de límites', 'Derivadas por definición', 'Aplicaciones']),
    ('Cinemática y dinámica', 'Prof. Sosa', 2, 2600, ['Movimiento rectilíneo', 'Movimiento en el plano', 'Leyes de Newton', 'Trabajo y energía']),
    ('Derechos y garantías', 'Dra. Ruiz', 3, 3200, ['Declaraciones, derechos y garantías', 'Derechos civiles', 'Derechos sociales', 'Garantías procesales']),
    ('Planificación de la enseñanza', 'Lic. Méndez', 4, 2100, ['Propósitos y objetivos', 'Selección de contenidos', 'Estrategias didácticas', 'Evaluación']),
    ('Unidad 2 — Derivadas', 'Prof. García', 1, 2500, ['Recta tangente', 'Reglas de derivación', 'Regla de la cadena', 'Máximos y mínimos']),
    ('Matrices y determinantes', 'Prof. Bértoli', 5, 2300, ['Operaciones con matrices', 'Matriz inversa', 'Determinantes', 'Sistemas de ecuaciones']),
    ('Vectores y rectas en el espacio', 'Prof. Bértoli', 5, 2200, ['Producto escalar', 'Producto vectorial', 'Rectas', 'Planos']),
    ('Estructura atómica y enlaces', 'Ing. Colombo', 6, 2700, ['Modelos atómicos', 'Tabla periódica', 'Enlace iónico', 'Enlace covalente']),
    ('Instituciones del derecho romano', 'Dr. Aldao', 7, 3600, ['Fuentes del derecho', 'Personas', 'Cosas y derechos reales', 'Obligaciones']),
    ('Teoría del delito', 'Dra. Pintos', 8, 3900, ['Acción', 'Tipicidad', 'Antijuridicidad', 'Culpabilidad']),
    ('Obligaciones: efectos y extinción', 'Dr. Quaglia', 9, 3400, ['Elementos', 'Cumplimiento', 'Mora', 'Modos de extinción']),
    ('Teorías del aprendizaje', 'Lic. Andrada', 10, 2400, ['Conductismo', 'Constructivismo', 'Aprendizaje significativo', 'Motivación en el aula']),
    ('Historia del sistema educativo', 'Prof. Nardi', 11, 2000, ['Período colonial', 'Organización nacional', 'Siglo XX', 'Debates actuales']),
    ('Arquitectura moderna: guía visual', 'Arq. Sandoz', 12, 4100, ['Antecedentes', 'Movimiento moderno', 'Arquitectura latinoamericana', 'Lectura de plantas']),
    ('Cuaderno de croquis', 'Arq. Sandoz', 13, 2900, ['Línea y proporción', 'Perspectiva', 'Luz y sombra', 'Presentación de láminas']),
    ('Asientos contables y balance', 'Cdra. Villar', 14, 2600, ['Ecuación patrimonial', 'Libro diario', 'Mayorización', 'Balance general']),
    ('Oferta, demanda y elasticidad', 'Lic. Estévez', 15, 2500, ['Curva de demanda', 'Curva de oferta', 'Equilibrio', 'Elasticidad']),
    ('Estadística descriptiva', 'Lic. Estévez', 16, 2300, ['Tablas de frecuencia', 'Medidas de posición', 'Medidas de dispersión', 'Gráficos']),
    ('Sistema cardiovascular', 'Lic. Ramírez', 17, 3100, ['Anatomía del corazón', 'Ciclo cardíaco', 'Circulación', 'Signos vitales']),
    ('Técnicas de enfermería básica', 'Lic. Ramírez', 18, 2800, ['Higiene y confort', 'Control de signos', 'Registro', 'Bioseguridad']),
    ('Algoritmos y estructuras de control', 'Ing. Farías', 19, 2400, ['Variables y tipos', 'Condicionales', 'Ciclos', 'Funciones']),
    ('Arreglos y archivos', 'Ing. Farías', 19, 2300, ['Vectores', 'Matrices', 'Búsqueda y orden', 'Archivos de texto']),
    ('Modelo relacional y SQL', 'Ing. Lorenzón', 20, 2700, ['Entidades y relaciones', 'Normalización', 'Consultas SELECT', 'Joins y agrupaciones']),
    ('Metodologías ágiles: Scrum', 'Ing. Lorenzón', 21, 2500, ['Manifiesto ágil', 'Roles y eventos', 'Product Backlog', 'Historias de usuario']),
    ('Modelo OSI y direccionamiento IP', 'Téc. Bravo', 22, 2600, ['Capas del modelo', 'Protocolos', 'Subredes', 'Diagnóstico de red']),
]

# (id de máquina, problema, prioridad, mantenimiento, resolución, costo)
FALLAS = [
    (1, 'Atasco de papel recurrente en la bandeja 2', 'MEDIA', 'Se revisan rodillos de arrastre', 'Rodillo reemplazado y bandeja calibrada', 45000),
    (1, 'Sale una línea negra en todas las copias', 'ALTA', 'Limpieza de vidrio y cuchilla', 'Se cambió la cuchilla de limpieza del tambor', 62000),
    (1, 'No reconoce el tóner nuevo', 'MEDIA', 'Control de contactos', 'Contactos limpiados, tóner reconocido', 0),
    (2, 'Cabezal tapado: imprime con franjas', 'MEDIA', 'Limpieza profunda de cabezales', 'Cabezal destapado, prueba de color correcta', 18000),
    (2, 'No toma el papel fotográfico', 'BAJA', 'Ajuste de guía', 'Guía de papel ajustada', 0),
    (3, 'La anilladora perfora torcido', 'MEDIA', 'Alineación de peines', 'Peines alineados y lubricados', 12000),
    (3, 'Se traba el motor al perforar', 'ALTA', 'Cambio de correa', 'Correa reemplazada', 38000),
    (4, 'El plotter corta el papel antes de tiempo', 'MEDIA', 'Revisión del sensor', 'Sensor de papel reemplazado', 74000),
    (4, 'Mancha de tinta en el margen derecho', 'MEDIA', 'Limpieza del carro', 'Se limpió el carro y se cambió el absorbente', 41000),
    (5, 'Error de fusor al arrancar', 'ALTA', 'Cambio de lámpara del fusor', 'Fusor reparado, 48 h en observación', 88000),
    (5, 'Ruido fuerte en el alimentador automático', 'BAJA', 'Lubricación', 'Engranaje lubricado', 0),
    (6, 'Colores corridos en las tarjetas', 'ALTA', 'Calibración de registro', 'Registro de color calibrado por el servicio técnico', 56000),
    (6, 'Pide mantenimiento por cantidad de copias', 'BAJA', 'Service programado', 'Service de 50.000 copias realizado', 92000),
    (7, 'El film sale con burbujas', 'MEDIA', 'Control de temperatura', 'Termostato reemplazado', 27000),
    (8, 'La cuchilla no corta parejo', 'MEDIA', 'Afilado de cuchilla', 'Cuchilla afilada y rebatida', 21000),
    (9, 'La plancha no llega a temperatura', 'ALTA', 'Cambio de resistencia', 'Resistencia reemplazada', 34000),
    (10, 'La termoencuadernadora no pega el lomo', 'MEDIA', 'Control de tiempo de calentado', 'Se ajustó el tiempo de fusión', 0),
]

OBSERVACIONES = {
    1: ['Doble faz donde se pueda', 'Abrochado arriba a la izquierda', 'Separar por capítulos', 'Dos juegos iguales', 'Oscurecer un poco, el original está claro', 'Respetar el orden de las hojas'],
    2: ['Archivo enviado por mail', 'Archivo enviado por WhatsApp', 'Imprimir solo las páginas 1 a 40', 'Prueba de color antes de imprimir todo', 'Trae el archivo en pendrive'],
    3: ['Tapa transparente y contratapa negra', 'Espiral negro', 'Espiral blanco', 'Encuadernar en dos tomos', 'Carátula en color'],
    4: ['Lo pasa a buscar a la tarde', 'Para el parcial del viernes', 'Pidió factura a nombre de la cátedra'],
    5: ['Escala 1:100', 'Escala 1:50, respetar grosores', 'Doblar los planos a tamaño A4', 'Entregar enrollado'],
    6: ['Reservado por teléfono'], 7: ['Cortar al ras', 'Dejar margen de 5 mm'],
    8: ['Diseño aprobado por mail', 'Logo en alta enviado por mail', 'Enviar foto de la prueba antes de seguir'],
}
MOTIVOS_PAUSA = ['Falta confirmar el archivo final con el cliente', 'Se espera la reposición de papel', 'El archivo llegó dañado, se pidió de nuevo',
                 'El cliente quiere revisar la prueba de color', 'Se priorizó un trabajo urgente', 'Equipo ocupado con otro pedido']
MOTIVOS_REANUDA = ['El cliente confirmó, se retoma', 'Llegó el material, se retoma', 'Archivo correcto recibido', 'Prueba aprobada, se continúa']
OBS_INICIO = ['Se empieza a imprimir', 'Archivo revisado, en máquina', 'Tomado por el taller', 'Se arma el trabajo', 'En marcha']
OBS_FIN = ['Trabajo terminado y controlado', 'Listo para retirar', 'Terminado, se avisó por WhatsApp', 'Terminado, se avisó por mail', 'Controlado y embolsado']
OBS_ENTREGA = ['Retirado por el cliente', 'Entregado en mostrador', 'Lo retiró un familiar con el número de pedido', 'Retirado por la secretaría', 'Entregado, conforme']
OBS_APRUEBA = ['El cliente aprobó el presupuesto', 'Confirmó por WhatsApp', 'Aprobado por mail, pasa al taller']
OBS_RECHAZA = ['El cliente decidió no avanzar', 'No respondió, presupuesto vencido', 'Eligió hacer menos cantidad en otro pedido']
OBS_CANCELA = ['El cliente canceló antes de empezar', 'Pedido cargado dos veces por error', 'El cliente no envió el archivo']
DEV_REHACER = ['salieron dos hojas en blanco', 'el espiral quedó flojo', 'faltaba el capítulo 3', 'el color no coincide con la prueba', 'hojas cortadas en el margen']
DEV_FINAL = ['el cliente trajo el archivo equivocado y no lo quiere rehacer', 'trabajo entregado fuera de término', 'medidas distintas a las pedidas']
MERMAS = ['Hojas atascadas en la máquina', 'Prueba de color descartada', 'Impresión corrida', 'Corte fuera de escuadra', 'Hojas manchadas con tóner',
          'Perforado torcido', 'Error de configuración doble faz', 'Papel húmedo']
UBICACIONES = ['Estante A1', 'Estante A2', 'Estante A3', 'Estante B1', 'Estante B2', 'Estante B3', 'Estante C1', 'Estante C2', 'Mostrador', 'Planera']
GASTOS = [('Pago a cadete por entrega', 4500, 9000), ('Artículos de limpieza', 8000, 19000), ('Almuerzo del personal', 14000, 26000),
          ('Bidones de agua', 6000, 9500), ('Flete de insumos', 9000, 18000), ('Reposición de cambio en monedas', 5000, 10000)]
OTROS_INGRESOS = [('Venta de papel para reciclar', 6000, 18000), ('Alquiler de vidriera a emprendedora', 15000, 25000)]
DIFERENCIAS = ['Vuelto mal dado', 'Faltante sin identificar, se revisa mañana', 'Sobrante: posible cobro sin registrar', 'Redondeo de cambio', 'Se pagó un cadete y no se anotó']

# ================================================================ ampliación (presentación final)
# Se suma al final de cada lista para no mover los ids que ya usa el guion de la demo.
USUARIOS += [
    ('lorena.vera', 'Lorena', 'Vera', '33555984', 'Cajera', 'Activo', '2024-06-03', 830000, 4),
    ('matias.sanchez', 'Matías', 'Sánchez', '40555995', 'Operario de taller', 'Activo', '2025-09-15', 800000, 2),
    ('rocio.aranda', 'Rocío', 'Aranda', '38556006', 'Diseñadora gráfica', 'Activo', '2024-03-11', 920000, 2),
]

CLIENTES += [
    ('Agustín', 'Ferreira', '44555160', None, 'estudiante', 0, 3, 'Activo'),
    ('Valentina', 'Ríos', '45555161', None, 'estudiante', 0, 3, 'Activo'),
    ('Tobías', 'Herrera', '43555162', None, 'estudiante', 15000, 3, 'Activo'),
    ('Julieta', 'Mansilla', '46555163', None, 'estudiante', 0, 2, 'Activo'),
    ('Benjamín', 'Acuña', '44555164', None, 'estudiante', 0, 2, 'Activo'),
    ('Camila', 'Benítez', '45555165', None, 'estudiante', 0, 2, 'Activo'),
    ('Franco', 'Albornoz', '42555166', None, 'estudiante', 0, 2, 'Activo'),
    ('Lucía', 'Giménez', '46555167', None, 'estudiante', 0, 2, 'Activo'),
    ('Nahuel', 'Ramos', '44555168', None, 'estudiante', 0, 2, 'Activo'),
    ('Sol', 'Medina', '45555169', None, 'estudiante', 10000, 2, 'Activo'),
    ('Emma', 'Sandoval', '46555170', None, 'estudiante', 0, 2, 'Activo'),
    ('Gonzalo', 'Paz', '41555171', None, 'estudiante', 0, 1, 'Desactivado'),
    ('Mónica', 'Leguizamón', '23555172', None, 'docente', 60000, 3, 'Activo'),
    ('Ricardo', 'Fontana', '21555173', None, 'docente', 0, 2, 'Activo'),
    ('Lorena', 'Bazán', '28555174', None, 'docente', 45000, 2, 'Activo'),
    ('Ana María', 'Villar', '20555175', None, 'docente', 0, 2, 'Activo'),
    ('Marcelo', 'Ibarra', '26555176', None, 'docente', 50000, 2, 'Activo'),
    ('Victoria', 'Sosa', '27555177', None, 'judicial', 90000, 3, 'Activo'),
    ('Eduardo', 'Pereyra', '30-70555178-3', 'Estudio Pereyra & Lagos', 'judicial', 260000, 4, 'Activo'),
    ('Gabriela', 'Rinaldi', '30-70555179-4', 'Defensoría Civil N.° 2', 'judicial', 200000, 3, 'Activo'),
    ('Sebastián', 'Toledo', '30-70555180-5', 'Escribanía Toledo', 'judicial', 140000, 2, 'Activo'),
    ('Alicia', 'Moreyra', '30-70555181-6', 'Escuela Primaria N.° 1350 Gral. Belgrano', 'escuela', 300000, 4, 'Activo'),
    ('Carlos', 'Vidal', '30-70555182-7', 'Colegio Técnico del Oeste', 'escuela', 350000, 4, 'Activo'),
    ('Mariela', 'Gauna', '30-70555183-8', 'Jardín Arcoíris', 'escuela', 80000, 2, 'Activo'),
    ('Rubén', 'Ortega', '30-70555184-9', 'Club Atlético Barrio Candioti', 'escuela', 120000, 2, 'Activo'),
    ('Paola', 'Duarte', '30-70555185-0', 'Instituto de Idiomas Speak Up', 'escuela', 100000, 2, 'Activo'),
    ('Daniel', 'Morales', '30-70555186-1', 'Agro Insumos Morales', 'empresa', 240000, 3, 'Activo'),
    ('Fabiana', 'Correa', '30-70555187-2', 'Óptica Visión Clara', 'empresa', 90000, 2, 'Activo'),
    ('Germán', 'Luque', '30-70555188-3', 'Taller Mecánico Luque', 'empresa', 50000, 2, 'Activo'),
    ('Natalia', 'Bruno', '30-70555189-4', 'Cervecería Costa Alta', 'empresa', 150000, 3, 'Activo'),
    ('Javier', 'Peralta', '30-70555190-5', 'Farmacia del Puerto', 'empresa', 120000, 3, 'Activo'),
    ('Celeste', 'Aguirre', '30-70555191-6', 'Veterinaria Patitas', 'empresa', 0, 2, 'Activo'),
    ('Marcos', 'Giordano', '30-70555192-7', 'Giordano Desarrollos Inmobiliarios', 'empresa', 380000, 3, 'Activo'),
    ('Laura', 'Peña', '30-70555193-8', 'Librería El Ateneo Chico', 'mayorista', 180000, 3, 'Activo'),
    ('Hugo', 'Sartori', '30-70555194-9', 'Distribuidora Escolar Sartori', 'mayorista', 220000, 3, 'Activo'),
    ('Ramona', 'Escalante', '15555195', None, 'particular', 0, 2, 'Activo'),
    ('Kevin', 'Luna', '39555196', None, 'particular', 0, 2, 'Activo'),
    ('Florencia', 'Ávila', '36555197', None, 'particular', 20000, 2, 'Activo'),
    ('Alberto', 'Quintana', '14555198', None, 'particular', 0, 1, 'Activo'),
    ('Yamila', 'Ruiz Díaz', '38555199', None, 'particular', 0, 2, 'Activo'),
]

PROVEEDORES += [
    ('Imprimí Insumos', 'Carolina Bassi', 'ventas@imprimiinsumos.test', 2, 'Activo'),
    ('Office Supply Litoral', 'Ana Bertolotti', 'pedidos@officesupply.test', 1, 'Activo'),
    ('Cartonera Santafesina', 'Elsa Romero', 'ventas@cartonerasf.test', 3, 'Activo'),
    ('Textil Sublimable SF', 'Gabriel Ortiz', 'ventas@textilsublimable.test', 7, 'Activo'),
    ('Distribuidora La Costanera', 'Sandra Paz', 'pedidos@lacostanera.test', 4, 'Activo'),
    ('Plásticos y Tarjetas SRL', 'Martín Kessler', 'martin@plastarjetas.test', 7, 'Activo'),
    ('Servicio Técnico Ricoh Litoral', 'Julio Benavídez', 'service@ricohlitoral.test', 6, 'Activo'),
    ('Insumos Plotter Paraná', 'Ricardo Gil', 'ricardo@plotterparana.test', 5, 'Activo'),
    ('Tintas Recargables Santa Fe', 'Mirta Leiva', 'mirta@tintasrecarga.test', 2, 'Activo'),
    ('Mayorista Escolar Sur', 'Inés Carrizo', 'ines@escolarsur.test', 4, 'Desactivado'),
]

UNIDADES += ['Botella', 'Mililitro']          # 10 y 11
INSUMOS += [
    (33, 'Papel A4 80 g premium', 9800, 6200, 12, 2000, 500, 17, 2, 1, 'Activo'),
    (34, 'Papel oficio 75 g', 11200, 2650, 4, 1000, 500, 1, 2, 1, 'Activo'),
    (35, 'Papel carta 75 g', 10400, 380, 0, 500, 500, 6, 2, 1, 'Activo'),                  # bajo
    (36, 'Papel kraft A4 90 g', 9600, 300, 2, 100, 100, 14, 6, 1, 'Activo'),
    (37, 'Papel opalina 180 g A4', 14800, 640, 3, 100, 100, 14, 6, 1, 'Activo'),
    (38, 'Papel vegetal A3', 19800, 45, 0, 50, 50, 14, 6, 1, 'Activo'),                    # bajo
    (39, 'Papel fotográfico glossy A4', 17500, 260, 2, 60, 100, 14, 6, 1, 'Activo'),
    (40, 'Papel bond rollo 61 cm', 31000, 140, 2, 50, 50, 23, 8, 7, 'Activo'),
    (41, 'Tinta Epson negra (botella)', 6500, 420, 6, 140, 70, 24, 10, 11, 'Activo'),
    (42, 'Tinta Epson cian (botella)', 6500, 310, 3, 140, 70, 24, 10, 11, 'Activo'),
    (43, 'Tinta Epson magenta (botella)', 6500, 95, 0, 140, 70, 24, 10, 11, 'Activo'),     # bajo
    (44, 'Tinta Epson amarilla (botella)', 6500, 260, 2, 140, 70, 24, 10, 11, 'Activo'),
    (45, 'Cartucho plotter HP 728 negro', 98000, 2, 1, 1, 1, 23, 5, 3, 'Activo'),
    (46, 'Tóner Ricoh cian', 112000, 2, 1, 1, 1, 22, 4, 3, 'Activo'),
    (47, 'Tambor de imagen Ricoh', 145000, 1, 0, 1, 1, 22, 4, 3, 'Activo'),
    (48, 'Espiral 9 mm', 8100, 180, 2, 50, 100, 3, 4, 3, 'Activo'),
    (49, 'Espiral 14 mm', 10200, 95, 1, 40, 100, 3, 4, 3, 'Activo'),
    (50, 'Espiral 17 mm', 11600, 70, 1, 30, 100, 11, 4, 3, 'Activo'),
    (51, 'Espiral 25 mm', 15400, 18, 0, 25, 50, 11, 4, 3, 'Activo'),                       # bajo
    (52, 'Espiral 40 mm', 21900, 34, 1, 15, 50, 11, 4, 3, 'Activo'),
    (53, 'Espiral 50 mm', 26800, 12, 1, 10, 25, 11, 4, 3, 'Activo'),
    (54, 'Anillo metálico doble 1/4"', 18500, 140, 1, 50, 100, 3, 4, 3, 'Activo'),
    (55, 'Tapa PVC color A4', 13900, 240, 2, 100, 100, 18, 6, 3, 'Activo'),
    (56, 'Contratapa símil cuero A4', 16400, 85, 1, 50, 100, 11, 6, 3, 'Activo'),
    (57, 'Cartón gris 2 mm', 24000, 40, 1, 20, 25, 18, 6, 3, 'Activo'),
    (58, 'Tela para encuadernar', 18000, 22, 1, 10, 10, 18, 8, 7, 'Activo'),
    (59, 'Cola vinílica 1 kg', 7800, 3, 2, 1, 1, 10, 3, 3, 'Activo'),
    (60, 'Vinilo de corte color', 89000, 28, 1, 10, 25, 12, 8, 7, 'Activo'),
    (61, 'Papel transfer textil A4', 15500, 70, 1, 30, 50, 19, 6, 1, 'Activo'),
    (62, 'Remera blanca para sublimar', 62000, 26, 2, 12, 12, 19, 4, 3, 'Activo'),
    (63, 'Mouse pad para sublimar', 36000, 15, 1, 10, 20, 9, 4, 3, 'Activo'),
    (64, 'Gorra blanca para sublimar', 48000, 6, 0, 10, 12, 19, 4, 3, 'Activo'),            # bajo
    (65, 'Llavero acrílico para sublimar', 22000, 85, 1, 30, 50, 9, 6, 3, 'Activo'),
    (66, 'Rompecabezas sublimable A4', 29000, 0, 0, 10, 20, 9, 4, 3, 'Activo'),             # sin stock
    (67, 'Etiquetas autoadhesivas A4', 16900, 120, 1, 50, 100, 14, 6, 1, 'Activo'),
    (68, 'Film para plastificar carnet', 8600, 450, 2, 100, 100, 11, 6, 3, 'Activo'),
    (69, 'Film para plastificar A5', 11200, 160, 1, 50, 100, 11, 6, 3, 'Activo'),
    (70, 'Tarjeta PVC blanca', 26000, 190, 1, 50, 100, 21, 4, 3, 'Activo'),
    (71, 'Ganchos para carpeta', 4200, 600, 3, 200, 100, 10, 4, 3, 'Activo'),
    (72, 'Sobre oficio blanco', 9800, 520, 2, 100, 250, 10, 4, 3, 'Activo'),
    (73, 'Papel calco A4', 7200, 0, 0, 0, 100, 10, 6, 1, 'Desactivado'),
    (74, 'Lámina para retroproyector', 15000, 40, 0, 0, 100, 14, 6, 1, 'Desactivado'),
]

MAQUINAS += [
    (11, 'OPERATIVA', 'Impresora Epson EcoTank L15150 A3'), (12, 'OPERATIVA', 'Cortadora de vinilo Roland GS-24'),
    (13, 'OPERATIVA', 'Prensa térmica para remeras'), (14, 'OPERATIVA', 'Escáner Fujitsu fi-7160'),
    (15, 'OPERATIVA', 'Encuadernadora de tapa dura'), (16, 'OPERATIVA', 'Abrochadora eléctrica'),
]
FALLAS += [
    (11, 'Imprime con rayas horizontales en el cian', 'MEDIA', 'Limpieza de cabezal y alineación', 'Cabezal limpio, patrón de inyectores completo', 0),
    (12, 'La cuchilla no corta el vinilo completo', 'MEDIA', 'Ajuste de presión de corte', 'Cuchilla nueva y presión calibrada', 15000),
    (13, 'La prensa calienta solo de un lado', 'ALTA', 'Revisión de resistencia', 'Resistencia y termostato reemplazados', 52000),
    (14, 'El escáner toma dos hojas juntas', 'BAJA', 'Limpieza de rodillos', 'Rodillos de separación reemplazados', 23000),
    (1, 'Arruga las hojas en la salida doble faz', 'MEDIA', 'Revisión de la unidad dúplex', 'Unidad dúplex ajustada', 0),
    (5, 'Copias con fondo gris', 'MEDIA', 'Limpieza del revelador', 'Revelador cambiado', 47000),
    (15, 'La prensa de lomo no cierra parejo', 'BAJA', 'Ajuste de tornillos de presión', 'Presión nivelada', 0),
    (16, 'Las grapas salen dobladas', 'BAJA', 'Limpieza del cabezal', 'Cabezal de grapado destrabado', 0),
]

CATEGORIAS_PRODUCTO += ['Libros']          # 9
OBSERVACIONES[9] = ['Libro completo, doble faz', 'Anillado aparte', 'Solo los capítulos 1 a 3', 'Para el final de marzo']
PRODUCTOS += [
    (66, 'Fotocopia B/N oficio', 150, 100000, True, 1, 1, {34: 1}, (10, 150), ['judicial', 'empresa', 'docente']),
    (67, 'Impresión B/N A4 80 g premium', 140, 100000, True, 2, 5, {33: 1}, (10, 200), ['empresa', 'judicial', 'docente']),
    (68, 'Impresión color A3 tinta continua', 900, 100000, True, 2, 11, {2: 1, 41: .15, 42: .1, 43: .1, 44: .1}, (2, 30), ['empresa', 'escuela', 'estudiante']),
    (69, 'Impresión color A4 tinta continua', 380, 100000, True, 2, 11, {1: 1, 41: .08, 42: .05, 43: .05, 44: .05}, (4, 80), T),
    (70, 'Foto A4 glossy', 1900, 100000, True, 2, 11, {39: 1, 41: .2, 42: .2, 43: .2, 44: .2}, (1, 12), ['particular', 'estudiante', 'escuela']),
    (71, 'Fotos carnet x4', 1500, 100000, True, 2, 2, {3: 1, 5: .003}, (1, 3), ['particular', 'estudiante']),
    (72, 'Escaneo color a PDF (por hoja)', 160, 9000, False, 2, 14, {}, (5, 80), ['judicial', 'empresa', 'docente', 'estudiante']),
    (73, 'Anillado metálico hasta 100 hojas', 3400, 100000, True, 3, 3, {54: 1, 55: 1, 56: 1}, (1, 3), ['empresa', 'judicial', 'docente']),
    (74, 'Espiralado hasta 80 hojas', 1600, 100000, True, 3, 3, {48: 1, 7: 1, 8: 1}, (1, 5), T),
    (75, 'Espiralado hasta 120 hojas', 2100, 100000, True, 3, 3, {49: 1, 7: 1, 8: 1}, (1, 4), T),
    (76, 'Espiralado hasta 150 hojas', 2400, 100000, True, 3, 3, {50: 1, 7: 1, 8: 1}, (1, 4), T),
    (77, 'Espiralado hasta 250 hojas', 3100, 100000, True, 3, 3, {51: 1, 7: 1, 8: 1}, (1, 2), ['estudiante', 'judicial', 'docente']),
    (78, 'Espiralado hasta 450 hojas', 4800, 100000, True, 3, 3, {52: 1, 55: 1, 56: 1}, (1, 2), ['judicial', 'estudiante']),
    (79, 'Espiralado hasta 550 hojas', 5900, 100000, True, 3, 3, {53: 1, 55: 1, 56: 1}, (1, 1), ['judicial']),
    (80, 'Encuadernación tapa dura (tesis)', 18500, 100000, True, 3, 15, {57: 2, 58: .4, 59: .05}, (1, 3), ['estudiante', 'docente']),
    (81, 'Ploteo plano A2 B/N', 2200, 100000, True, 5, 4, {40: .6}, (1, 12), ['empresa', 'estudiante']),
    (82, 'Ploteo A0 color', 9800, 100000, True, 5, 4, {40: 1.2, 45: .02}, (1, 4), ['empresa']),
    (83, 'Vinilo de corte (metro lineal)', 12500, 100000, True, 5, 12, {60: 1}, (1, 4), ['empresa']),
    (84, 'Letras en vinilo para vidriera', 28000, 100000, True, 8, 12, {60: 2}, (1, 1), ['empresa']),
    (85, 'Remera sublimada', 14500, 100000, True, 8, 13, {62: 1, 27: 2}, (1, 15), ['particular', 'escuela', 'empresa']),
    (86, 'Mouse pad sublimado', 8900, 100000, True, 8, 9, {63: 1, 27: 1}, (1, 6), ['particular', 'empresa']),
    (87, 'Gorra sublimada', 11200, 100000, True, 8, 13, {64: 1, 27: 1}, (1, 4), ['empresa', 'escuela']),
    (88, 'Llavero sublimado', 2600, 100000, True, 8, 9, {65: 1, 27: .25}, (2, 30), ['empresa', 'particular', 'escuela']),
    (89, 'Rompecabezas personalizado', 9500, 100000, True, 8, 9, {66: 1, 27: 1}, (1, 2), ['particular']),
    (90, 'Etiquetas escolares x48', 4200, 100000, True, 8, 2, {67: 2, 5: .004}, (1, 4), ['particular', 'escuela']),
    (91, 'Credencial PVC impresa', 3800, 100000, True, 8, 6, {70: 1}, (5, 60), ['empresa', 'escuela']),
    (92, 'Plastificado A5', 900, 100000, True, 7, 7, {69: 1}, (1, 10), ['escuela', 'particular']),
    (93, 'Certificado en opalina', 950, 100000, True, 2, 6, {37: 1}, (10, 120), ['escuela', 'empresa', 'docente']),
    (94, 'Invitaciones impresas x50', 21500, 100000, True, 2, 6, {37: 25}, (1, 2), ['particular']),
    (95, 'Cuadernillo abrochado A5', 1400, 100000, True, 3, 16, {1: 10, 22: 2}, (5, 100), ['escuela', 'docente']),
    (96, 'Revista institucional A4 color', 5200, 100000, True, 2, 6, {12: 6, 22: 2}, (10, 150), ['escuela', 'empresa']),
    (97, 'Almanaque de escritorio', 6900, 100000, True, 2, 6, {13: 7, 54: 1}, (5, 60), ['empresa']),
    (98, 'Sobres oficio impresos x100', 16800, 100000, True, 2, 5, {72: 100}, (1, 3), ['empresa', 'judicial']),
    (99, 'Carpeta de presentación con solapa', 2900, 100000, True, 2, 6, {13: 2}, (5, 80), ['empresa']),
    (100, 'Stickers en vinilo (plancha A3)', 3600, 100000, True, 8, 12, {60: .4}, (1, 10), ['empresa', 'particular']),
    (101, 'Cuaderno universitario A4 rayado', 4800, 42, False, 6, None, {}, (1, 3), ['mostrador', 'estudiante']),
    (102, 'Block de hojas A4 cuadriculado', 2600, 60, False, 6, None, {}, (1, 3), ['mostrador', 'estudiante']),
    (103, 'Calculadora científica', 18900, 5, False, 6, None, {}, (1, 1), ['mostrador']),
    (104, 'Corrector en cinta', 1700, 33, False, 6, None, {}, (1, 3), ['mostrador']),
    (105, 'Marcadores de colores x12', 5400, 21, False, 6, None, {}, (1, 2), ['mostrador', 'escuela']),
    (106, 'Cinta adhesiva transparente', 900, 88, False, 6, None, {}, (1, 4), ['mostrador']),
    (107, 'Abrochadora metálica', 7600, 7, False, 6, None, {}, (1, 1), ['mostrador', 'empresa']),
    (108, 'Regla 30 cm', 850, 50, False, 6, None, {}, (1, 3), ['mostrador']),
    (109, 'Tijera escolar', 1900, 26, False, 6, None, {}, (1, 2), ['mostrador', 'escuela']),
    (110, 'Plasticola 90 g', 1300, 40, False, 6, None, {}, (1, 3), ['mostrador', 'escuela']),
    (111, 'Lápiz negro HB', 350, 150, False, 6, None, {}, (1, 10), ['mostrador']),
    (112, 'Goma de borrar', 400, 120, False, 6, None, {}, (1, 5), ['mostrador']),
    (113, 'Repuesto de hojas N° 3 x96', 3900, 35, False, 6, None, {}, (1, 3), ['mostrador', 'estudiante']),
    (114, 'Sobre manila oficio', 450, 300, False, 6, None, {}, (1, 20), ['judicial', 'mostrador']),
    (115, 'Pilas AA x2', 1800, 18, False, 6, None, {}, (1, 2), ['mostrador']),
]
MOSTRADOR_EXTRA = [101, 102, 104, 106, 108, 111, 111, 112, 113, 66, 69, 71, 72]
PRIMER_ID_EXTRA = 116          # apuntes y libros nuevos del repositorio

INSTITUCIONES += [
    (8, 'Facultad de Humanidades y Ciencias', 'Universidad'), (9, 'Facultad de Ciencias Médicas', 'Universidad'),
    (10, 'Escuela Secundaria Orientada', 'Secundario'), (11, 'Instituto de Idiomas del Litoral', 'Terciario'),
    (12, 'Facultad de Ciencias Agrarias', 'Universidad'),
]
AREAS += [
    (23, 'Literatura Argentina I', 8), (24, 'Introducción a la Filosofía', 8), (25, 'Historia Argentina', 8),
    (26, 'Anatomía Humana', 9), (27, 'Fisiología', 9), (28, 'Farmacología', 9), (29, 'Lengua y Literatura (5.º año)', 10),
    (30, 'Historia (4.º año)', 10), (31, 'Matemática (3.º año)', 10), (32, 'Inglés I', 11), (33, 'Inglés Técnico', 11),
    (34, 'Botánica', 12), (35, 'Derecho Civil I', 2), (36, 'Derecho Procesal', 2), (37, 'Contabilidad de Costos', 5),
    (38, 'Análisis Matemático II', 1),
]
APUNTES += [
    ('Unidad 3 — Integrales', 'Prof. García', 1, 2600, ['Primitivas', 'Integral definida', 'Métodos de integración', 'Cálculo de áreas']),
    ('Series y sucesiones', 'Prof. Ledesma', 38, 2700, ['Sucesiones numéricas', 'Series geométricas', 'Criterios de convergencia', 'Series de potencias']),
    ('Termodinámica: guía de problemas', 'Prof. Sosa', 2, 2400, ['Temperatura y calor', 'Primer principio', 'Segundo principio', 'Máquinas térmicas']),
    ('Soluciones y estequiometría', 'Ing. Colombo', 6, 2500, ['Concentraciones', 'Diluciones', 'Reacciones químicas', 'Reactivo limitante']),
    ('Persona y capacidad', 'Dra. Montenegro', 35, 3300, ['Persona humana', 'Capacidad de ejercicio', 'Restricciones a la capacidad', 'Atributos de la persona']),
    ('Hechos y actos jurídicos', 'Dra. Montenegro', 35, 3100, ['Hecho jurídico', 'Acto jurídico', 'Vicios de la voluntad', 'Nulidades']),
    ('El proceso de conocimiento', 'Dr. Quaglia', 36, 3500, ['Demanda', 'Contestación', 'Prueba', 'Sentencia']),
    ('Costeo variable y por absorción', 'Cdra. Villar', 37, 2800, ['Costos fijos y variables', 'Punto de equilibrio', 'Costeo variable', 'Costeo por absorción']),
    ('Probabilidad', 'Lic. Estévez', 16, 2400, ['Experimentos aleatorios', 'Probabilidad condicional', 'Variables aleatorias', 'Distribución normal']),
    ('Sistema nervioso', 'Dr. Etchegaray', 26, 3400, ['Neurona', 'Médula espinal', 'Encéfalo', 'Pares craneales']),
    ('Fisiología respiratoria', 'Dra. Benedetti', 27, 3000, ['Mecánica ventilatoria', 'Intercambio gaseoso', 'Transporte de oxígeno', 'Regulación']),
    ('Vías de administración de fármacos', 'Lic. Ramírez', 28, 2600, ['Vía oral', 'Vía parenteral', 'Cálculo de dosis', 'Registro']),
    ('Análisis sintáctico', 'Prof. Albornoz', 29, 1900, ['Sujeto y predicado', 'Modificadores', 'Oraciones compuestas', 'Ejercitación']),
    ('Funciones lineales y cuadráticas', 'Prof. Albornoz', 31, 1800, ['Función lineal', 'Pendiente', 'Función cuadrática', 'Problemas']),
    ('Present simple and continuous', 'Prof. Haller', 32, 1900, ['Affirmative', 'Negative', 'Questions', 'Practice']),
    ('Reading comprehension for IT', 'Prof. Haller', 33, 2100, ['Cognates', 'Word formation', 'Reading strategies', 'Glossary']),
    ('Morfología vegetal', 'Ing. Agr. Vionnet', 34, 2700, ['Raíz', 'Tallo', 'Hoja', 'Flor y fruto']),
    ('Programación orientada a objetos', 'Ing. Farías', 19, 2600, ['Clases y objetos', 'Encapsulamiento', 'Herencia', 'Polimorfismo']),
    ('Pruebas de software', 'Ing. Lorenzón', 21, 2400, ['Niveles de prueba', 'Casos de prueba', 'Pruebas automatizadas', 'Pruebas de aceptación']),
    ('Los presocráticos', 'Lic. Cattáneo', 24, 2200, ['Tales y la escuela de Mileto', 'Heráclito', 'Parménides', 'Los atomistas']),
]

# Libros del repositorio: clásicos de dominio público, textos legales y manuales de cátedra (autores inventados).
# El PDF de la demo es un extracto de muestra, no el libro.
LIBROS = [
    ('Martín Fierro', 'José Hernández', 23, 6800, ['La ida', 'La vuelta', 'Consejos del viejo Vizcacha', 'Payada con el Moreno']),
    ('Facundo. Civilización y barbarie', 'Domingo F. Sarmiento', 25, 8900, ['Aspecto físico de la República', 'Originalidad y caracteres argentinos', 'Vida de Juan Facundo Quiroga', 'Gobierno unitario']),
    ('El matadero', 'Esteban Echeverría', 23, 3200, ['La Cuaresma', 'El matadero', 'El unitario', 'Estudio preliminar']),
    ('Cuentos de amor de locura y de muerte', 'Horacio Quiroga', 29, 7400, ['La gallina degollada', 'El almohadón de pluma', 'A la deriva', 'La insolación']),
    ('Cuentos de la selva', 'Horacio Quiroga', 29, 5200, ['La tortuga gigante', 'Las medias de los flamencos', 'El loro pelado', 'La guerra de los yacarés']),
    ('Los siete locos', 'Roberto Arlt', 23, 9800, ['La angustia', 'El Astrólogo', 'Haffner', 'La farsa']),
    ('El juguete rabioso', 'Roberto Arlt', 23, 7900, ['Los ladrones', 'Los trabajos y los días', 'El rufián melancólico', 'Judas Iscariote']),
    ('Antología poética', 'Alfonsina Storni', 29, 5600, ['La inquietud del rosal', 'Irremediablemente', 'Ocre', 'Mascarilla y trébol']),
    ('La guerra gaucha', 'Leopoldo Lugones', 23, 8200, ['Alerta', 'Juramento', 'Estreno', 'Sorpresa']),
    ('Las fuerzas extrañas', 'Leopoldo Lugones', 23, 6900, ['La lluvia de fuego', 'Los caballos de Abdera', 'Yzur', 'Ensayo de una cosmogonía']),
    ('Amalia', 'José Mármol', 23, 11800, ['Primera parte', 'Segunda parte', 'Tercera parte', 'Notas']),
    ('Juvenilia', 'Miguel Cané', 29, 4900, ['El Colegio Nacional', 'Los profesores', 'Las travesuras', 'La despedida']),
    ('Don Segundo Sombra', 'Ricardo Güiraldes', 29, 7600, ['El encuentro', 'La doma', 'El arreo', 'El regreso']),
    ('Fausto', 'Estanislao del Campo', 23, 3600, ['El encuentro de los paisanos', 'La ópera', 'El pacto', 'Final']),
    ('Ariel', 'José Enrique Rodó', 24, 4200, ['La juventud', 'El ideal', 'La democracia', 'Calibán']),
    ('Discurso del método', 'René Descartes', 24, 4800, ['Primera parte', 'Las reglas del método', 'La moral provisional', 'Pienso, luego existo']),
    ('Apología de Sócrates', 'Platón', 24, 3900, ['La acusación', 'El oráculo de Delfos', 'La defensa', 'La condena']),
    ('El contrato social', 'Jean-Jacques Rousseau', 24, 6400, ['Del pacto social', 'De la soberanía', 'Del gobierno', 'De la religión civil']),
    ('El príncipe', 'Nicolás Maquiavelo', 24, 4700, ['De los principados', 'De las milicias', 'De las cualidades del príncipe', 'Exhortación final']),
    ('Constitución de la Nación Argentina', 'Congreso de la Nación', 3, 3900, ['Preámbulo', 'Declaraciones, derechos y garantías', 'Autoridades de la Nación', 'Gobiernos de provincia']),
    ('Código Civil y Comercial de la Nación', 'Congreso de la Nación', 35, 24500, ['Parte general', 'Relaciones de familia', 'Derechos personales', 'Derechos reales']),
    ('Código Penal de la Nación', 'Congreso de la Nación', 8, 12800, ['Aplicación de la ley penal', 'De las penas', 'Delitos contra las personas', 'Delitos contra la propiedad']),
    ('Código Procesal Civil y Comercial de Santa Fe', 'Legislatura de Santa Fe', 36, 15600, ['Disposiciones generales', 'Juicio ordinario', 'Recursos', 'Ejecución de sentencias']),
    ('Ley de Contrato de Trabajo comentada', 'Dra. Montenegro', 35, 14200, ['Disposiciones generales', 'Del contrato de trabajo', 'De la remuneración', 'De la extinción']),
    ('Manual de Anatomía Humana', 'Dr. Etchegaray', 26, 21800, ['Generalidades', 'Aparato locomotor', 'Esplacnología', 'Neuroanatomía']),
    ('Fisiología: guía de estudio', 'Dra. Benedetti', 27, 16400, ['Fisiología celular', 'Sangre', 'Sistema cardiovascular', 'Sistema renal']),
    ('Farmacología básica para enfermería', 'Lic. Ramírez', 28, 13900, ['Farmacocinética', 'Farmacodinamia', 'Antibióticos', 'Analgésicos']),
    ('Botánica sistemática', 'Ing. Agr. Vionnet', 34, 14600, ['Clasificación', 'Gimnospermas', 'Angiospermas', 'Flora regional']),
    ('Cálculo en varias variables', 'Prof. Ledesma', 38, 17200, ['Funciones de varias variables', 'Derivadas parciales', 'Integrales múltiples', 'Campos vectoriales']),
    ('Costos para la toma de decisiones', 'Cdra. Villar', 37, 15800, ['Conceptos de costo', 'Análisis marginal', 'Presupuesto', 'Casos prácticos']),
    ('English Grammar in Practice', 'Prof. Haller', 32, 12400, ['Tenses', 'Modal verbs', 'Conditionals', 'Reported speech']),
    ('Technical English for IT', 'Prof. Haller', 33, 9800, ['Hardware', 'Software', 'Networks', 'Security']),
    ('Historia argentina contemporánea', 'Prof. Nardi', 25, 18900, ['La Argentina de 1880', 'El radicalismo', 'El peronismo', 'La recuperación democrática']),
    ('Matemática 3: cuadernillo de actividades', 'Prof. Albornoz', 31, 6200, ['Números enteros', 'Ecuaciones', 'Funciones', 'Geometría']),
    ('Historia 4: de la Revolución de Mayo a 1880', 'Prof. Albornoz', 30, 7400, ['La Revolución de Mayo', 'Las guerras de independencia', 'Las autonomías provinciales', 'La organización nacional']),
    ('Introducción a la filosofía', 'Lic. Cattáneo', 24, 11200, ['¿Qué es la filosofía?', 'El problema del conocimiento', 'Ética', 'Filosofía política']),
    ('Ingeniería de software: guía de cátedra', 'Ing. Lorenzón', 21, 13500, ['Procesos de desarrollo', 'Requerimientos', 'Diseño', 'Calidad']),
    ('Bases de datos: ejercicios resueltos', 'Ing. Lorenzón', 20, 9200, ['Modelo entidad-relación', 'Normalización', 'SQL', 'Transacciones']),
    ('Derecho constitucional: manual de cátedra', 'Dra. Ruiz', 3, 22600, ['Teoría constitucional', 'Derechos fundamentales', 'Poderes del Estado', 'Federalismo']),
    ('Derecho procesal civil', 'Dr. Quaglia', 36, 19800, ['Jurisdicción y competencia', 'Las partes', 'Los actos procesales', 'Los recursos']),
]
