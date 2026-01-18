import pandas as pd

INPUT = "data/processed/nasa_power_labeled.csv"
OUTPUT = "data/processed/nasa_power_labeled_v2.csv"

def main():
    df = pd.read_csv(INPUT)

    # Existing labels (if not present, create dummy)
    base_labels = ["cloudburst","thunderstorm","heatwave","coldwave","cyclone_like"]
    for col in base_labels:
        if col not in df.columns:
            df[col] = 0

    # New labels
    df["heavy_rain"] = (df["rain"] > 20).astype(int)
    df["high_wind"] = (df["wind"] > 8).astype(int)
    df["fog"] = ((df["humidity"] > 90) & (df["temp"] < 15)).astype(int)
    df["drought"] = (df["rain"] < 0.1).astype(int)
    df["humidity_extreme"] = (df["humidity"] > 90).astype(int)

    df.to_csv(OUTPUT, index=False)

    print("Saved:", OUTPUT)
    print("Columns now:", df.columns.tolist())

if __name__ == "__main__":
    main()
