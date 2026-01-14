import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw/drone_models_india.csv")

def recommend_drone(
    budget: int,
    use_case: str,
    payload_required: float
):
    df = pd.read_csv(DATA_PATH)

    filtered = df[
        (df["price_inr"] <= budget) &
        (df["payload_kg"] >= payload_required) &
        (df["use_case"].str.lower() == use_case.lower())
    ]

    if filtered.empty:
        return {"message": "No suitable drone found"}

    return filtered.to_dict(orient="records")
