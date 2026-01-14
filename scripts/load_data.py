import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

def load_csv_files():
    data = {}
    for file in DATA_DIR.glob("*.csv"):
        try:
            df = pd.read_csv(file)
            if df.empty:
                print(f"⚠️ Skipping empty CSV file: {file.name}")
                continue
            data[file.stem] = df
        except pd.errors.EmptyDataError:
            print(f"⚠️ EmptyDataError in file: {file.name}")
    return data

def load_text_files():
    texts = {}
    for file in DATA_DIR.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                print(f"⚠️ Skipping empty TXT file: {file.name}")
                continue
            texts[file.stem] = content
    return texts

if __name__ == "__main__":
    csv_data = load_csv_files()
    text_data = load_text_files()

    print("\n✅ Loaded CSV files:")
    for k, v in csv_data.items():
        print(f" - {k}: {v.shape}")

    print("\n✅ Loaded Text files:")
    for k, v in text_data.items():
        print(f" - {k}: {len(v)} characters")
