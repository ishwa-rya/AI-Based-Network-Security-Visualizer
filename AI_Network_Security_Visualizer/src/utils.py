import joblib

def save_model(model):

    joblib.dump(
        model,
        "model/random_forest.pkl"
    )

def load_model():

    return joblib.load(
        "model/random_forest.pkl"
    )