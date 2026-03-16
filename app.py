from flask import Flask, render_template, request

app = Flask(__name__)

def predict_heart_disease(age, cholesterol, bp, heart_rate):
    score = 0

    if age > 50:
        score += 1
    if cholesterol > 240:
        score += 1
    if bp > 140:
        score += 1
    if heart_rate > 100:
        score += 1

    if score >= 3:
        return "High Risk of Heart Disease"
    elif score == 2:
        return "Moderate Risk"
    else:
        return "Low Risk"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    
    if request.method == "POST":
        age = int(request.form["age"])
        cholesterol = int(request.form["cholesterol"])
        bp = int(request.form["bp"])
        heart_rate = int(request.form["heart_rate"])

        result = predict_heart_disease(age, cholesterol, bp, heart_rate)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)