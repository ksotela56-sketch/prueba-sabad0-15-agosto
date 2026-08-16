import json
import os
from dataclasses import dataclass, field, asdict

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "..", "data", "transacciones.json")
DATA_FILE = os.path.abspath(DATA_FILE)

TIPOS_VALIDOS = ("ingreso", "gasto")


@dataclass
class Transaccion:
    id: int
    tipo: str
    monto: float
    categoria: str
    descripcion: str
    fecha: str

    def to_dict(self):
        return asdict(self)


def _asegurar_archivo():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)


def cargar_transacciones():
    _asegurar_archivo()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        datos = json.load(f)
    return [Transaccion(**item) for item in datos]


def guardar_transacciones(transacciones):
    _asegurar_archivo()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in transacciones], f, indent=2, ensure_ascii=False)


def obtener_por_id(id_transaccion):
    for t in cargar_transacciones():
        if t.id == id_transaccion:
            return t
    return None


def crear_transaccion(tipo, monto, categoria, descripcion, fecha):
    transacciones = cargar_transacciones()
    nuevo_id = max((t.id for t in transacciones), default=0) + 1
    nueva = Transaccion(
        id=nuevo_id,
        tipo=tipo,
        monto=float(monto),
        categoria=categoria,
        descripcion=descripcion,
        fecha=fecha,
    )
    transacciones.append(nueva)
    guardar_transacciones(transacciones)
    return nueva


def actualizar_transaccion(id_transaccion, tipo, monto, categoria, descripcion, fecha):
    transacciones = cargar_transacciones()
    for t in transacciones:
        if t.id == id_transaccion:
            t.tipo = tipo
            t.monto = float(monto)
            t.categoria = categoria
            t.descripcion = descripcion
            t.fecha = fecha
            guardar_transacciones(transacciones)
            return t
    return None


def eliminar_transaccion(id_transaccion):
    transacciones = cargar_transacciones()
    nuevas = [t for t in transacciones if t.id != id_transaccion]
    if len(nuevas) == len(transacciones):
        return False
    guardar_transacciones(nuevas)
    return True


def calcular_balance(transacciones):
    ingresos = sum(t.monto for t in transacciones if t.tipo == "ingreso")
    gastos = sum(t.monto for t in transacciones if t.tipo == "gasto")
    return ingresos - gastos
