import pandas as pd
import numpy as np
import torch
from torch.utils.data import Dataset


class WeatherWindowDatasetHorizon(Dataset):
    def __init__(self, csv_path, horizon_hours, window_size=6):
        """
        horizon_hours: 1, 3, 6, 12, or 24
        """
        self.df = pd.read_csv(csv_path, parse_dates=["time"])
        self.window_size = window_size
        self.horizon = horizon_hours

        self.feature_cols = ["rain", "temp", "wind", "humidity", "pressure"]
        self.reg_targets = ["rain", "temp", "wind"]

        self.cls_targets = [
            "cloudburst", "thunderstorm", "heatwave", "coldwave", "cyclone_like",
            "heavy_rain", "high_wind", "fog", "drought", "humidity_extreme"
        ]

        self.samples = self._build_samples()

    def _build_samples(self):
        samples = []

        for city in self.df["city"].unique():
            city_df = self.df[self.df["city"] == city].sort_values("time")

            X = city_df[self.feature_cols].values
            y_reg = city_df[self.reg_targets].values
            y_cls = city_df[self.cls_targets].astype(int).values

            max_index = len(city_df) - self.horizon

            for i in range(self.window_size, max_index):
                samples.append((
                    X[i - self.window_size:i],
                    y_reg[i + self.horizon],
                    y_cls[i + self.horizon]
                ))

        return samples

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        x, y_reg, y_cls = self.samples[idx]

        return (
            torch.tensor(x, dtype=torch.float32),
            torch.tensor(y_reg, dtype=torch.float32),
            torch.tensor(y_cls, dtype=torch.float32),
        )
