"""Genera los datos de la DEMO de GestaPro (Backend/.../resources/demo/datos.sql y sus archivos).

Simula seis meses de trabajo de un centro de copiado respetando las mismas reglas que el sistema: cada pedido tiene su
línea de tiempo, los cobros entran al turno de caja del día, la deuda de cada cliente es la suma de sus movimientos y
los arqueos cierran. Los nombres, documentos y montos son inventados (ver catalogo_demo.py).

Uso:  python docs/demo/generar_datos_demo.py            (solo datos.sql y comprobantes)
      python docs/demo/generar_datos_demo.py --apuntes  (además vuelve a armar los PDF del repositorio; necesita Chrome)

Fechas: se escriben en un calendario ficticio de días hábiles corridos donde HOY es 2026-12-17. Al cargar, datos.sql
las pasa a días reales salteando los domingos, así la demo siempre termina "ayer a la tarde" y hoy arranca con la caja
sin abrir.
"""
import os
import random
import sys
from collections import defaultdict
from datetime import datetime, timedelta, date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalogo_demo import *  # noqa: E402,F403

R = random.Random(20261217)
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
DEMO = os.path.join(RAIZ, 'Backend', 'sistema-gestion-elsur', 'src', 'main', 'resources', 'demo')
HOY = datetime(2026, 12, 17)
DIAS = 150
MIN_DIA, MAX_DIA = 8 * 60 + 15, 19 * 60 + 35          # minutos hábiles del día


# ---------------------------------------------------------------- tiempo
def dt(k, hora, minuto=0):
    return HOY + timedelta(days=k, hours=hora, minutes=minuto, seconds=R.randint(0, 59))


def avanzar(t, minutos):
    """Suma minutos de trabajo: lo que no entra en el día sigue al día siguiente."""
    m = t.hour * 60 + t.minute + minutos
    d = datetime(t.year, t.month, t.day)
    while m > MAX_DIA:
        m = MIN_DIA + (m - MAX_DIA)
        d += timedelta(days=1)
    return d + timedelta(minutes=max(m, MIN_DIA), seconds=R.randint(0, 59))


def k_de(t):
    return (datetime(t.year, t.month, t.day) - HOY).days


# ---------------------------------------------------------------- catálogo
ACTIVOS = [i + 1 for i, u in enumerate(USUARIOS) if u[5] == 'Activo']
CAJEROS = [1, 4, 5, 5, 5, 4, 12, 12]
TALLER = [2, 6, 6, 7, 7, 8, 9, 13, 14]
NOMBRE = {i + 1: f'{u[1]} {u[2]}' for i, u in enumerate(USUARIOS)}

# Repositorio: apuntes (los 26 primeros conservan sus ids de producto) y libros.
DOCUMENTOS = [(a, 'apunte') for a in APUNTES] + [(l, 'libro') for l in LIBROS]


def pid_documento(n):
    return 8 + n if n < 5 else 45 + n - 5 if n < 26 else PRIMER_ID_EXTRA + n - 26


def archivo_documento(n):
    a, tipo = DOCUMENTOS[n]
    return f'demo_apunte_{n + 1:02d}.pdf' if tipo == 'apunte' else f'demo_libro_{n + 1 - len(APUNTES):02d}.pdf'


def paginas_documento(n):
    """Páginas del PDF de demo del documento n (si el archivo no está, 4)."""
    try:
        from pypdf import PdfReader
        return len(PdfReader(os.path.join(DEMO, 'archivos', 'archivos-pedidos', archivo_documento(n))).pages)
    except Exception:
        return 4


# Cada apunte o libro se fotocopia: su receta es una hoja A4 por página (insumo 1) y usa la
# fotocopiadora 1, así al entregar un pedido se descuenta el papel según las páginas.
for n, ((titulo, autor, area, precio, _), tipo) in enumerate(DOCUMENTOS):
    receta = {1: paginas_documento(n)}
    stock_suelto = 999 - R.randint(5, 160)
    if tipo == 'apunte':
        PRODUCTOS.append((pid_documento(n), f'Apunte: {titulo}', precio, stock_suelto, True, 4, 1, receta, (1, 2),
                          ['estudiante'] * 1 + (['docente'] if n % 3 == 0 else [])))
    else:
        PRODUCTOS.append((pid_documento(n), f'Libro: {titulo}', precio, stock_suelto, True, 9, 1, receta, (1, 2),
                          ['estudiante', 'docente'] if n % 2 else ['estudiante']))
PRODUCTOS.sort()
PROD = {p[0]: p for p in PRODUCTOS}
# Productos de apuntes y libros: su receta (papel por página) se agregó después de armar el guion, así que
# la simulación los sigue tratando como antes para no mover los números de pedido que usa el guion.
PIDS_DOCUMENTO = {pid_documento(n) for n in range(len(DOCUMENTOS))}
AUMENTOS = [(-98, 1.10), (-44, 1.08)]


def precio(pid, t):
    v = PROD[pid][2]
    for k, f in AUMENTOS:
        if k_de(t) < k:
            v = v / f
    return round(v / 10) * 10 if v >= 100 else round(v / 5) * 5


PERFIL_CAT = {'estudiante': 1, 'docente': 2, 'judicial': 3, 'mayorista': 4, 'escuela': 5, 'empresa': 6}
POR_PERFIL = {}
for perfil in ['estudiante', 'docente', 'judicial', 'mayorista', 'escuela', 'empresa', 'particular', 'mostrador']:
    POR_PERFIL[perfil] = [p[0] for p in PRODUCTOS if perfil in p[9]]
POR_PERFIL['consumidor'] = [1, 1, 2, 2, 4, 4, 5, 6, 13, 14, 17, 17, 27, 29, 33, 30]
# lo que sale en el mostrador sin hacer pedido
POR_PERFIL['mostrador'] += [1, 1, 1, 1, 2, 2, 17, 17, 4, 4, 29, 27, 44] + [8, 9, 10, 46, 63] + MOSTRADOR_EXTRA


def elegir_items(perfil, t, n=None):
    n = n or R.choices([1, 2, 3, 4], [38, 36, 19, 7])[0]
    items, vistos = [], set()
    for _ in range(n):
        pid = R.choice(POR_PERFIL[perfil])
        if pid in vistos:
            continue
        vistos.add(pid)
        a, b = PROD[pid][8]
        if perfil == 'mostrador':
            b = min(b, 45)
            a = min(a, 3)
        cant = R.randint(a, b) if R.random() < .7 else R.randint(a, max(a, (a + b) // 2))
        items.append((pid, cant, precio(pid, t)))
    return items


# ---------------------------------------------------------------- acumuladores
pedidos, cc = [], defaultdict(list)          # cc[cliente] = [(t, tipo, monto, desc|pedido, método, url)]
caja_suelta, mermas_sueltas, registro, incidencias, compras = [], [], [], [], []


def saldo_cc(cli, t):
    return sum(m if tipo == 'COMPRA' else -m for (x, tipo, m, *_) in cc[cli] if x <= t)


class Pedido:
    def __init__(self, t, cliente, items, emp, estado='PENDIENTE', cuenta=False, obs='', entrega=None, perfil=None, rapida=False):
        self.t, self.cliente, self.items, self.emp, self.estado = t, cliente, items, emp, estado
        self.es_cc, self.es_pres = cuenta, estado == 'PRESUPUESTO'
        self.hist, self.pagos, self.asig, self.mermas = [], [], [(t + timedelta(seconds=1), emp)], []
        self.ubic, self.fin, self.stock, self.rapida, self.ahora = None, None, False, rapida, t
        self.extra_caja = []
        sub = sum(c * p for _, c, p in items)
        desc = 0
        cat = PERFIL_CAT.get(perfil)
        if cat and R.random() < .8:
            desc, nombre = [(d, n) for i, d, n in CATEGORIAS_CLIENTE if i == cat][0]
            obs = f'{obs} (Categoría: {nombre} - {desc}% Desc.)' if rapida else f'{obs} [Descuento aplicado: {desc}% - Cat: {nombre}]'.strip()
        self.obs = obs
        self.total = round(sub * (100 - desc) / 100, 2)
        self.entrega = entrega or t
        pedidos.append(self)
        if cuenta and not self.es_pres:
            self._deuda(t, 'Compra a Cuenta Corriente')

    # -- piezas
    def _ok(self, t):
        return t < HOY

    def pagado(self):
        return round(sum(m for _, m, *_ in self.pagos), 2)

    def _deuda(self, t, texto):
        cc[self.cliente].append((t, 'COMPRA', round(self.total - self.pagado(), 2), (texto, self), None, None))

    def pago(self, t, monto, tipo, inicial=False):
        if not self._ok(t) or monto <= 0:
            return False
        texto = 'Venta Rápida' if self.rapida else ('Seña/Adelanto inicial' if inicial else 'Cobro Pendiente de')
        self.pagos.append((t, round(monto, 2), tipo, texto, R.choice(CAJEROS)))
        if self.es_cc and not inicial:
            cc[self.cliente].append((t, 'PAGO', round(monto, 2), ('Pago / Abono de', self), 'EFECTIVO', None))
        return True

    def cambiar(self, t, nuevo, obs, quien=None):
        if not self._ok(t):
            return False
        self.hist.append((t, self.estado, nuevo, obs, quien or self.emp))
        self.estado, self.ahora = nuevo, t
        if nuevo in ('FINALIZADO', 'ENTREGADO'):
            self.fin, self.stock = t, True
        return True

    def reasignar(self, t, nuevo):
        if self._ok(t) and nuevo != self.emp:
            self.hist.append((t, f'ASIGNADO: {NOMBRE[self.emp]}', f'ASIGNADO: {NOMBRE[nuevo]}', 'Reasignación de operario de taller', R.choice([1, 4])))
            self.asig.append((t, nuevo))
            self.emp, self.ahora = nuevo, t

    def mover(self, t, lugar):
        if self._ok(t) and lugar != (self.ubic or 'Taller'):
            self.hist.append((t, f'UBICACION: {self.ubic or "Taller"}', f'UBICACION: {lugar}', 'Cambio de ubicación del pedido en el local', self.emp))
            self.ubic, self.ahora = lugar, t

    def merma(self, t):
        insumos = [(i, pid) for pid, _, _ in self.items for i in PROD[pid][7] if i not in (4, 5, 20, 21) and pid not in PIDS_DOCUMENTO]
        if self._ok(t) and insumos:
            i, pid = R.choice(insumos)
            self.mermas.append((t, R.randint(1, 3) if PROD[pid][7][i] <= 1 and i != 1 else R.randint(2, 18), R.choice(MERMAS), i, pid, self.emp))

    # -- tramos del recorrido
    def producir(self):
        """Pendiente -> En proceso -> (pausa) -> Finalizado, con reasignaciones, mermas y ubicación."""
        t = self.ahora
        if R.random() < .22:
            t = avanzar(t, R.randint(6, 40))
            self.reasignar(t, R.choice(TALLER))
        t = avanzar(t, R.randint(12, 190))
        if not self.cambiar(t, 'EN PROCESO', R.choice(OBS_INICIO)):
            return False
        if R.random() < .16:
            t = avanzar(t, R.randint(8, 60))
            if not self.cambiar(t, 'PAUSADO', R.choice(MOTIVOS_PAUSA)):
                return False
            t = avanzar(t, R.randint(40, 420))
            if not self.cambiar(t, 'EN PROCESO', R.choice(MOTIVOS_REANUDA)):
                return False
        if R.random() < .10:
            t = avanzar(t, R.randint(5, 30))
            self.merma(t)
        t = avanzar(t, R.randint(15, 240))
        if not self.cambiar(t, 'FINALIZADO', R.choice(OBS_FIN)):
            return False
        if R.random() < .8:
            self.mover(avanzar(t, R.randint(1, 12)), R.choice(UBICACIONES))
        return True

    def entregar(self, espera=None, deja_deuda=False):
        t = avanzar(self.ahora, espera or R.randint(20, 1100))
        falta = round(self.total - self.pagado(), 2)
        if falta > 0 and not self.es_cc and not deja_deuda:
            # a veces paga el saldo en dos medios
            if R.random() < .12 and falta > 8000:
                mitad = round(falta * .5 / 100) * 100
                if self.pago(t - timedelta(minutes=3), mitad, 'EFECTIVO'):
                    self.pago(t - timedelta(minutes=2), falta - mitad, 'TRANSFERENCIA')
            else:
                self.pago(t - timedelta(minutes=2), falta, R.choices(['EFECTIVO', 'TRANSFERENCIA'], [55, 45])[0])
        obs = OBS_ENTREGA if CLIENTE_PERFIL[self.cliente] in ('judicial', 'empresa', 'escuela') else OBS_ENTREGA[:3] + OBS_ENTREGA[4:]
        if not self.cambiar(t, 'ENTREGADO', R.choice(obs), R.choice([2, 9, 5, self.emp])):
            return False
        if falta > 0 and not self.es_cc and deja_deuda:
            self.es_cc = True
            self._deuda(t, 'Entrega con saldo pendiente')
        return True


CLIENTE_PERFIL = {1: 'consumidor'}
CLIENTE_LIMITE = {1: 0}
for n, c in enumerate(CLIENTES):
    CLIENTE_PERFIL[n + 2], CLIENTE_LIMITE[n + 2] = c[4], c[5]
PESOS = [(n + 2, c[6]) for n, c in enumerate(CLIENTES)]
INACTIVOS = {n + 2 for n, c in enumerate(CLIENTES) if c[7] == 'Desactivado'}


def observacion(items):
    if R.random() < .25:
        return ''
    return R.choice(OBSERVACIONES[PROD[R.choice(items)[0]][5]])


def entrega_estimada(t):
    e = avanzar(t, R.choice([180, 240, 360, 480, 700, 1100, 1500, 2100]))
    return e.replace(minute=R.choice([0, 0, 30]), second=0)


# ---------------------------------------------------------------- simulación del día a día
def venta_rapida(t):
    emp = R.choice([2, 2, 9, 9, 5])
    perfil = R.choices([None, 'estudiante', 'docente'], [78, 18, 4])[0]
    p = Pedido(t, 1, elegir_items('mostrador', t), emp, rapida=True, obs='Venta Rápida', perfil=perfil)
    p.pago(t + timedelta(seconds=1), p.total, R.choices(['EFECTIVO', 'TRANSFERENCIA'], [62, 38])[0], inicial=True)
    p.cambiar(t + timedelta(seconds=2), 'VENTA_RAPIDA', 'Cobrada en mostrador, stock descontado', emp)
    p.cambiar(t + timedelta(seconds=4), 'FINALIZADO', p.obs, emp)


DEL_GUION = (6, 7, 8, 34, 40)          # Maciel, Villalba, Sofía Cabrera, Monzón y Oliva


def pedido_normal(t, k):
    if R.random() < .20:
        cli = 1
    else:
        cli = R.choices([c for c, _ in PESOS], [w for _, w in PESOS])[0]
        if cli in INACTIVOS and k > -70:
            cli = 1
        if cli in DEL_GUION and k > -14:          # en el taller solo queda su pedido armado para mostrar
            cli = R.choice([2, 4, 22, 28, 30, 39])
    perfil, limite = CLIENTE_PERFIL[cli], CLIENTE_LIMITE[cli]
    items = elegir_items(perfil, t)
    es_pres = R.random() < (.30 if k > -9 else .13) and cli != 1
    emp = R.choice([8, 8, 6]) if any(PROD[i[0]][5] == 5 for i in items) else R.choice(TALLER)
    total = sum(c * p for _, c, p in items)
    cabe = limite > 0 and saldo_cc(cli, t) + total <= limite * .92
    cuenta = cabe and not es_pres and R.random() < .55
    p = Pedido(t, cli, items, emp, 'PRESUPUESTO' if es_pres else 'PENDIENTE', cuenta, observacion(items), entrega_estimada(t), perfil)

    if es_pres:
        t2 = avanzar(t, R.randint(60, 3300))
        if R.random() < .28:
            p.cambiar(t2, 'CANCELADO', R.choice(OBS_RECHAZA), R.choice([2, 9, 4]))
            return
        if not p.cambiar(t2, 'PENDIENTE', R.choice(OBS_APRUEBA), R.choice([2, 9, 4])):
            return
        p.entrega = entrega_estimada(t2)
        if not cabe:
            p.pago(avanzar(t2, 3), round(p.total * .5 / 100) * 100, R.choice(['EFECTIVO', 'TRANSFERENCIA']), inicial=True)
    elif not cuenta:
        frac = R.choices([0, .3, .5, 1], [16, 22, 34, 28])[0]
        p.pago(t + timedelta(seconds=1), p.total if frac == 1 else round(p.total * frac / 100) * 100,
               R.choices(['EFECTIVO', 'TRANSFERENCIA'], [50, 50])[0], inicial=True)
        if frac == 0 and R.random() < .18:
            p.cambiar(avanzar(t, R.randint(10, 200)), 'CANCELADO', R.choice(OBS_CANCELA), R.choice([2, 9]))
            return

    if not p.producir():
        return
    if R.random() < .01 and -30 < k < -4 and cli != 1:          # nunca lo vinieron a buscar
        return
    deja = cabe and not p.es_cc and R.random() < .5
    if not p.entregar(deja_deuda=deja):
        return
    azar = R.random()
    if azar < .03:
        t = avanzar(p.ahora, R.randint(60, 900))
        if p.cambiar(t, 'PENDIENTE', 'Devolución (Volver a Hacer): ' + R.choice(DEV_REHACER), R.choice([2, 9])):
            p.entrega = entrega_estimada(t)
            if not (p.producir() and p.entregar(espera=R.randint(30, 400))):
                return
    elif azar < .042 and not p.es_cc:
        t = avanzar(p.ahora, R.randint(60, 900))
        if p.cambiar(t, 'DEVUELTO', 'Devolución Final: ' + R.choice(DEV_FINAL), 4):
            p.extra_caja.append((t + timedelta(minutes=4), 'EGRESO', 'EGRESO', 'Devolución de dinero', p.total, 'EFECTIVO'))
    # cobro de lo que quedó en cuenta corriente
    falta = round(p.total - p.pagado(), 2)
    if p.es_cc and falta > 0 and (k < -45 or R.random() < .66):
        t = avanzar(p.ahora, R.randint(1, 12 if k > -60 else 22) * 680)
        if R.random() < .2:
            mitad = round(falta * .5 / 100) * 100
            if p.pago(t, mitad, R.choice(['EFECTIVO', 'TRANSFERENCIA'])):
                p.pago(avanzar(t, R.randint(700, 3000)), falta - mitad, 'TRANSFERENCIA')
        else:
            p.pago(t, falta, R.choices(['EFECTIVO', 'TRANSFERENCIA'], [35, 65])[0])


def ritmo(k):
    """Más trabajo en época de parciales y finales, y un crecimiento suave."""
    base = 10.5 + 3 * (k + DIAS) / DIAS
    if -100 < k < -84 or -24 < k <= -1:
        base *= 1.35
    return max(5, int(R.gauss(base, 2.2)))


for k in range(-DIAS, 0):
    horas = sorted(avanzar(HOY + timedelta(days=k), MIN_DIA + int(R.triangular(0, 660, R.choice([130, 560])))) for _ in range(ritmo(k)))
    for t in horas:
        if R.random() < .34:
            venta_rapida(t)
        else:
            pedido_normal(t, k)
    # caja: gastos y otros ingresos
    if R.random() < .33:
        txt, a, b = R.choice(GASTOS)
        caja_suelta.append((dt(k, R.randint(9, 18), R.randint(0, 59)), 'EGRESO', 'EGRESO', txt, R.randint(a // 500, b // 500) * 500, 'EFECTIVO', R.choice(CAJEROS), None, None))
    if R.random() < .04:
        txt, a, b = R.choice(OTROS_INGRESOS)
        caja_suelta.append((dt(k, R.randint(9, 18), R.randint(0, 59)), 'INGRESO', 'INGRESO', txt, R.randint(a // 500, b // 500) * 500, 'EFECTIVO', R.choice(CAJEROS), None, None))
    if R.random() < .12:
        i = R.choice([1, 1, 2, 7, 8, 12, 18, 30])
        mermas_sueltas.append((dt(k, R.randint(9, 18), R.randint(0, 59)), R.randint(1, 25), R.choice(MERMAS), i, None, R.choice(TALLER)))

# ---------------------------------------------------------------- lo que quedó abierto en el taller al cierre de ayer
def abierto(meta):
    k = {'PENDIENTE': -1, 'EN PROCESO': R.choice([-1, -1, -2]), 'PAUSADO': -2, 'FINALIZADO': R.choice([-2, -2, -3]), 'PRESUPUESTO': R.choice([-1, -2, -3])}[meta]
    t = dt(k, R.randint(9, 15 if meta != 'PENDIENTE' else 18), R.randint(0, 59))
    cli = 1 if meta in ('PENDIENTE', 'EN PROCESO') and R.random() < .2 else R.choices([c for c, _ in PESOS], [w for _, w in PESOS])[0]
    if cli in INACTIVOS or cli in DEL_GUION:
        cli = R.choice([2, 4, 22, 28, 35, 39])
    if cli in DEL_GUION:
        raise ValueError(cli)
    perfil, limite = CLIENTE_PERFIL[cli], CLIENTE_LIMITE[cli]
    items = elegir_items(perfil, t, R.randint(1, 3))
    total = sum(c * p for _, c, p in items)
    de_cotizacion = meta == 'PRESUPUESTO' or (cli != 1 and R.random() < .3)
    cuenta = not de_cotizacion and limite > 0 and saldo_cc(cli, t) + total <= limite * .9 and R.random() < .5
    emp = R.choice([8, 8, 6]) if any(PROD[i[0]][5] == 5 for i in items) else R.choice(TALLER)
    p = Pedido(t, cli, items, emp, 'PRESUPUESTO' if de_cotizacion else 'PENDIENTE', cuenta, observacion(items),
               HOY + (timedelta(hours=R.choice([19, 19, 20]), minutes=30) if R.random() < .3 else timedelta(days=R.randint(1, 3), hours=R.randint(10, 19), minutes=R.choice([0, 30]))), perfil)
    sena = min(p.total, round(p.total * R.choice([.3, .5, .5, 1]) / 100) * 100)
    if meta == 'PRESUPUESTO':
        return
    if de_cotizacion:
        t += timedelta(minutes=R.randint(8, 25))
        p.cambiar(t, 'PENDIENTE', R.choice(OBS_APRUEBA), R.choice([2, 9, 4]))
        p.pago(t + timedelta(minutes=2), sena, 'TRANSFERENCIA', inicial=True)
    elif not cuenta and R.random() < .75:
        p.pago(t + timedelta(seconds=1), min(sena, p.total), R.choice(['EFECTIVO', 'TRANSFERENCIA']), inicial=True)
    if not p.hist or R.random() < .4:
        t += timedelta(minutes=R.randint(4, 18))
        p.reasignar(t, R.choice([x for x in TALLER if x != p.emp]))
    if meta == 'PENDIENTE':
        return
    t += timedelta(minutes=R.randint(10, 50))
    p.cambiar(t, 'EN PROCESO', R.choice(OBS_INICIO))
    if meta == 'EN PROCESO':
        if R.random() < .4:
            p.merma(t + timedelta(minutes=R.randint(4, 20)))
        return
    if meta == 'PAUSADO' or R.random() < .3:
        t = avanzar(t, R.randint(15, 60))
        p.cambiar(t, 'PAUSADO', R.choice(MOTIVOS_PAUSA))
        if meta == 'PAUSADO':
            return
        t = avanzar(t, R.randint(30, 120))
        p.cambiar(t, 'EN PROCESO', R.choice(MOTIVOS_REANUDA))
    t = avanzar(t, R.randint(25, 160))
    p.cambiar(t, 'FINALIZADO', R.choice(OBS_FIN))
    p.mover(t + timedelta(minutes=R.randint(1, 5)), R.choice(UBICACIONES))


for meta, n in [('PENDIENTE', 13), ('EN PROCESO', 7), ('PAUSADO', 3), ('FINALIZADO', 11), ('PRESUPUESTO', 7)]:
    for _ in range(n):
        abierto(meta)

# ---------------------------------------------------------------- casos armados para mostrar en vivo
ESCENAS = []


def escena(nombre, p):
    ESCENAS.append((nombre, p))


def anular_deuda(cli, hasta):
    """Deja al cliente con la deuda indicada: lo que sobra se cobra en un pago del resumen mensual."""
    debe = saldo_cc(cli, HOY)
    if debe > hasta:
        cc_general(cli, dt(-3, 11, R.randint(0, 50)), round(debe - hasta, 2))


def cc_general(cli, t, monto):
    c = CLIENTES[cli - 2]
    metodo = 'TRANSFERENCIA'
    cc[cli].append((t, 'PAGO', monto, 'Pago del resumen mensual', metodo, None))
    caja_suelta.append((t, 'INGRESO', 'COBRO_CTA_CTE', f'Cobro Cta. Cte. - Cliente: {c[0]} {c[1]} (Pago del resumen mensual)', monto, metodo, 5, None, None))


# 1) Presupuesto que se aprueba en vivo y pasa al taller
t = dt(-1, 16, 12)
p = Pedido(t, 6, [(17, 180, precio(17, t)), (15, 2, precio(15, t)), (43, 2, precio(43, t)), (42, 10, precio(42, t))], 2, 'PRESUPUESTO',
           False, 'Expediente en dos cuerpos, foliado y con carátula', HOY + timedelta(days=2, hours=12), 'judicial')
p.mover(dt(-1, 16, 40), 'Mostrador')
escena('Presupuesto para aprobar', p)

# 2) Terminado que, al entregarse, supera el límite de cuenta corriente
t = dt(-3, 9, 41)
p = Pedido(t, 7, [(18, 120, precio(18, t)), (2, 160, precio(2, t)), (13, 8, precio(13, t))], 6, 'PENDIENTE', False,
           'Cuadernillos para reventa, separar por curso', HOY + timedelta(days=-1, hours=18), 'mayorista')
p.pago(t + timedelta(seconds=1), 20000, 'TRANSFERENCIA', inicial=True)
p.reasignar(dt(-3, 10, 5), 7)
p.cambiar(dt(-3, 10, 48), 'EN PROCESO', 'Archivo revisado, en máquina')
p.cambiar(dt(-3, 12, 20), 'PAUSADO', 'Se espera la reposición de papel')
p.cambiar(dt(-2, 9, 15), 'EN PROCESO', 'Llegó el material, se retoma')
p.mermas.append((dt(-2, 10, 2), 12, 'Prueba de color descartada', 12, 18, 7))
p.cambiar(dt(-1, 11, 32), 'FINALIZADO', 'Terminado, se avisó por WhatsApp')
p.mover(dt(-1, 11, 40), 'Estante B2')
escena('Entrega que supera el límite de crédito', p)
debe, tope = saldo_cc(7, HOY), CLIENTE_LIMITE[7]
objetivo = tope - 30000
if debe > objetivo:
    cc_general(7, dt(-3, 11, 20), round(debe - objetivo, 2))
else:
    t = dt(-6, 10, 4)
    q = Pedido(t, 7, [(34, max(1, round((objetivo - debe) / (precio(34, t) * .8))), precio(34, t))], 9, 'PENDIENTE', True, 'Resmas para el local', dt(-5, 12), None)
    q.total = round(q.total * .8, 2)
    q.obs += ' [Descuento aplicado: 20% - Cat: Mayorista]'
    cc[7][-1] = (t, 'COMPRA', q.total, ('Compra a Cuenta Corriente', q), None, None)
    q.cambiar(dt(-6, 10, 30), 'EN PROCESO', 'Se arma el trabajo')
    q.cambiar(dt(-6, 11, 5), 'FINALIZADO', 'Controlado y embolsado')
    q.cambiar(dt(-6, 16, 40), 'ENTREGADO', 'Retirado por el cliente', 2)

# 3) Consumidor final con saldo: el sistema no deja entregarlo hasta cobrar
t = dt(-1, 10, 22)
p = Pedido(t, 1, [(30, 2, precio(30, t)), (4, 12, precio(4, t))], 9, 'PENDIENTE', False, 'Tazas con foto, diseño aprobado por mail',
           HOY + timedelta(days=0, hours=18))
p.pago(t + timedelta(seconds=1), 8000, 'EFECTIVO', inicial=True)
p.cambiar(dt(-1, 11, 5), 'EN PROCESO', 'Tomado por el taller')
p.cambiar(dt(-1, 17, 18), 'FINALIZADO', 'Listo para retirar')
p.mover(dt(-1, 17, 25), 'Mostrador')
escena('Consumidor Final con saldo pendiente', p)

# 4) En proceso con una línea de tiempo larga; al finalizarlo el espiral 12 mm queda por debajo del mínimo
t = dt(-2, 14, 8)
p = Pedido(t, 34, [(2, 150, precio(2, t)), (6, 5, precio(6, t)), (18, 10, precio(18, t))], 2, 'PRESUPUESTO', False,
           'Cinco cuadernillos para los actos de fin de año, carátula en color', HOY + timedelta(days=0, hours=19), 'escuela')
p.cambiar(dt(-2, 15, 30), 'PENDIENTE', 'Aprobado por mail, pasa al taller', 2)
p.pago(dt(-2, 15, 36), 12000, 'TRANSFERENCIA', inicial=True)
p.reasignar(dt(-2, 15, 50), 7)
p.cambiar(dt(-2, 16, 25), 'EN PROCESO', 'Archivo revisado, en máquina')
p.cambiar(dt(-2, 18, 2), 'PAUSADO', 'El cliente quiere revisar la prueba de color')
p.mover(dt(-2, 18, 10), 'Mostrador')
p.cambiar(dt(-1, 9, 48), 'EN PROCESO', 'Prueba aprobada, se continúa')
p.mermas.append((dt(-1, 10, 25), 6, 'Impresión corrida', 1, 2, 7))
p.pago(dt(-1, 12, 15), 8000, 'EFECTIVO')
p.mover(dt(-1, 12, 40), 'Taller')
escena('En proceso con línea de tiempo completa', p)

# 5) Atrasado de ayer, pausado
t = dt(-2, 9, 20)
p = Pedido(t, 40, [(24, 4, precio(24, t)), (23, 3, precio(23, t))], 8, 'PENDIENTE', False, 'Escala 1:50, respetar grosores',
           HOY + timedelta(days=-1, hours=13), 'empresa')
p.pago(t + timedelta(seconds=1), 15000, 'TRANSFERENCIA', inicial=True)
p.cambiar(dt(-2, 11, 0), 'EN PROCESO', 'Tomado por el taller')
p.mover(dt(-2, 11, 30), 'Planera')
p.cambiar(dt(-1, 9, 5), 'PAUSADO', 'El plotter quedó fuera de servicio, se espera al técnico')
escena('Atrasado y pausado por el plotter', p)

# deudas viejas: parte de los clientes pagó el resumen del mes
for cli in [c for c in cc if c not in (6, 7)]:
    s = saldo_cc(cli, HOY)
    if s > CLIENTE_LIMITE[cli] * .75 or (s > 0 and R.random() < .22):
        cc_general(cli, dt(-R.randint(2, 9), R.randint(9, 18), R.randint(0, 59)), round(s * R.choice([.5, .6, 1]), 2))

# Un cliente queda con la cuenta corriente justo en el límite (saldo en rojo en Clientes): el que más
# cerca del tope esté, fuera del guion. Su límite se baja a un número redondo apenas por debajo de lo que
# debe y la diferencia la pagó a cuenta. (Sin usar R, para no mover los pedidos del guion.)
LIMITE_FINAL = dict(CLIENTE_LIMITE)
AL_LIMITE = max((c for c in cc if c not in (6, 7) and c not in DEL_GUION and c not in INACTIVOS
                 and CLIENTE_LIMITE[c] > 0 and saldo_cc(c, HOY) >= 10000),
                key=lambda c: (saldo_cc(c, HOY) / CLIENTE_LIMITE[c], c))
_debe = saldo_cc(AL_LIMITE, HOY)
LIMITE_FINAL[AL_LIMITE] = int(_debe // 5000) * 5000
if _debe > LIMITE_FINAL[AL_LIMITE]:
    cc_general(AL_LIMITE, dt(-2, 10, 5), round(_debe - LIMITE_FINAL[AL_LIMITE], 2))

# Los pedidos que siguen abiertos no pueden arrastrar una entrega prometida muy vieja
abiertos = [p for p in pedidos if p.estado in ('PENDIENTE', 'EN PROCESO', 'PAUSADO')]
armados = {id(p) for _, p in ESCENAS}
atrasados = 0
for p in R.sample([x for x in abiertos if x.estado != 'PENDIENTE' and id(x) not in armados], 3):
    p.entrega = HOY + timedelta(days=-1, hours=R.randint(16, 19))
for p in sorted(abiertos, key=lambda x: x.entrega):
    if p.entrega < HOY and id(p) not in armados:
        atrasados += 1
        p.entrega = (HOY + timedelta(days=-1, hours=R.randint(15, 19))) if atrasados <= 5 else HOY + timedelta(days=R.randint(1, 2), hours=R.randint(11, 19))
for p in pedidos:
    if p.estado == 'FINALIZADO' and not p.rapida and id(p) not in armados:
        if p.cliente == 1:            # que el único Consumidor Final sin retirar sea el del guion
            p.cliente = R.choice([49, 50, 51, 53])
        if k_de(p.t) >= -5:
            p.entrega = HOY + timedelta(days=R.randint(1, 2), hours=R.randint(10, 19))
    if p.estado == 'PENDIENTE' and not p.hist:
        p.reasignar(p.t + timedelta(minutes=9), R.choice([x for x in TALLER if x != p.emp]))
    if p.estado == 'PRESUPUESTO' and p.entrega < HOY:
        p.entrega = HOY + timedelta(days=R.randint(1, 6), hours=R.randint(10, 19))
    if p.estado == 'PRESUPUESTO' and not p.hist:          # algo ya pasó con cada cotización
        e = avanzar(p.t, R.randint(10, 90))
        otro = R.choice([x for x in TALLER if x != p.emp])
        p.reasignar(e, otro)

# ---------------------------------------------------------------- equipos, compras y registro de actividad
for n, (maq, desc, prio, mant, sol, costo) in enumerate(FALLAS):
    k = -DIAS + 6 + n * (DIAS - 20) // len(FALLAS) + R.randint(0, 4)
    rep = dt(k, R.randint(9, 17), R.randint(0, 59))
    m1, res = avanzar(rep, R.randint(60, 500)), avanzar(rep, R.randint(700, 2100))
    inc = [desc, 'RESUELTA', m1, rep, res, costo or None, mant, bool(costo), prio, sol, 4, R.choice(TALLER), R.choice([4, 8]), maq]
    incidencias.append(inc)
    if costo:
        caja_suelta.append((res + timedelta(minutes=9), 'EGRESO', 'EGRESO_MANTENIMIENTO', f'Pago mantenimiento {MAQUINAS[maq - 1][2]}', costo, 'TRANSFERENCIA', 4, inc, None))
    registro.append((rep, 4, 'Maquina', 'estado', maq, 'OPERATIVA', 'FUERA DE SERVICIO'))
    registro.append((res, 4, 'Maquina', 'estado', maq, 'MANTENIMIENTO', 'OPERATIVA'))
incidencias.append(['El film sale arrugado en los bordes', 'MANTENIMIENTO', dt(-2, 10, 30), dt(-3, 17, 12), None, None,
                    'El técnico se llevó el rodillo, lo devuelve esta semana', False, 'MEDIA', None, 4, 7, None, 7])
incidencias.append(['No avanza el papel y marca error de carro', 'PENDIENTE', None, dt(-1, 8, 58), None, None, None, False, 'ALTA', None, None, 8, None, 4])

PROVEE = defaultdict(list)
for i in INSUMOS:
    if i[10] == 'Activo':
        PROVEE[i[7]].append(i)
for k in range(-DIAS + 3, -1, 2):
    prov = R.choice(list(PROVEE))
    elegidos = R.sample(PROVEE[prov], min(len(PROVEE[prov]), R.randint(1, 4)))
    factor = 1 / (1.1 if k < -98 else 1) / (1.08 if k < -44 else 1)
    items = []
    for i in elegidos:
        pu = round(i[2] * factor / 100) * 100
        tope = max(1, min(12 if i[0] in (1, 30) else 3, int(150000 / pu)))
        items.append((i, R.randint(1, tope), pu))
    t = dt(k, R.randint(9, 17), R.randint(0, 59))
    total = sum(c * pu for _, c, pu in items)
    texto = f'Compra Directa: {", ".join(f"{i[1]} (INSUMO) x{c}" for i, c, _ in items)} - Prov: {PROVEEDORES[prov - 1][0]}'
    metodo = 'TRANSFERENCIA' if total > 40000 else 'EFECTIVO'
    compras.append((t, metodo, total, texto[:255], prov, items))
    caja_suelta.append((t, 'EGRESO', 'INSUMOS', texto, total, metodo, R.choice([1, 4]), None, None))
    for i, c, pu in items:
        antes = R.randint(0, 4)
        registro.append((t, R.choice([1, 4]), 'Insumo', 'stockEmpaquetado', i[0], f'{antes}.00', f'{antes + c}.00'))

for k, f in AUMENTOS:
    t = dt(k, 8, 5)
    for p in PRODUCTOS:
        registro.append((t, 1, 'Producto', 'precioBase', p[0], f'{precio(p[0], t - timedelta(days=1)):.2f}', f'{precio(p[0], t):.2f}'))
for n in range(150):
    t = dt(-R.randint(1, DIAS - 2), R.randint(9, 18), R.randint(0, 59))
    tipo = R.choice(['stock', 'stock', 'minimo', 'limite', 'contacto', 'telefono', 'suelto', 'suelto', 'calle', 'prov', 'email'])
    u = R.choice([1, 4, 4, 2, 9])
    if tipo == 'stock':
        p = R.choice([x for x in PRODUCTOS if not x[4] or x[0] in PIDS_DOCUMENTO])
        a = R.randint(2, 30)
        registro.append((t, u, 'Producto', 'stock', p[0], a, a + R.choice([10, 20, 24, 50])))
    elif tipo == 'suelto':
        i = R.choice(INSUMOS[:31])
        a = R.randint(10, 900)
        registro.append((t, u, 'Insumo', 'stockActual', i[0], f'{a}.00', f'{a + i[6]}.00'))
    elif tipo == 'minimo':
        i = R.choice(INSUMOS[:31])
        registro.append((t, u, 'Insumo', 'stockMinimo', i[0], f'{max(1, i[5] // 2)}.00', f'{i[5]}.00'))
    elif tipo == 'prov':
        registro.append((t, u, 'Proveedor', 'contactoNombre', R.randint(1, 14), 'Sin contacto', R.choice(PROVEEDORES)[1]))
    else:
        c = R.randint(2, len(CLIENTES) + 1)
        lim = CLIENTE_LIMITE[c] or 30000
        col = {'limite': ('Cliente', 'limiteCredito', f'{lim * .6:.2f}', f'{lim:.2f}'), 'contacto': ('Cliente', 'condicionDePago', 'Contado', 'Cuenta corriente'),
               'telefono': ('Persona', 'telefono', f'342555{R.randint(1000, 4999)}', f'342555{c:04d}'),
               'calle': ('Direccion', 'calle', R.choice(CALLES), R.choice(CALLES)), 'email': ('Persona', 'email', '', 'contacto@correo.test')}[tipo]
        registro.append((t, u, col[0], col[1], c, col[2], col[3]))
registro += [(dt(-60, 10), 1, 'Cliente', 'estado', 21, 'Activo', 'Desactivado'), (dt(-58, 11), 1, 'Cliente', 'estado', 56, 'Activo', 'Desactivado'),
             (dt(-66, 12), 1, 'Cliente', 'estado', 59, 'Activo', 'Desactivado'), (dt(-35, 9), 1, 'Usuario', 'estado', 10, 'Activo', 'Desactivado'),
             (dt(-120, 9), 1, 'Usuario', 'estado', 9, 'Pendiente', 'Activo'), (dt(-44, 9), 1, 'Usuario', 'salario', 6, '790000.00', '860000.00'),
             (dt(-44, 9, 4), 1, 'Usuario', 'salario', 7, '770000.00', '840000.00'), (dt(-30, 10), 1, 'Proveedor', 'estado', 15, 'Activo', 'Desactivado'),
             (dt(-1, 8, 59), 4, 'Maquina', 'estado', 4, 'OPERATIVA', 'FUERA DE SERVICIO'), (dt(-2, 10, 31), 4, 'Maquina', 'estado', 7, 'FUERA DE SERVICIO', 'MANTENIMIENTO')]
registro = sorted(x for x in registro if str(x[5]) != str(x[6]) and x[0] < HOY)

# ---------------------------------------------------------------- seña y saldo final
# Muchos trabajos se pagan en dos veces: una seña al encargarlos y el resto al retirarlos (o antes, si
# el cliente pasa a pagar). Se arma después de la simulación y con su propio azar (R2), para no mover los
# números de los pedidos del guion. Los pedidos del guion y las cuentas corrientes no se tocan.
R2 = random.Random(20261221)
DEL_GUION_OBJ = {id(p) for _, p in ESCENAS}


def _hora_de(p, estado):
    horas = [h[0] for h in p.hist if h[2] == estado]
    return horas[-1] if horas else None


def _extra(t, monto, texto):
    return (t, round(monto, 2), R2.choices(['EFECTIVO', 'TRANSFERENCIA'], [45, 55])[0], texto, R2.choice(CAJEROS), 'extra')


en_dos = 0
for p in pedidos:
    if p.rapida or p.es_cc or id(p) in DEL_GUION_OBJ or p.cliente in DEL_GUION or p.estado in ('PRESUPUESTO', 'CANCELADO'):
        continue
    if len(p.pagos) == 1 and abs(p.pagado() - p.total) < .01 and p.total >= 3000:
        if R2.random() > {'ENTREGADO': .7, 'DEVUELTO': .7}.get(p.estado, .85):
            continue
        sena = round(p.total * R2.choice([.3, .4, .5]) / 100) * 100
        t0, monto, tipo, texto, cajero = p.pagos[0]
        if not 0 < sena < p.total:
            continue
        if (t0 - p.t).total_seconds() > 600:
            # pagó todo al retirar: el pago queda como saldo final y se agrega la seña del día del encargo
            p.pagos = [_extra(p.t + timedelta(seconds=1), sena, 'Seña/Adelanto inicial'), (t0, round(monto - sena, 2), tipo, texto, cajero)]
        else:
            # pagó todo al encargar: ese pago pasa a ser la seña y el resto se cobra después
            if p.estado in ('ENTREGADO', 'DEVUELTO'):
                t_saldo = (_hora_de(p, 'ENTREGADO') or p.ahora) - timedelta(minutes=2)
            elif p.estado == 'FINALIZADO':
                t_saldo = avanzar(p.fin or p.ahora, R2.randint(20, 500))
            else:
                t_saldo = avanzar(p.ahora, R2.randint(5, 120))
            if t_saldo >= HOY or t_saldo <= t0 + timedelta(minutes=5):
                continue
            p.pagos = [(t0, sena, tipo, 'Seña/Adelanto inicial', cajero), _extra(t_saldo, p.total - sena, 'Cobro Pendiente de')]
        en_dos += 1
    elif p.estado in ('PENDIENTE', 'EN PROCESO', 'PAUSADO', 'FINALIZADO') and 0 < p.pagado() < p.total and R2.random() < .55:
        # pasó a dejar otro pago antes de retirarlo: el resto si ya está terminado, o una parte si sigue en el taller
        falta = round(p.total - p.pagado(), 2)
        monto = falta if p.estado == 'FINALIZADO' else round(falta * .5 / 100) * 100
        t_saldo = avanzar(max(p.ahora, p.pagos[-1][0]), R2.randint(20, 300))
        if monto > 0 and t_saldo < HOY:
            p.pagos.append(_extra(t_saldo, monto, 'Cobro Pendiente de'))
            en_dos += 1

# ---------------------------------------------------------------- numeración por orden cronológico
pedidos.sort(key=lambda p: p.t)
for n, p in enumerate(pedidos):
    p.id = n + 1

filas = defaultdict(list)
comprobantes_img = []

movs = []          # (t, categoría, url, desc, método, monto, tipo, inc, pedido, usuario)
pagos = []
for p in pedidos:
    for pg in sorted(p.pagos, key=lambda x: x[0]):
        t, monto, tipo, texto, cajero = pg[:5]
        url = None
        if len(pg) > 5:          # cobros agregados en "seña y saldo final": azar propio (R2)
            con_foto = tipo == 'TRANSFERENCIA' and k_de(t) >= -21 and R2.random() < .6
        elif tipo == 'TRANSFERENCIA' and not p.rapida and k_de(t) >= -4:
            con_foto = p.estado not in ('ENTREGADO',) or R.random() < .3
        else:
            con_foto = tipo == 'TRANSFERENCIA' and not p.rapida and -21 <= k_de(t) < -4 and R2.random() < .3
        if con_foto:
            url = f'demo_transferencia_{len(comprobantes_img) + 1:02d}.png'
            c = CLIENTES[p.cliente - 2] if p.cliente > 1 else ('Cliente de', 'mostrador')
            comprobantes_img.append((url, monto, f'{c[0]} {c[1]}', p.id))
        pagos.append((t, monto, tipo, url, p.id))
        desc = texto if p.rapida else f'{"Seña/Adelanto inicial -" if texto.startswith("Seña") else texto} Pedido #{p.id}'
        movs.append((t, 'VENTA', url, desc, tipo, monto, 'INGRESO', None, p.id, p.emp if p.rapida else cajero))
    for (t, tm, cat, texto, monto, met) in p.extra_caja:
        movs.append((t, cat, None, f'{texto} - Pedido #{p.id}', met, monto, tm, None, p.id, 5))
for (t, tm, cat, texto, monto, met, usr, inc, ped) in caja_suelta:
    if t < HOY:
        movs.append((t, cat, None, texto, met, monto, tm, inc, ped, usr))
movs.sort(key=lambda m: m[0])
pagos.sort(key=lambda m: m[0])

incidencias.sort(key=lambda i: i[3])
for n, i in enumerate(incidencias):
    i.append(n + 1)

# turnos
turnos = []
for n, k in enumerate(range(-DIAS, 0)):
    del_dia = [m for m in movs if k_de(m[0]) == k]
    ini = 30000 if k >= -98 else 25000
    esperado = ini + sum(m[5] if m[6] == 'INGRESO' else -m[5] for m in del_dia)
    dif, obs, auto = 0, None, k in (-133, -87, -39)
    cierre = HOY + timedelta(days=k, hours=20, minutes=R.randint(2, 28), seconds=R.randint(0, 59))
    if auto:
        cierre = HOY + timedelta(days=k + 1)
        obs = ('Cierre automático a medianoche: la caja quedó abierta y no se hizo el cierre de turno, por lo que no se contó el efectivo '
               '(se registra el monto esperado por el sistema).')
    elif k in (-2, -7, -12) or R.random() < .17:
        dif = {-2: -500, -7: 800, -12: -1000}.get(k) or R.choice([-1, -1, 1]) * R.choice([100, 200, 250, 500, 500, 800, 1000, 1500])
        obs = 'Sobrante: posible cobro sin registrar' if dif > 0 else R.choice(DIFERENCIAS[:2] + DIFERENCIAS[3:])
    turnos.append((n + 1, auto, dif, 'CERRADO', HOY + timedelta(days=k, hours=7, minutes=R.randint(48, 59), seconds=R.randint(0, 59)), cierre,
                   round(esperado, 2), ini, round(esperado + dif, 2), obs, R.choice([5, 5, 5, 4, 1])))

# ---------------------------------------------------------------- filas
F = filas
for a in AREAS:
    F['area_curso'].append(a)
F['categoria_cliente'] = [(i, d, n) for i, d, n in CATEGORIAS_CLIENTE]
F['categoria_producto'] = [(n + 1, c) for n, c in enumerate(CATEGORIAS_PRODUCTO)]
F['institucion'] = INSTITUCIONES
F['maquina'] = [(i, e == 'OPERATIVA', e, n) for i, e, n in MAQUINAS]  # disponible solo si está operativa
F['rol'] = ROLES
F['rol_permiso'] = [(p, r) for r, ps in PERMISOS_ROL.items() for p in ps]
F['permiso'] = list(enumerate(['Panel Principal', 'Crear Pedido', 'Pedidos Pendientes', 'Historial de Pedidos', 'Caja', 'Repositorio Digital',
                               'Equipos / Máquinas', 'Insumos', 'Productos', 'Clientes', 'Proveedores', 'Informes', 'Matriz de Permisos',
                               'Gestión de Usuarios', 'Historial de Actividad', 'Configuración', 'Compra de Insumos'], 1))
F['tipo_documento'] = [(1, 'DNI'), (2, 'CUIT'), (3, 'CUIL'), (4, 'Pasaporte')]
F['tipo_persona'] = [(1, 'Física'), (2, 'Jurídica')]
F['tipo_proveedor'] = list(enumerate(TIPOS_PROVEEDOR, 1))
F['unidad_medida'] = list(enumerate(UNIDADES, 1))


def direccion():
    n = len(F['direccion']) + 1
    piso, depto = (str(R.randint(1, 9)), R.choice('ABCD')) if R.random() < .25 else (None, None)
    ciudad, cp = R.choices([('Santa Fe', '3000'), ('Santo Tomé', '3016'), ('San José del Rincón', '3001')], [88, 8, 4])[0]
    F['direccion'].append((n, R.choice(CALLES), ciudad, cp, depto, str(R.randint(100, 5900)), 'Argentina', piso, 'Santa Fe'))
    return n


def mail(nombre, apellido):
    t = f'{nombre}.{apellido}'.lower()
    return ''.join({'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ñ': 'n', 'ü': 'u', ' ': ''}.get(x, x) for x in t) + '@correo.test'


# La clave de las cuentas nuevas es la misma que ya usa la cuenta de operario de la demo (hash y copia cifrada)
CUENTAS = {}
F['persona'].append((1, 'Final', None, 'Consumidor', '99999999', None, None, 1, 1))
for n, u in enumerate(USUARIOS):
    F['persona'].append((n + 2, u[2], mail(u[1], u[2]), u[1], u[3], f'3425550{n + 10:03d}', direccion(), 1, 1))
    F['empleado'].append((n + 1, u[4], u[5], date.fromisoformat(u[6]), u[7], n + 2))
base = len(USUARIOS) + 2
F['cliente'].append((1, 'Contado', 'Activo', 0, 'N/A', 'Consumidor Final', 0, 1))
for n, c in enumerate(CLIENTES):
    empresa = c[3] is not None
    F['persona'].append((base + n, c[1], mail(c[0], c[1]), c[0], c[2], f'3425551{n + 100:03d}', direccion(), 2 if empresa else 1, 2 if empresa else 1))
    saldo = round(saldo_cc(n + 2, HOY - timedelta(seconds=1)), 2)
    F['cliente'].append((n + 2, 'Cuenta corriente' if c[5] else 'Contado', c[7], LIMITE_FINAL[n + 2], f'{c[0]} {c[1]}'[:30], c[3] or f'{c[0]} {c[1]}', saldo, base + n))
for n, p in enumerate(PROVEEDORES):
    F['proveedor'].append((n + 1, p[1], p[2], p[4], p[0], direccion(), p[3]))
for i in INSUMOS:
    F['insumo'].append((i[0], i[10], i[6], i[1], i[2], i[3], i[4], i[5], i[7], i[8], i[9]))
# Dos productos dados de baja (para que el filtro "Desactivado" de Productos muestre algo): los que
# menos se vendieron en los últimos 60 días, sin pedidos abiertos y que no son apuntes ni libros.
_ventas = defaultdict(int)
_en_cola = set()
for _p in pedidos:
    for _pid, _c, _ in _p.items:
        if _p.t >= HOY - timedelta(days=60):
            _ventas[_pid] += 1
        if _p.estado in ('PENDIENTE', 'EN PROCESO', 'PAUSADO', 'PRESUPUESTO', 'FINALIZADO'):
            _en_cola.add(_pid)
PROD_DESACTIVADOS = set(sorted((p[0] for p in PRODUCTOS if p[0] not in PIDS_DOCUMENTO and p[0] not in _en_cola),
                               key=lambda pid: (_ventas[pid], pid))[:2])
for p in PRODUCTOS:
    F['producto'].append((p[0], 'Desactivado' if p[0] in PROD_DESACTIVADOS else 'Activo', p[1], p[2], p[3], p[4], p[5], p[6]))
    for ins, cant in p[7].items():
        F['producto_insumo'].append((cant, ins, p[0]))
def paginas(ruta):
    try:
        from pypdf import PdfReader
        return len(PdfReader(ruta).pages)
    except Exception:
        return 4


for n, (a, tipo) in enumerate(DOCUMENTOS):
    archivo = archivo_documento(n)
    ruta = os.path.join(DEMO, 'archivos', 'archivos-pedidos', archivo)
    tam = os.path.getsize(ruta) if os.path.exists(ruta) else 40000
    desc = (f'Apunte de cátedra: {", ".join(a[4][:3]).lower()}.' if tipo == 'apunte'
            else f'Libro completo para fotocopiar. Incluye: {", ".join(a[4][:3]).lower()}.')
    subido = dt(-DIAS + (n * (DIAS - 3)) // len(DOCUMENTOS), 10, n % 60)
    nombre = ''.join(c for c in a[0].replace(' ', '_') if c.isalnum() or c in '_-') + '.pdf'
    F['documento_digital'].append((n + 1, a[1], paginas(ruta), desc, 'Activo', subido,
                                   nombre, tam, 'PDF', a[0], archivo, a[2], pid_documento(n)))

hist, asig, mer = [], [], list(mermas_sueltas)
mer = [(t, c, d, i, None, pid, u) for t, c, d, i, pid, u in mer]
for p in pedidos:
    F['pedido'].append((p.id, p.es_cc, p.es_pres, p.estado, p.t, p.entrega, p.fin, p.pagado(), p.total, p.obs, p.stock, p.ubic, p.cliente))
    for pid, cant, pu in p.items:
        F['detalle_pedido'].append((len(F['detalle_pedido']) + 1, cant, pu, cant * pu, p.id, pid))
    hist += [(t, a, b, o, p.id, u) for t, a, b, o, u in p.hist]
    asig += [(t, e, p.id) for t, e in p.asig]
    mer += [(t, c, d, i, p.id, pid, u) for t, c, d, i, pid, u in p.mermas]
for n, (t, a, b, o, pid, u) in enumerate(sorted(hist)):
    F['historial_estado_pedido'].append((n + 1, a, b, t, o, None, pid, u))
for n, (t, e, pid) in enumerate(sorted(asig)):
    F['asignacion_pedido'].append((n + 1, t, e, pid))
for n, (t, c, d, i, ped, pid, u) in enumerate(sorted(mer, key=lambda x: x[0])):
    F['mermas'].append((n + 1, c, d, t, i, ped, pid, u))
for n, (t, monto, tipo, url, pid) in enumerate(pagos):
    F['comprobante_pago'].append((n + 1, t, monto, tipo, url, pid))
for n, m in enumerate(movs):
    inc = m[7][-1] if m[7] else None
    desc = f'{m[3]} (Incidencia #{inc})' if inc else m[3]
    F['movimientos_caja'].append((n + 1, m[1], m[2], desc, m[0], m[4], m[5], m[6], inc, m[8], k_de(m[0]) + DIAS + 1, m[9]))
F['turno'] = turnos
todos_cc = sorted(((x[0], cli, x) for cli in cc for x in cc[cli] if x[0] < HOY), key=lambda x: (x[0], x[1]))
for n, (t, cli, (_, tipo, monto, desc, metodo, url)) in enumerate(todos_cc):
    texto = desc if isinstance(desc, str) else f'{desc[0]} {"- " if tipo == "COMPRA" else ""}Pedido #{desc[1].id}'
    F['movimiento_cuenta_corriente'].append((n + 1, url, texto, t, metodo or 'EFECTIVO', monto, tipo, cli))
for i in incidencias:
    F['incidencia'].append((i[14], i[0], i[1], i[2], i[3], i[4], i[5], i[6], i[7], i[8], i[9], i[10], i[11], i[12], i[13]))
for n, (t, met, total, texto, prov, items) in enumerate(compras):
    F['compra_proveedor'].append((n + 1, t, met, total, texto, prov))
    for i, c, pu in items:
        F['detalle_compra_insumo'].append((len(F['detalle_compra_insumo']) + 1, c, c * i[6], i[6], pu, n + 1, i[0], None))
for n, (t, u, tabla, col, rid, a, b) in enumerate(registro):
    F['registro_actividad'].append((n + 1, 'UPDATE', col, f'"{a}"', f'"{b}"', t, rid, tabla, u))
# solo los respaldos que existen como archivo (si no, el botón de descargar falla)
for n, archivo in enumerate(sorted(os.listdir(os.path.join(DEMO, 'archivos', 'respaldos')))):
    tam = os.path.getsize(os.path.join(DEMO, 'archivos', 'respaldos', archivo)) / 1024
    F['respaldos_log'].append((n + 1, dt(-9 + 7 * n, 13, 5 + n), archivo, f'{tam:.2f} KB'.replace('.', ','), 'Contingencia Local', 'Respaldo automático'))


# ---------------------------------------------------------------- escritura de datos.sql
def lit(v):
    if v is None:
        return 'NULL'
    if v is True or v is False:
        return 'true' if v else 'false'
    if isinstance(v, float):
        return f'{v:.4f}'.rstrip('0').rstrip('.')
    if isinstance(v, int):
        return str(v)
    if isinstance(v, datetime):
        return f"'{v:%Y-%m-%d %H:%M:%S}'"
    if isinstance(v, date):
        return f"'{v.isoformat()}'"
    return "'" + str(v).replace("'", "''") + "'"


ruta_sql = os.path.join(DEMO, 'datos.sql')
actual = open(ruta_sql, encoding='utf-8').read()
cuentas_viejas = actual[actual.index('INSERT INTO public.usuario VALUES'):]
cuentas_viejas = [f.strip().rstrip(',;')[1:-1].split(', ') for f in cuentas_viejas.split(';')[0].split('\n')[1:]]
for n, u in enumerate(USUARIOS):
    vieja = cuentas_viejas[n] if n < 3 else cuentas_viejas[1]
    F['usuario'].append((n + 1, vieja[1].strip("'"), u[0], vieja[3].strip("'"), n + 2, u[8]))

sin_ruido = [ln for ln in actual.split('\n') if not (ln.startswith('-- ') or ln == '--')]
limpio = '\n'.join(sin_ruido)
esquema = limpio[limpio.index('DROP TABLE'):limpio.index('INSERT INTO public.')].rstrip()
cola = limpio[limpio.index('ALTER TABLE ONLY', limpio.index('SELECT pg_catalog.setval')):]
corte = min(x for x in (cola.find('UPDATE public.'), cola.find('DROP TABLE IF EXISTS public.demo_calendario'), cola.find('RESET ALL')) if x > 0)
cola = cola[:corte].rstrip()
while '\n\n\n' in esquema + cola:
    esquema, cola = esquema.replace('\n\n\n', '\n\n'), cola.replace('\n\n\n', '\n\n')

ORDEN = [ln.split('public.')[1].split(' ')[0] for ln in esquema.split('\n') if ln.startswith('CREATE TABLE')]
FECHAS = {
    'asignacion_pedido': ['fecha_asignacion'], 'compra_proveedor': ['fecha'], 'comprobante_pago': ['fecha_carga'], 'documento_digital': ['fecha_subida'],
    'historial_estado_pedido': ['fecha_cambio'], 'incidencia': ['fecha_mantenimiento', 'fecha_reporte', 'fecha_resolucion'], 'mermas': ['fecha_merma'],
    'movimiento_cuenta_corriente': ['fecha'], 'movimientos_caja': ['fecha'], 'pedido': ['fecha_creacion', 'fecha_entrega_estimada', 'fecha_finalizacion'],
    'registro_actividad': ['fecha'], 'respaldos_log': ['fecha_hora'], 'turno': ['fecha_apertura', 'fecha_cierre'],
}
with open(ruta_sql, 'w', encoding='utf-8', newline='\n') as f:
    w = f.write
    w('-- Datos de la DEMO de GestaPro (perfil "demo"): seis meses de trabajo inventados, con volumen de uso real.\n'
      '-- NO editar a mano: lo genera docs/demo/generar_datos_demo.py.\n'
      '-- Se carga cada vez que arranca el servidor de la demo y todas las madrugadas: se borran las tablas, se vuelven a\n'
      '-- crear con los datos y se pasan las fechas a días reales (hoy = 17/12/2026 del calendario ficticio).\n\n')
    w(esquema + '\n\n')
    for tabla in ORDEN:
        datos = F[tabla]
        for d in range(0, len(datos), 400):
            w(f'INSERT INTO public.{tabla} VALUES\n\t' + ',\n\t'.join('(' + ', '.join(lit(v) for v in fila) + ')' for fila in datos[d:d + 400]) + ';\n')
        w('\n')
    for ln in esquema.split('\n'):
        if 'SEQUENCE NAME' in ln:
            sec = ln.split('public.')[1].strip()
            tabla = max((x for x in ORDEN if sec.startswith(x + '_')), key=len)
            tope = max((x[0] for x in F[tabla]), default=0)
            w(f"SELECT pg_catalog.setval('public.{sec}', {tope or 1}, {'true' if tope else 'false'});\n")
    w('\n' + cola + '\n\n')
    hoy = "(timezone('America/Argentina/Buenos_Aires', now()))::date"
    w('-- Fechas al día. El calendario ficticio son días hábiles corridos: acá se lo pasa a días reales salteando los domingos.\n'
      'DROP TABLE IF EXISTS public.demo_calendario;\n'
      'CREATE TABLE public.demo_calendario (ficticia date PRIMARY KEY, dia date NOT NULL);\n'
      f"INSERT INTO public.demo_calendario SELECT DATE '{HOY:%Y-%m-%d}' - (row_number() OVER (ORDER BY d DESC))::int, d::date\n"
      f"  FROM generate_series({hoy} - 400, {hoy} - 1, INTERVAL '1 day') d WHERE extract(dow FROM d) <> 0;\n"
      f"INSERT INTO public.demo_calendario VALUES (DATE '{HOY:%Y-%m-%d}', {hoy});\n"
      f"INSERT INTO public.demo_calendario SELECT DATE '{HOY:%Y-%m-%d}' + (row_number() OVER (ORDER BY d))::int, d::date\n"
      f"  FROM generate_series({hoy} + 1, {hoy} + 60, INTERVAL '1 day') d WHERE extract(dow FROM d) <> 0;\n")
    for tabla, columnas in FECHAS.items():
        w(f'UPDATE public.{tabla} SET ' + ', '.join(
            f'{c} = (SELECT dia FROM public.demo_calendario WHERE ficticia = {c}::date) + {c}::time' for c in columnas) + ';\n')
    w("UPDATE public.turno SET fecha_cierre = fecha_apertura::date + INTERVAL '1 day' WHERE cierre_automatico;\n"
      'DROP TABLE public.demo_calendario;\n\nRESET ALL;\n')


# ---------------------------------------------------------------- comprobantes (PNG)
def imagenes():
    from PIL import Image, ImageDraw, ImageFont
    carpeta = os.path.join(DEMO, 'archivos', 'comprobantes')
    for viejo in os.listdir(carpeta):
        os.remove(os.path.join(carpeta, viejo))
    fb = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', s)      # noqa: E731
    fr = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', s)       # noqa: E731
    for n, (url, monto, quien, pid) in enumerate(comprobantes_img):
        im = Image.new('RGB', (600, 860), '#f4f2fc')
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 600, 150), fill='#5b3fa8')
        d.text((40, 42), 'Comprobante de transferencia', font=fb(32), fill='white')
        d.text((40, 92), 'Documento de demostración', font=fr(21), fill='#d9cffa')
        d.ellipse((255, 190, 345, 280), fill='#2fb37c')
        d.line((278, 236, 296, 254, 325, 216), fill='white', width=9)
        texto = '$ ' + f'{monto:,.2f}'.replace(',', '#').replace('.', ',').replace('#', '.')
        d.text((300, 330), texto, font=fb(48), fill='#241a45', anchor='mm')
        for j, (a, b) in enumerate([('Origen', quien), ('Destino', 'El Sur Centro de Copiado'), ('Concepto', f'Pedido #{pid}'), ('Operación', f'DEMO-{104200 + n * 37}')]):
            y = 420 + j * 82
            d.text((50, y), a, font=fr(23), fill='#6b6385')
            d.text((550, y), b, font=fb(22), fill='#241a45', anchor='ra')
            d.line((50, y + 48, 550, y + 48), fill='#dcd6ee', width=2)
        im.quantize(32).save(os.path.join(carpeta, url), optimize=True)


# ---------------------------------------------------------------- apuntes del repositorio (PDF)
def apuntes_pdf():
    from playwright.sync_api import sync_playwright
    carpeta = os.path.join(DEMO, 'archivos', 'archivos-pedidos')
    for viejo in os.listdir(carpeta):
        os.remove(os.path.join(carpeta, viejo))
    areas = {a[0]: a for a in AREAS}
    inst = {i[0]: i[1] for i in INSTITUCIONES}
    with sync_playwright() as pw:
        nav = pw.chromium.launch(channel='chrome')
        pag = nav.new_page()
        for n, ((titulo, autor, area, _, temas), tipo) in enumerate(DOCUMENTOS):
            if tipo == 'libro':
                libro_pdf(pag, n, titulo, autor, areas[area][1], temas, os.path.join(carpeta, archivo_documento(n)))
                continue
            hojas = ''
            for j in range(0, 4, 2):
                hojas += '<section>' + ''.join(
                    f'<h2>{j + x + 1}. {t}</h2><p>En esta sección se presenta <b>{t.lower()}</b> dentro de la unidad «{titulo}». Se parte de las ideas previas del '
                    f'grupo, se introduce el vocabulario específico y se cierra con un ejemplo resuelto en clase.</p><ul><li>Conceptos principales y su relación con el tema anterior.</li>'
                    f'<li>Ejemplo guiado paso a paso.</li><li>Errores frecuentes y cómo evitarlos.</li></ul><div class="nota">Para pensar: ¿en qué situación concreta usarías {t.lower()}?</div>'
                    for x, t in enumerate(temas[j:j + 2])) + '</section>'
            actividades = ''.join(f'<li>Explicá con tus palabras qué entendés por {t.lower()} y dá un ejemplo propio.<div class="lin"></div><div class="lin"></div></li>' for t in temas)
            pag.set_content(f'''<style>@page{{size:A4;margin:22mm 20mm}}body{{font:12.5pt/1.55 Georgia;color:#222}}section,.act{{break-before:page}}
              .tapa{{height:240mm;display:flex;flex-direction:column;justify-content:center;border-left:8px solid #8e45e0;padding-left:14mm}}
              h1{{font:700 30pt/1.15 "Segoe UI";margin:0 0 8mm}}h2{{font:600 16pt "Segoe UI";color:#5b2aa0}}.sub{{font:13pt "Segoe UI";color:#555}}
              .nota{{background:#f3ecfb;padding:4mm 6mm;border-radius:2mm;margin:5mm 0}}.lin{{border-bottom:1px solid #bbb;height:8mm}}</style>
              <div class="tapa"><h1>{titulo}</h1><div class="sub">{areas[area][1]} · {inst[areas[area][2]]}</div><div class="sub">{autor}</div>
              <div class="sub" style="margin-top:10mm">Apunte de demostración de GestaPro</div></div>{hojas}<div class="act"><h2>Actividades</h2><ol>{actividades}</ol></div>''')
            pag.pdf(path=os.path.join(carpeta, f'demo_apunte_{n + 1:02d}.pdf'), prefer_css_page_size=True)
        nav.close()


def libro_pdf(pag, n, titulo, autor, materia, capitulos, ruta):
    parrafo = ('Texto de muestra de la demo de GestaPro. En el local, este archivo es el libro completo que se fotocopia o se imprime a '
               'pedido; acá solo se incluye un extracto para que el repositorio tenga algo que mostrar. ')
    caps = ''.join(f'<section><div class="num">Capítulo {i + 1}</div><h2>{c}</h2><p>{parrafo * 2}</p><p>{parrafo}</p>'
                   f'<p class="pie">{titulo} · {autor}</p></section>' for i, c in enumerate(capitulos))
    indice = ''.join(f'<li><span>{c}</span><span>{(i + 1) * 23 - 10}</span></li>' for i, c in enumerate(capitulos))
    color = ['#5b2aa0', '#1f6f5c', '#8a3b12', '#1d4e89', '#7a1f3d'][n % 5]
    pag.set_content(f"""<style>@page{{size:A5;margin:16mm 14mm}}body{{font:11pt/1.6 Georgia;color:#222}}section,.ind{{break-before:page}}
      .tapa{{height:178mm;background:{color};color:#fff;padding:14mm 10mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between}}
      h1{{font:700 24pt/1.15 "Segoe UI";margin:0}}.aut{{font:13pt "Segoe UI";opacity:.9}}.mat{{font:10pt "Segoe UI";opacity:.8}}
      h2{{font:600 15pt "Segoe UI";color:{color};margin:2mm 0 5mm}}.num{{font:10pt "Segoe UI";color:#777;text-transform:uppercase;letter-spacing:1px}}
      .ind li{{display:flex;justify-content:space-between;border-bottom:1px dotted #aaa;padding:2mm 0}}.ind ol{{padding-left:5mm}}.pie{{font:8pt "Segoe UI";color:#999;margin-top:10mm}}</style>
      <div class="tapa"><div class="mat">{materia}</div><div><h1>{titulo}</h1><div class="aut">{autor}</div></div><div class="mat">Extracto de demostración · GestaPro</div></div>
      <div class="ind"><h2>Índice</h2><ol>{indice}</ol></div>{caps}""")
    pag.pdf(path=ruta, prefer_css_page_size=True)


if '--apuntes' in sys.argv:
    apuntes_pdf()
imagenes()

# ---------------------------------------------------------------- resumen
from collections import Counter  # noqa: E402
print({t: len(F[t]) for t in ORDEN})
print(Counter(p.estado for p in pedidos))
ing, egr = sum(m[5] for m in movs if m[6] == 'INGRESO'), sum(m[5] for m in movs if m[6] == 'EGRESO')
print(f'ingresos {ing:,.0f}  egresos {egr:,.0f}  comprobantes con imagen {len(comprobantes_img)}')
vivos = [p for p in pedidos if p.estado in ('PENDIENTE', 'EN PROCESO', 'PAUSADO')]
print('cola:', Counter(p.estado for p in pedidos if not p.rapida and p.estado != 'ENTREGADO'))
print('pedidos pagados en dos veces (agregados):', en_dos, ' cobros por pedido (en cola / historial):',
      Counter(len(p.pagos) for p in pedidos if not p.rapida and p.estado in ('PENDIENTE', 'EN PROCESO', 'PAUSADO', 'FINALIZADO')),
      Counter(len(p.pagos) for p in pedidos if not p.rapida and p.estado in ('ENTREGADO', 'DEVUELTO')))
print('pagados de más:', [p.id for p in pedidos if p.pagado() > p.total + .01], ' medios:', Counter('pagado' if p.pagado() >= p.total else 'parcial' if p.pagado() else 'sin pagos' for p in pedidos if not p.rapida))
print('atrasados', sum(p.entrega < HOY for p in vivos), 'para hoy', sum(k_de(p.entrega) == 0 for p in vivos), 'vivos', len(vivos))
consumo = defaultdict(float)
for p in vivos:
    for pid, c, _ in p.items:
        for i, q in PROD[pid][7].items():
            consumo[i] += q * c
print('insumos que no alcanzan para la cola:', [(i[1], i[3], consumo[i[0]]) for i in INSUMOS if consumo[i[0]] > i[3]])
deben = [(c[5], c[3], c[6]) for c in F['cliente'] if c[6] > 0]
print('productos desactivados:', [(pid, PROD[pid][1], _ventas[pid]) for pid in PROD_DESACTIVADOS])
print('cliente al límite:', AL_LIMITE, saldo_cc(AL_LIMITE, HOY), LIMITE_FINAL[AL_LIMITE], 'antes', CLIENTE_LIMITE[AL_LIMITE])
print('deudores', len(deben), 'sobre el límite', [d for d in deben if d[2] > d[1]], 'negativos', [c for c in F['cliente'] if c[6] < 0])
print('eventos por pedido (no rápidos):', round(sum(len(p.hist) + len(p.pagos) + len(p.mermas) for p in pedidos if not p.rapida) / sum(not p.rapida for p in pedidos), 1),
      ' sin historial:', sum(not p.hist for p in pedidos))
for nombre, p in ESCENAS:
    print(f'  #{p.id}  {nombre}: cliente {p.cliente}, total {p.total}, pagado {p.pagado()}, {p.estado}')
