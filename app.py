from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection

app = Flask(__name__)
app.secret_key = "chave_ultra_secreta_123"

# ---------- HOME ----------

@app.route("/")
def index():
    return render_template("index.html")

# ---------- FORMULÁRIO DO USUÁRIO ----------

@app.route("/usuario")
def usuario_form():
    agentes = ["Rosângela", "Marcos", "Beatriz", "Juvenaldo"]
    ubs_list = [
        "UBS Sede 2", "UBS Sede 1", "UBS Santa Inês 2",
        "UBS Santa Inês 1", "UBS Itamaraty", "UBS Pedreira"
    ]
    return render_template("usuario_form.html", agentes=agentes, ubs_list=ubs_list)

@app.route("/enviar_solicitacao", methods=["POST"])
def enviar_solicitacao():
    nome = request.form.get("nome")
    cpf = request.form.get("cpf")
    sus = request.form.get("sus")
    data_nascimento = request.form.get("data_nasc")
    endereco = request.form.get("endereco")
    agente_saude = request.form.get("agente")
    ubs = request.form.get("ubs")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO solicitacoes
        (nome, cpf, sus, data_nascimento, endereco, agente_saude, ubs)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (nome, cpf, sus, data_nascimento, endereco, agente_saude, ubs))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Solicitação enviada com sucesso!", "success")
    return redirect(url_for("usuario_form"))

# ---------- ADMIN HOME: PENDENTES + CONFIRMADOS ----------

@app.route("/admin")
def admin_home():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM solicitacoes WHERE status = 'pendente' ORDER BY id DESC")
    pendentes = cursor.fetchall()

    cursor.execute("SELECT * FROM solicitacoes WHERE status = 'confirmado' ORDER BY id DESC")
    confirmados = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin_list.html", pendentes=pendentes, confirmados=confirmados)

# ---------- ADMIN: CONFIRMAR ----------

@app.route("/admin/confirmar/<int:id>")
def admin_confirmar(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE solicitacoes SET status = 'confirmado' WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash("Solicitação confirmada.", "success")
    return redirect(url_for("admin_home"))

# ---------- ADMIN: EDITAR ----------

@app.route("/admin/editar/<int:id>")
def admin_editar(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM solicitacoes WHERE id = %s", (id,))
    dado = cursor.fetchone()
    cursor.close()
    conn.close()

    agentes = ["Rosângela", "Marcos", "Beatriz", "Juvenaldo"]
    ubs_list = [
        "UBS Sede 2", "UBS Sede 1", "UBS Santa Inês 2",
        "UBS Santa Inês 1", "UBS Itamaraty", "UBS Pedreira"
    ]

    return render_template("admin_edit.html", dado=dado, agentes=agentes, ubs_list=ubs_list)

@app.route("/admin/atualizar/<int:id>", methods=["POST"])
def admin_atualizar(id):
    nome = request.form.get("nome")
    cpf = request.form.get("cpf")
    sus = request.form.get("sus")
    data_nascimento = request.form.get("data_nasc")
    endereco = request.form.get("endereco")
    agente_saude = request.form.get("agente")
    ubs = request.form.get("ubs")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE solicitacoes SET
        nome=%s, cpf=%s, sus=%s, data_nascimento=%s,
        endereco=%s, agente_saude=%s, ubs=%s
        WHERE id=%s
    """
    cursor.execute(query, (nome, cpf, sus, data_nascimento, endereco, agente_saude, ubs, id))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Solicitação atualizada!", "success")
    return redirect(url_for("admin_home"))

# ---------- ADMIN: DELETAR ----------

@app.route("/admin/deletar/<int:id>")
def admin_deletar(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM solicitacoes WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Solicitação excluída!", "danger")
    return redirect(url_for("admin_home"))

# ---------- RODAR SERVER ----------

if __name__ == "__main__":
    app.run(debug=True)
