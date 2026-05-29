import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

df = pd.DataFrame({
    "area": np.random.randint(500, 4000, n),
    "bedrooms": np.random.randint(1, 6, n),
    "bathrooms": np.random.randint(1, 4, n),
    "age": np.random.randint(0, 40, n),
    "location_score": np.random.randint(1, 10, n)
})

# price formula (simulated real-world logic)
df["price"] = (
    df["area"] * 3000 +
    df["bedrooms"] * 50000 +
    df["bathrooms"] * 40000 +
    df["location_score"] * 80000 -
    df["age"] * 10000 +
    np.random.randint(-50000, 50000, n)
)

df.to_csv("data/houses.csv", index=False)

print("Dataset created:", df.shape)