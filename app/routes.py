import os
from datetime import date
from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from app.models import db, Agendamento, obter_horarios_por_data, proxima_data_util

bp = Blueprint("main", __name__)

PRECOS_SERVICOS = {
    "Corte Feminino": 60.0,
    "Escova e Hidratação": 55.0,
    "Manicure e Pedicure": 50.0,
    "Coloração": 120.0,
}

def calcular_valor_servicos(servico_str):
    itens = [s.strip() for s in servico_str.split(",") if s.strip()]
    return sum(PRECOS_SERVICOS.get(item, 0.0) for item in itens)

SENHA_ADMIN = os.environ.get("ADMIN_PASSWORD", "ana123")

@bp.route("/", methods=["GET"])
def index():
        data_padrao = proxima_data_util(date.today()).isoformat()
        data_selecionada = request.args.get("data") or data_padrao

        try:
            data_obj = date.fromisoformat(data_selecionada)
        except ValueError:
            data_selecionada = data_padrao
            data_obj = date.fromisoformat(data_selecionada)

        is_domingo = data_obj.weekday() == 6
        is_sabado = data_obj.weekday() == 5
        horarios_do_dia = obter_horarios_por_data(data_obj)

        agendamentos = (
            Agendamento.query.filter_by(data=data_selecionada)
            .order_by(Agendamento.horario)
            .all()
        )
        ocupados = {a.horario for a in agendamentos}

        return render_template(
            "index.html",
            agendamentos=agendamentos,
            horarios=horarios_do_dia,
            ocupados=ocupados,
            data_selecionada=data_selecionada,
            hoje=date.today().isoformat(),
            is_domingo=is_domingo,
            is_sabado=is_sabado,
        )

@bp.route("/agendamentos", methods=["POST"])
def criar_agendamento():
    dados = request.get_json() or {}
    data_solicitada = (dados.get("data") or proxima_data_util(date.today()).isoformat()).strip()
    horario_solicitado = dados.get("horario", "").strip()

    if Agendamento.query.filter_by(data=data_solicitada, horario=horario_solicitado).first():
        return jsonify({"erro": "Este horário já está ocupado nesta data."}), 409

    try:
        novo = Agendamento(
            cliente_nome=dados.get("cliente_nome", ""),
            servico=dados.get("servico", ""),
            horario=horario_solicitado,
            data=data_solicitada,
        )
        db.session.add(novo)
        db.session.commit()
        return jsonify({
            "id": novo.id,
            "cliente": novo.cliente_nome,
            "data": novo.data,
            "horario": novo.horario,
        }), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

@bp.route("/agendamentos", methods=["GET"])
def listar_agendamentos():
    data_filtro = request.args.get("data")
    query = Agendamento.query
    if data_filtro:
        query = query.filter_by(data=data_filtro)
    lista = query.order_by(Agendamento.data, Agendamento.horario).all()
    return jsonify([
        {
            "id": a.id,
            "cliente": a.cliente_nome,
            "servico": a.servico,
            "data": a.data,
            "horario": a.horario,
        }
        for a in lista
    ]), 200

@bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    erro = None
    if request.method == "POST":
        senha_digitada = request.form.get("senha", "")
        if senha_digitada == SENHA_ADMIN:
            session["admin_autenticado"] = True
            return redirect(url_for("main.admin_painel"))
        erro = "Senha incorreta. Tente novamente."
    return render_template("login.html", erro=erro)


@bp.route("/admin/logout")
def admin_logout():
    session.pop("admin_autenticado", None)
    return redirect(url_for("main.index"))


@bp.route("/admin")
def admin_painel():
    if not session.get("admin_autenticado"):
        return redirect(url_for("main.admin_login"))

    hoje = date.today().isoformat()
    data_selecionada = request.args.get("data", hoje)

    agendamentos = (
        Agendamento.query.filter_by(data=data_selecionada)
        .order_by(Agendamento.horario)
        .all()
    )

    faturamento_estimado = sum(
        calcular_valor_servicos(item.servico) for item in agendamentos
    )

    return render_template(
        "admin.html",
        agendamentos=agendamentos,
        data_selecionada=data_selecionada,
        hoje=hoje,
        faturamento_estimado=faturamento_estimado,
        calcular_valor=calcular_valor_servicos,
    )


@bp.route("/agendamentos/<int:agendamento_id>", methods=["DELETE"])
def cancelar_agendamento(agendamento_id):
    if not session.get("admin_autenticado"):
        return jsonify({"erro": "Acesso não autorizado."}), 401

    agendamento = db.session.get(Agendamento, agendamento_id)
    if not agendamento:
        return jsonify({"erro": "Agendamento não encontrado."}), 404

    db.session.delete(agendamento)
    db.session.commit()
    return jsonify({"mensagem": "Agendamento cancelado com sucesso."}), 200