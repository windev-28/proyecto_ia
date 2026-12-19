from flask import Flask, Response, request, render_template
import cerebro
from comandos import ejecutar_comando
from config import NOMBRE

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html", nombre=NOMBRE)


@app.route("/chat", methods=["POST"])
def chat():
    pregunta = request.json.get("mensaje", "").strip()

    if not pregunta:
        return Response("Escribe algo.", mimetype="text/plain")

    def generar():
        for parte in cerebro.responder(pregunta):
            yield parte

    return Response(generar(), mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
