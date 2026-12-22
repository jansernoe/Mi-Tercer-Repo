from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def inicio():
    return jsonify({"mensaje" : "Hola, mi API en python esta funcionando"})
@app.route("/saludo/<nombre>")
def saludo(nombre):
    return jsonify ({"saludo" : f"hola, {nombre}"})

if __name__=="__main__":

    app.run(debug=True)


