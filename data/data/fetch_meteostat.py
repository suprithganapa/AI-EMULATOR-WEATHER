from meteostat import stations, hourly, config, Point
from datetime import datetime
import pandas as pd

config.block_large_requests = False

cities = {
    "Bangalore": (12.97, 77.59),
    "Delhi": (28.61, 77.20),
    "Mumbai": (19.07, 72.87)
}

start = datetime(2018, 1, 1)
end = datetime(2024, 1, 1)

rows = []

for city, (lat, lon) in cities.items():
    print(f"Fetching data for {city}...")

    point = Point(lat, lon)
    stations_df = stations.nearby(point)

    if stations_df is None or stations_df.empty:
        print(f"No station found for {city}")
        continue

    station_id = stations_df.index[0]
    print(f"Using station: {station_id}")

    data = hourly(station_id, start, end).fetch()

    if data is None or len(data) == 0:
        print(f"No data for {city}")
        continue

    data = data.reset_index()

    for _, r in data.iterrows():
        rows.append([
            city,
            r["time"],
            0 if pd.isna(r.get("prcp")) else r.get("prcp"),
            r.get("temp"),
            r.get("wspd"),
            r.get("rhum"),
            r.get("pres")
        ])

df = pd.DataFrame(rows, columns=[
    "city", "time", "rain", "temp", "wind", "humidity", "pressure"
])

df.dropna(inplace=True)

df.to_csv("datasets/weather.csv", index=False)

print("\nDataset created successfully!")
print("Total rows:", len(df))
