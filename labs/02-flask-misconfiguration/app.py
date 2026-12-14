
from flask import Flask, request, redirect, url_for, session, make_response

app = Flask(__name__)

app.config["SECRET_KEY"] = "vRWkvCGibLKfIzqNNLOtPTTGSZY3DMuQoIpu8fqgvLE="

app.config["SESSION_COOKIE_SECURE"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = False
app.config["SESSION_COOKIE_SAMESITE"] = None

DEMO_USER = "admin"
DEMO_PASSWORD = "Lab123!"

@app.route("/")
def index():
    username = session.get("username")

    if username:
        return f"""
        <h1>Flask Misconfiguration Lab</h1>
        <p>Bem-vindo, {username}!</p>
        <a href="/admin">Área administrativa</a><br>
        <a href="/logout">Sair</a>
        """

    return """
    <h1>Flask Misconfiguration Lab</h1>
    <p>Aplicação de laboratório para análise de segurança.</p>
    <a href="/login">Entrar</a>
    """

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == DEMO_USER and password == DEMO_PASSWORD:
            session["username"] = username
            return redirect(url_for("admin"))

        return "Credenciais inválidas", 401

    return """
    <h2>Login do laboratório</h2>
    <form method="POST">
        <input name="username" placeholder="Usuário">
        <input name="password" type="password" placeholder="Senha">
        <button type="submit">Entrar</button>
    </form>
    """

@app.route("/admin")
def admin():
    if not session.get("username"):
        return redirect(url_for("login"))

    return """
    <h1>Área administrativa</h1>
    <p>Conteúdo fictício para o laboratório.</p>
    """

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "ok", "environment": "development"}

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
