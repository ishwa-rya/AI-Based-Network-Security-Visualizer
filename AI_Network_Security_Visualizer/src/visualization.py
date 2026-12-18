import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import joblib
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
import seaborn as sns


# ---------------- Pie Chart ----------------

def generate_pie_chart(normal, attack):

    plt.figure(figsize=(5, 5))

    plt.pie(
        [normal, attack],
        labels=["Normal", "Attack"],
        autopct="%1.1f%%",
        colors=["green", "red"],
        startangle=90
    )

    plt.title("Normal vs Attack Traffic")

    plt.savefig("static/charts/pie_chart.png")

    plt.close()


# ---------------- Bar Chart ----------------

def generate_bar_chart(normal, attack):

    plt.figure(figsize=(6, 4))

    plt.bar(
        ["Normal", "Attack"],
        [normal, attack],
        color=["green", "red"]
    )

    plt.title("Traffic Distribution")

    plt.ylabel("Number of Records")

    plt.savefig("static/charts/bar_chart.png")

    plt.close()


# ---------------- Feature Importance ----------------

def generate_feature_importance():

    model = joblib.load("model/random_forest.pkl")

    features = [
        "duration","protocol","service","flag","src_bytes",
        "dst_bytes","land","wrong_fragment","urgent","hot",
        "failed_login","logged_in","compromised","root_shell",
        "su_attempted","num_root","file_creation","num_shells",
        "access_files","outbound_cmds","host_login","guest_login",
        "count","srv_count","serror_rate","srv_serror_rate",
        "rerror_rate","srv_rerror_rate","same_srv_rate",
        "diff_srv_rate","srv_diff_host_rate","dst_host_count",
        "dst_host_srv_count","dst_host_same_srv_rate",
        "dst_host_diff_srv_rate","dst_host_same_src_port_rate",
        "dst_host_srv_diff_host_rate","dst_host_serror_rate",
        "dst_host_srv_serror_rate","dst_host_rerror_rate",
        "dst_host_srv_rerror_rate"
    ]

    importance = model.feature_importances_

    sorted_idx = importance.argsort()[::-1]

    top_features = [features[i] for i in sorted_idx[:10]]
    top_importance = importance[sorted_idx[:10]]

    plt.figure(figsize=(10, 5))

    plt.bar(top_features, top_importance)

    plt.xticks(rotation=30)

    plt.title("Random Forest Feature Importance")

    plt.tight_layout()

    plt.savefig("static/charts/feature_importance.png")

    plt.close()


# ---------------- Confusion Matrix (FIXED) ----------------

def generate_confusion_matrix(y_true, y_pred):
    """
    Generate confusion matrix with proper Normal/Attack labels.
    """

    cm = confusion_matrix(y_true, y_pred)

    plt.figure(figsize=(6, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Normal", "Attack"],
        yticklabels=["Normal", "Attack"],
        linewidths=0.5
    )

    plt.title("Confusion Matrix", fontsize=14, fontweight="bold")
    plt.xlabel("Predicted", fontsize=12)
    plt.ylabel("Actual", fontsize=12)

    plt.tight_layout()
    plt.savefig("static/charts/confusion_matrix.png", dpi=150)
    plt.close()


# ---------------- Classification Report ----------------

def generate_classification_report_chart(y_true, y_pred):
    """
    Generate precision, recall, F1-score bar chart.
    """

    report = classification_report(
        y_true, y_pred,
        target_names=["Normal", "Attack"],
        output_dict=True
    )

    metrics = ["precision", "recall", "f1-score"]
    normal_scores = [report["Normal"][m] for m in metrics]
    attack_scores = [report["Attack"][m] for m in metrics]

    x = np.arange(len(metrics))
    width = 0.35

    fig, ax = plt.subplots(figsize=(8, 5))

    bars1 = ax.bar(x - width/2, normal_scores, width, label="Normal", color="#2196F3")
    bars2 = ax.bar(x + width/2, attack_scores, width, label="Attack", color="#F44336")

    # Add value labels on bars
    for bar in bars1:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.005,
            f"{bar.get_height():.2f}",
            ha="center", va="bottom", fontsize=10
        )

    for bar in bars2:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.005,
            f"{bar.get_height():.2f}",
            ha="center", va="bottom", fontsize=10
        )

    ax.set_title("Classification Report — Precision, Recall, F1-Score", fontsize=13, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(["Precision", "Recall", "F1-Score"], fontsize=12)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("Score", fontsize=12)
    ax.legend(fontsize=11)

    plt.tight_layout()
    plt.savefig("static/charts/classification_report.png", dpi=150)
    plt.close()

    # Return raw values for dashboard table
    return {
        "normal": {
            "precision": round(report["Normal"]["precision"], 4),
            "recall":    round(report["Normal"]["recall"], 4),
            "f1":        round(report["Normal"]["f1-score"], 4),
        },
        "attack": {
            "precision": round(report["Attack"]["precision"], 4),
            "recall":    round(report["Attack"]["recall"], 4),
            "f1":        round(report["Attack"]["f1-score"], 4),
        }
    }


# ---------------- Model Comparison ----------------

def generate_model_comparison(X_train, y_train, X_test, y_test):
    """
    Train 4 models and compare their accuracies.
    """

    models = {
        "Random Forest":      RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
        "Decision Tree":      DecisionTreeClassifier(random_state=42),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "SVM":                SVC(kernel="rbf", random_state=42)
    }

    accuracies = {}

    for name, clf in models.items():
        clf.fit(X_train, y_train)
        acc = clf.score(X_test, y_test) * 100
        accuracies[name] = round(acc, 2)

    # Plot
    colors = ["#1565C0", "#388E3C", "#F57C00", "#C62828"]

    plt.figure(figsize=(9, 5))

    bars = plt.bar(
        list(accuracies.keys()),
        list(accuracies.values()),
        color=colors,
        edgecolor="black",
        linewidth=0.8
    )

    # Add value labels
    for bar, acc in zip(bars, accuracies.values()):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.2,
            f"{acc}%",
            ha="center", va="bottom", fontsize=11, fontweight="bold"
        )

    plt.title("Model Accuracy Comparison", fontsize=14, fontweight="bold")
    plt.ylabel("Accuracy (%)", fontsize=12)
    plt.ylim(0, 110)
    plt.xticks(fontsize=11)

    plt.tight_layout()
    plt.savefig("static/charts/model_comparison.png", dpi=150)
    plt.close()

    return accuracies
