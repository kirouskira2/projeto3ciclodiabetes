from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Carregar o modelo treinado
model = joblib.load("app_backend/model/diabetes_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        # Criar vetor de entrada na ordem correta
        features = np.array([[
            data.get("pregnancies", 0),
            data.get("glucose", 0),
            data.get("blood_pressure", 0),
            data.get("skin_thickness", 0),
            data.get("insulin", 0),
            data.get("bmi", 0.0),
            data.get("dpf", 0.0),
            data.get("age", 0)
        ]])

        # Fazer a predição
        prediction = int(model.predict(features)[0])

        return jsonify({"prediction": prediction})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    # host=0.0.0.0 permite conexão externa
    app.run(host="127.0.0.1", port=5000, debug=False)
