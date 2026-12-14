# Part 2 (Lab Task): Fruit Classification web application using Flask.
import math
import os
import joblib
import pandas as pd
from flask import Flask, render_template, request  # pyright: ignore[reportMissingImports]

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "model.joblib")

model = None
model_accuracy = None
startup_error = ""

try:
    bundle = joblib.load(MODEL_PATH)
    if isinstance(bundle, dict) and "model" in bundle and "accuracy" in bundle:
        model = bundle["model"]
        model_accuracy = float(bundle["accuracy"]) * 100
    else:
        startup_error = (
            "Saved model file is missing required keys ('model' and 'accuracy'). "
            "Re-run train_model.py."
        )
except FileNotFoundError:
    startup_error = (
        f"Model file not found at '{MODEL_PATH}'. Run train_model.py first."
    )
except Exception as exc:
    startup_error = f"Failed to load model: {exc}"


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    error = startup_error
    entered_values = None

    if request.method == "POST":
        result = ""
        error = ""
        entered_values = None

        if model is None or model_accuracy is None:
            error = startup_error or "Model is not available. Please run train_model.py."
            return render_template(
                "index.html",
                result=result,
                error=error,
                accuracy=None,
                entered=entered_values,
            )

        raw_sweetness = request.form.get("sweetness", "").strip()
        raw_sourness = request.form.get("sourness", "").strip()
        raw_weight = request.form.get("weight_g", "").strip()

        if not raw_sweetness or not raw_sourness or not raw_weight:
            error = "Please enter values for sweetness, sourness, and weight (g)."
            return render_template(
                "index.html",
                result=result,
                error=error,
                accuracy=f"{model_accuracy:.2f}%",
                entered=entered_values,
            )

        try:
            sweetness = float(raw_sweetness)
            sourness = float(raw_sourness)
            weight_g = float(raw_weight)

            if not (
                math.isfinite(sweetness)
                and math.isfinite(sourness)
                and math.isfinite(weight_g)
            ):
                error = "Inputs must be finite numbers (not NaN or infinity)."
            elif not (0 <= sweetness <= 10 and 0 <= sourness <= 10):
                error = "Sweetness and sourness ratings must be between 0 and 10."
            elif not (50 <= weight_g <= 300):
                error = "Weight must be between 50 g and 300 g."
            else:
                entered_values = {
                    "sweetness": sweetness,
                    "sourness": sourness,
                    "weight_g": weight_g,
                }
                fruit_df = pd.DataFrame(
                    {
                        "sweetness": [sweetness],
                        "sourness": [sourness],
                        "weight_g": [weight_g],
                    }
                )
                result = str(model.predict(fruit_df)[0])
        except ValueError:
            error = "Enter valid numeric values for sweetness, sourness, and weight."
        except Exception as exc:
            error = f"Prediction error: {exc}"

    return render_template(
        "index.html",
        result=result,
        error=error,
        accuracy=f"{model_accuracy:.2f}%" if model_accuracy is not None else None,
        entered=entered_values,
    )


if __name__ == "__main__":
    app.run(debug=True)