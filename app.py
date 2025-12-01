from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection

app = Flask(__name__)
app.secret_key = "chave_ultra_secreta_123"  # Necessário para messages/flash


# =========================
#       ROTAS PRINCIPAIS
# =========================

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/usuario")
def usuario_form():
    return render_template("usuario_form.html")


# =========================
#      USUÁRIO → ENVIAR SOLICITAÇÃO
# =========================

@app.route("/enviar_solicitacao", methods=["POST"])
def enviar_solicitacao():
    nome = request.form["nome"]
    cpf = request.form["cpf"]
    sus = request.form["sus"]
    data_nasc = request.form["data_nasc"]
    endereco = request.form["endereco"]
    agente = request.form["agente"]
    ubs = request.form["ubs"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO solicitacoes (nome_completo, cpf, sus, data_nascimento, endereco, agente_saude, ubs)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(query, (nome, cpf, sus, data_nasc, endereco, agente, ubs))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Solicitação enviada com sucesso!", "success")
    return redirect(url_for("usuario_form"))


# =========================
#       ROTAS DO ADMIN
# =========================

@app.route("/admin")
def admin_home():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM solicitacoes ORDER BY id DESC")
    dados = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("admin_list.html", solicitacoes=dados)


# =========================
#     EDITAR SOLICITAÇÃO
# =========================

@app.route("/admin/editar/<int:id>")
def admin_editar(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM solicitacoes WHERE id = %s", (id,))
    dado = cursor.fetchone()
    cursor.close()
    conn.close()

    return render_template("admin_edit.html", dado=dado)


@app.route("/admin/atualizar/<int:id>", methods=["POST"])
def admin_atualizar(id):
    nome = request.form["nome"]
    cpf = request.form["cpf"]
    sus = request.form["sus"]
    data_nasc = request.form["data_nasc"]
    endereco = request.form["endereco"]
    agente = request.form["agente"]
    ubs = request.form["ubs"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE solicitacoes
    SET nome_completo=%s, cpf=%s, sus=%s, data_nascimento=%s, endereco=%s, agente_saude=%s, ubs=%s
    WHERE id=%s
    """

    cursor.execute(query, (nome, cpf, sus, data_nasc, endereco, agente, ubs, id))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Solicitação atualizada!", "success")
    return redirect(url_for("admin_home"))


# =========================
#     EXCLUIR SOLICITAÇÃO
# =========================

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


# =========================
#     RODAR SERVIDOR
# =========================

if __name__ == "__main__":
    app.run(debug=True)
