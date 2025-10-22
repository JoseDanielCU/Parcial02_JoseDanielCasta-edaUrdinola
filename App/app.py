from flask import Flask, jsonify

app = Flask(__name__)

def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

@app.route("/factorial/<int:num>", methods=["GET"])
def calcular_factorial(num):
    fact = factorial(num)
    etiqueta = "par" if num % 2 == 0 else "impar"
    respuesta = {
        "numero": num,
        "factorial": fact,
        "etiqueta": etiqueta
    }
    return jsonify(respuesta)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
