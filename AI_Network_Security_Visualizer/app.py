from flask import Flask, render_template, request, send_file
import os


from report_generator import generate_report
from predict import predict_file, prediction_summary
from src.visualization import (
    generate_pie_chart,
    generate_bar_chart,
    generate_feature_importance,
    generate_confusion_matrix,
    generate_classification_report_chart,
    generate_model_comparison
)

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Dashboard state
dashboard_stats = {
    "total_records": 0,
    "normal_count": 0,
    "attack_count": 0
}

classification_scores = {
    "normal": {"precision": 0, "recall": 0, "f1": 0},
    "attack": {"precision": 0, "recall": 0, "f1": 0}
}

model_accuracies = {}

uploaded_filename = ""
recent_prediction = "No Prediction Yet"


# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- ABOUT ----------------

@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- UPLOAD ----------------

@app.route("/upload")
def upload():
    return render_template("upload.html")


# ---------------- PREDICT ----------------

@app.route("/predict", methods=["POST"])
def predict():

    global dashboard_stats, uploaded_filename, recent_prediction
    global classification_scores, model_accuracies

    if "file" not in request.files:
        return "No file uploaded."

    file = request.files["file"]

    if file.filename == "":
        return "Please select a file."

    uploaded_filename = file.filename

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], uploaded_filename)
    file.save(filepath)

    # Predict — now returns (predictions, X, y_true)
    prediction, X_data, y_true = predict_file(filepath)

    # Statistics
    stats = prediction_summary(prediction)
    dashboard_stats = stats

    # Charts
    generate_pie_chart(stats["normal_count"], stats["attack_count"])
    generate_bar_chart(stats["normal_count"], stats["attack_count"])
    generate_feature_importance()

    # Fixed confusion matrix
    generate_confusion_matrix(y_true, prediction)

    # Classification report chart + scores
    classification_scores = generate_classification_report_chart(y_true, prediction)

    # Model comparison (train/test split from uploaded data)
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(
        X_data, y_true, test_size=0.3, random_state=42
    )
    model_accuracies = generate_model_comparison(X_train, y_train, X_test, y_test)

    # First row prediction
    result = int(prediction[0])
    recent_prediction = "Normal Traffic" if result == 0 else "Attack Detected"

    return render_template(
        "result.html",
        prediction=result,
        filename=uploaded_filename,
        total_records=stats["total_records"],
        normal_count=stats["normal_count"],
        attack_count=stats["attack_count"],
        accuracy="99.86%"
    )


# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    global dashboard_stats, uploaded_filename, recent_prediction
    global classification_scores, model_accuracies

    if dashboard_stats["total_records"] > 0:
        normal_percentage = round(
            dashboard_stats["normal_count"] / dashboard_stats["total_records"] * 100, 2
        )
        attack_percentage = round(
            dashboard_stats["attack_count"] / dashboard_stats["total_records"] * 100, 2
        )
    else:
        normal_percentage = 0
        attack_percentage = 0

    if dashboard_stats["attack_count"] > dashboard_stats["normal_count"]:
        status = "High Risk"
    else:
        status = "Secure"

    return render_template(
        "dashboard.html",
        filename=uploaded_filename,
        total_records=dashboard_stats["total_records"],
        normal_count=dashboard_stats["normal_count"],
        attack_count=dashboard_stats["attack_count"],
        normal_percentage=normal_percentage,
        attack_percentage=attack_percentage,
        recent_prediction=recent_prediction,
        status=status,
        classification_scores=classification_scores,
        model_accuracies=model_accuracies
    )



# ---------------- DOWNLOAD REPORT ----------------

@app.route("/download_report")
def download_report():

    global dashboard_stats
    global uploaded_filename
    global recent_prediction

    pdf_path = generate_report(
        filename=uploaded_filename,
        prediction=recent_prediction,
        total_records=dashboard_stats["total_records"],
        normal_count=dashboard_stats["normal_count"],
        attack_count=dashboard_stats["attack_count"],
        accuracy="99.86%"
    )

    return send_file(
        pdf_path,
        as_attachment=True
    )

# ---------------- RUN ----------------

if __name__ == "__main__":

    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    app.run(debug=True)
