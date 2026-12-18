import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load trained model
model = joblib.load("model/random_forest.pkl")

# NSL-KDD Dataset Column Names
columns = [
    'duration','protocol_type','service','flag','src_bytes','dst_bytes',
    'land','wrong_fragment','urgent','hot','num_failed_logins',
    'logged_in','num_compromised','root_shell','su_attempted',
    'num_root','num_file_creations','num_shells','num_access_files',
    'num_outbound_cmds','is_host_login','is_guest_login','count',
    'srv_count','serror_rate','srv_serror_rate','rerror_rate',
    'srv_rerror_rate','same_srv_rate','diff_srv_rate',
    'srv_diff_host_rate','dst_host_count','dst_host_srv_count',
    'dst_host_same_srv_rate','dst_host_diff_srv_rate',
    'dst_host_same_src_port_rate','dst_host_srv_diff_host_rate',
    'dst_host_serror_rate','dst_host_srv_serror_rate',
    'dst_host_rerror_rate','dst_host_srv_rerror_rate',
    'label',
    'difficulty'
]

# Attack label mapping:
# 'normal' -> 0, everything else -> 1
ATTACK_LABELS = {
    'normal': 0
}


def preprocess_data(filepath, return_labels=False):
    """
    Load and preprocess uploaded NSL-KDD file.
    If return_labels=True, also return the true binary labels.
    """

    df = pd.read_csv(filepath, names=columns)

    # Extract true labels before dropping
    if return_labels:
        y_true = df["label"].apply(
            lambda x: 0 if str(x).strip().lower() == "normal" else 1
        ).values

    # Remove unnecessary columns
    df.drop(["label", "difficulty"], axis=1, inplace=True)

    # Encode categorical columns
    encoder = LabelEncoder()

    categorical_columns = ["protocol_type", "service", "flag"]

    for col in categorical_columns:
        df[col] = encoder.fit_transform(df[col])

    if return_labels:
        return df, y_true

    return df


def predict_file(filepath):
    """
    Predict uploaded dataset. Returns (predictions, X, y_true).
    """

    data, y_true = preprocess_data(filepath, return_labels=True)

    prediction = model.predict(data)

    return prediction, data, y_true


def prediction_summary(prediction):
    """
    Calculate dashboard statistics.
    """

    total_records = len(prediction)
    normal_count  = (prediction == 0).sum()
    attack_count  = (prediction == 1).sum()

    return {
        "total_records": total_records,
        "normal_count":  int(normal_count),
        "attack_count":  int(attack_count)
    }


def single_prediction(prediction):
    """
    Convert prediction to text.
    """

    if prediction == 0:
        return "Normal Traffic"

    return "Attack Detected"
