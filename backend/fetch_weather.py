import numpy as np

def fetch_last_hours(city: str, hours=6):
    # Dummy realistic data for now
    data = []

    for _ in range(hours):
        data.append([
            np.random.uniform(0, 10),   # rain
            np.random.uniform(20, 30),  # temp
            np.random.uniform(0, 5),    # wind
            np.random.uniform(50, 90),  # humidity
            np.random.uniform(990, 1020) # pressure
        ])

    return np.array(data)
