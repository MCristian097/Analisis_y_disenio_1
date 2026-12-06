from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/api/favorito")
def favorito():
    # Devuelve los datos del estudiante y su canción favorita.
    return jsonify(
        {
            "nombre": "Michael Cristian Itzep Ixcayau",
            "carnet": "201610975",
            "cancion": "Beat It - Michael Jackson",
        }
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
