from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/api/favorito")
def favorito():
    # Devuelve los datos del estudiante y su álbum favorito.
    return jsonify(
        {
            "nombre": "Michael Cristian Itzep Ixcayau",
            "carnet": "201610975",
            "album": "Thriller - Michael Jackson (1982)",
        }
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
