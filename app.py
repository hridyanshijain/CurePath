from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np

app = Flask(__name__)

# ================= LOAD MODEL ================= #
with open("model/disease_model.pkl", "rb") as f:
    model, mlb = pickle.load(f)

# ================= LOAD DATA ================= #
disease_df = pd.read_csv("data/enhanced_dataset.csv")
medicine_df = pd.read_csv("data/full_medicine_dataset.csv")
diet_df = pd.read_csv("data/diet.csv")
workout_df = pd.read_csv("data/workout.csv")
description_df = pd.read_csv("data/description.csv")
precautions_df = pd.read_csv("data/precautions.csv")

# ================= NORMALIZATION ================= #
def norm(x):
    return str(x).strip().lower()

dataframes = [
    disease_df,
    medicine_df,
    diet_df,
    workout_df,
    description_df,
    precautions_df
]

for df in dataframes:
    df["Disease"] = df["Disease"].apply(norm)

# ================= SYMPTOMS ================= #
symptom_cols = [c for c in disease_df.columns if c.startswith("Symptom")]

all_symptoms = sorted({
    norm(row[col])
    for _, row in disease_df.iterrows()
    for col in symptom_cols
    if pd.notna(row[col]) and row[col] != ""
})

# ================= ROUTES ================= #
@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        selected_symptoms = request.form.getlist("symptoms")

        if not selected_symptoms:
            return render_template("index.html", symptoms=all_symptoms)

        # -------- MODEL PREDICTION -------- #
        vec = mlb.transform([selected_symptoms])
        probs = model.predict_proba(vec)[0]

        idx = np.argmax(probs)
        prediction = norm(model.classes_[idx])
        confidence = round(probs[idx] * 100, 2)

        # -------- OTHER POSSIBLE DISEASES -------- #
        others = []
        for i, p in enumerate(probs):
            if i != idx and p > 0.05:
                others.append({
                    "disease": model.classes_[i].title(),
                    "confidence": round(p * 100, 2)
                })

        others = sorted(others, key=lambda x: x["confidence"], reverse=True)[:3]

        # -------- FETCH DETAILS -------- #
        medicines = medicine_df[medicine_df["Disease"] == prediction]
        diet = diet_df[diet_df["Disease"] == prediction]
        workout = workout_df[workout_df["Disease"] == prediction]
        description = description_df[description_df["Disease"] == prediction]
        precautions = precautions_df[precautions_df["Disease"] == prediction]

        return render_template(
            "result.html",
            prediction=prediction.title(),
            confidence=confidence,
            selected_symptoms=[s.replace("_", " ").title() for s in selected_symptoms],
            others=others,
            medicines=medicines.to_dict(orient="records"),
            diet=diet.to_dict(orient="records"),
            workout=workout.to_dict(orient="records"),
            description=description.to_dict(orient="records"),
            precautions=precautions.to_dict(orient="records")
        )

    return render_template("index.html", symptoms=all_symptoms)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/blog")
def blog():
    return render_template("blog.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/guidelines")
def guidelines():
    return render_template("guidelines.html")


@app.route("/doctor")
def doctor():
    return render_template("doctor.html")

@app.route("/doctor_profile")
def doctor_profile():
    return render_template("doctor_profile.html")



# ================= RUN ================= #
if __name__ == "__main__":
    app.run(debug=True)