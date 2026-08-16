from flask import Blueprint, render_template, request, redirect, url_for, flash

from app.models.transaccion import (
    TIPOS_VALIDOS,
    cargar_transacciones,
    crear_transaccion,
    actualizar_transaccion,
    eliminar_transaccion,
    obtener_por_id,
    calcular_balance,
)

transacciones_bp = Blueprint("transacciones", __name__)


@transacciones_bp.route("/")
def listar():
    filtro_tipo = request.args.get("tipo", "")
    transacciones = cargar_transacciones()

    balance = calcular_balance(transacciones)

    if filtro_tipo in TIPOS_VALIDOS:
        transacciones = [t for t in transacciones if t.tipo == filtro_tipo]

    transacciones.sort(key=lambda t: t.fecha, reverse=True)

    return render_template(
        "index.html",
        transacciones=transacciones,
        balance=balance,
        filtro_tipo=filtro_tipo,
    )


@transacciones_bp.route("/nueva", methods=["GET", "POST"])
def nueva():
    if request.method == "POST":
        crear_transaccion(
            tipo=request.form["tipo"],
            monto=request.form["monto"],
            categoria=request.form["categoria"],
            descripcion=request.form["descripcion"],
            fecha=request.form["fecha"],
        )
        flash("Transacción creada correctamente.", "success")
        return redirect(url_for("transacciones.listar"))

    return render_template("form.html", transaccion=None, titulo="Nueva transacción")


@transacciones_bp.route("/editar/<int:id_transaccion>", methods=["GET", "POST"])
def editar(id_transaccion):
    transaccion = obtener_por_id(id_transaccion)
    if transaccion is None:
        flash("Transacción no encontrada.", "error")
        return redirect(url_for("transacciones.listar"))

    if request.method == "POST":
        actualizar_transaccion(
            id_transaccion,
            tipo=request.form["tipo"],
            monto=request.form["monto"],
            categoria=request.form["categoria"],
            descripcion=request.form["descripcion"],
            fecha=request.form["fecha"],
        )
        flash("Transacción actualizada correctamente.", "success")
        return redirect(url_for("transacciones.listar"))

    return render_template("form.html", transaccion=transaccion, titulo="Editar transacción")


@transacciones_bp.route("/eliminar/<int:id_transaccion>", methods=["POST"])
def eliminar(id_transaccion):
    if eliminar_transaccion(id_transaccion):
        flash("Transacción eliminada.", "success")
    else:
        flash("Transacción no encontrada.", "error")
    return redirect(url_for("transacciones.listar"))
