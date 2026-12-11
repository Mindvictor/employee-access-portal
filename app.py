from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
from database import init_db, validar_funcionario

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
init_db()


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    registro = str(data.get("registro", "")).strip()
    data_nascimento = str(data.get("data_nascimento", "")).strip()

    if not registro or not data_nascimento:
        return jsonify({"ok": False, "mensagem": "Informe o registro e a data de nascimento."}), 400

    funcionario = validar_funcionario(registro, data_nascimento)

    if not funcionario:
        return jsonify({"ok": False, "mensagem": "Registro ou data de nascimento inválidos."}), 401

    return jsonify({
        "ok": True,
        "funcionario": {
            "registro": funcionario["registro"],
            "nome": funcionario["nome"],
            "cargo": funcionario["cargo"],
            "setor": funcionario["setor"]
        }
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)