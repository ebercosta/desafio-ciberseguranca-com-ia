"""Versão endurecida do laboratório Flask.

Antes de iniciar, configure FLASK_SECRET_KEY (mínimo de 32 caracteres),
DEMO_USER e DEMO_PASSWORD_HASH. Gere a chave com secrets.token_urlsafe(48)
e o hash com werkzeug.security.generate_password_hash.
"""

import os
import secrets

from flask import (
    Flask,
    abort,
    redirect,
    render_template_string,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash


INDEX_TEMPLATE = """
<!doctype html>
<html lang="pt-BR">
  <head><meta charset="utf-8"><title>Flask Misconfiguration Lab</title></head>
  <body>
    <h1>Flask Misconfiguration Lab</h1>
    {% if username %}
      <p>Bem-vindo, {{ username }}!</p>
      <a href="{{ url_for('admin') }}">Área administrativa</a><br>
      <form method="post" action="{{ url_for('logout') }}">
        <input type="hidden" name="csrf_token" value="{{ csrf_token }}">
        <button type="submit">Sair</button>
      </form>
    {% else %}
      <p>Aplicação de laboratório para análise de segurança.</p>
      <a href="{{ url_for('login') }}">Entrar</a>
    {% endif %}
  </body>
</html>
"""

LOGIN_TEMPLATE = """
<!doctype html>
<html lang="pt-BR">
  <head><meta charset="utf-8"><title>Login do laboratório</title></head>
  <body>
    <h2>Login do laboratório</h2>
    <form method="post">
      <input type="hidden" name="csrf_token" value="{{ csrf_token }}">
      <label>Usuário <input name="username" autocomplete="username"></label>
      <label>Senha <input name="password" type="password" autocomplete="current-password"></label>
      <button type="submit">Entrar</button>
    </form>
  </body>
</html>
"""

ADMIN_TEMPLATE = """
<!doctype html>
<html lang="pt-BR">
  <head><meta charset="utf-8"><title>Área administrativa</title></head>
  <body>
    <h1>Área administrativa</h1>
    <p>Conteúdo fictício para o laboratório.</p>
    <a href="{{ url_for('index') }}">Início</a>
  </body>
</html>
"""


def create_app(config_overrides=None):
    """Cria a aplicação e falha de forma segura se faltar configuração."""
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY"),
        DEMO_USER=os.environ.get("DEMO_USER"),
        DEMO_PASSWORD_HASH=os.environ.get("DEMO_PASSWORD_HASH"),
        DEBUG=False,
        TESTING=False,
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=16 * 1024,
    )
    if config_overrides:
        app.config.update(config_overrides)

    secret_key = app.config.get("SECRET_KEY")
    if not isinstance(secret_key, str) or len(secret_key) < 32:
        raise RuntimeError("Configure FLASK_SECRET_KEY com pelo menos 32 caracteres.")
    if not app.config.get("DEMO_USER"):
        raise RuntimeError("Configure DEMO_USER antes de iniciar a aplicação.")
    if not app.config.get("DEMO_PASSWORD_HASH"):
        raise RuntimeError("Configure DEMO_PASSWORD_HASH antes de iniciar a aplicação.")

    def csrf_token():
        token = session.get("_csrf_token")
        if not token:
            token = secrets.token_urlsafe(32)
            session["_csrf_token"] = token
        return token

    def require_csrf_token():
        expected = session.get("_csrf_token")
        supplied = request.form.get("csrf_token", "")
        if not expected or not supplied or not secrets.compare_digest(expected, supplied):
            abort(400, description="Token CSRF ausente ou inválido.")

    @app.after_request
    def add_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "no-referrer")
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'",
        )
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.route("/")
    def index():
        username = session.get("username")
        return render_template_string(
            INDEX_TEMPLATE,
            username=username,
            csrf_token=csrf_token() if username else "",
        )

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            require_csrf_token()
            username = request.form.get("username", "")
            password = request.form.get("password", "")
            try:
                valid_password = check_password_hash(
                    app.config["DEMO_PASSWORD_HASH"], password
                )
            except (TypeError, ValueError):
                valid_password = False

            if username == app.config["DEMO_USER"] and valid_password:
                session.clear()
                session["username"] = username
                session["_csrf_token"] = secrets.token_urlsafe(32)
                return redirect(url_for("admin"))

            return "Credenciais inválidas", 401

        return render_template_string(LOGIN_TEMPLATE, csrf_token=csrf_token())

    @app.route("/admin")
    def admin():
        if session.get("username") != app.config["DEMO_USER"]:
            return redirect(url_for("login"))
        return render_template_string(ADMIN_TEMPLATE)

    @app.route("/logout", methods=["POST"])
    def logout():
        require_csrf_token()
        session.clear()
        return redirect(url_for("index"))

    @app.route("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")), debug=False)
