from sklearn.model_selection import train_test_split

from src.preprocessing import load_data
from src.model_training import train_model
from src.evaluation import evaluate
from src.visualization import plot_confusion_matrix
from src.utils import save_model


print("=" * 50)
print("AI-Based Network Security Visualizer")
print("Random Forest Model Training")
print("=" * 50)

# Load Dataset
X, y = load_data("dataset/KDDTrain+.txt")

print("Dataset Loaded Successfully!")
print("Total Records :", len(X))

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Started...")

# Train Model
model = train_model(X_train, y_train)

print("Training Completed!")

# Evaluate Model
accuracy, matrix, report = evaluate(model, X_test, y_test)

print("\n" + "=" * 50)
print(f"Model Accuracy : {accuracy * 100:.2f}%")
print("=" * 50)

print("\nClassification Report")
print(report)

print("\nConfusion Matrix")
print(matrix)

# Save Model
save_model(model)

# Save Confusion Matrix Image
plot_confusion_matrix(matrix)

print("\nModel Saved Successfully!")
print("Location : model/random_forest.pkl")

print("\nConfusion Matrix Saved!")
print("Location : static/charts/confusion_matrix.png")