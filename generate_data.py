
import numpy as np
import pandas as pd

# Generate reproducible simulated data
rng = np.random.default_rng(42)

n_per_group = 10_000

# Version A: original landing page
control = pd.DataFrame({
    "user_id": [
        f"A{i:05d}"
        for i in range(1, n_per_group + 1)
    ],
    "group": "A",
    "converted": rng.binomial(
        1, 0.10, n_per_group
    )
})

# Version B: redesigned landing page
treatment = pd.DataFrame({
    "user_id": [
        f"B{i:05d}"
        for i in range(1, n_per_group + 1)
    ],
    "group": "B",
    "converted": rng.binomial(
        1, 0.11, n_per_group
    )
})

# Combine both experiment groups
df = pd.concat(
    [control, treatment],
    ignore_index=True
)

# Shuffle rows
df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Save the dataset
df.to_csv(
    "data/ab_test_data.csv",
    index=False
)

# Display basic results
print("Dataset created successfully!")
print("\nFirst five rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nGroup summary:")
print(
    df.groupby("group")["converted"]
    .agg(["count", "sum", "mean"])
)







# Final dataset validation
loaded_df = pd.read_csv("data/ab_test_data.csv")

assert len(loaded_df) == 20000, "Incorrect row count!"
assert loaded_df["user_id"].is_unique, "Duplicate user IDs found!"
assert set(loaded_df["group"].unique()) == {"A", "B"}
assert set(loaded_df["converted"].unique()).issubset({0, 1})
assert loaded_df["converted"].notna().all()

group_sizes = loaded_df["group"].value_counts()

assert group_sizes["A"] == 10000
assert group_sizes["B"] == 10000

print("\nVALIDATION PASSED!")
print("Total users:", len(loaded_df))
print("Unique users:", loaded_df["user_id"].nunique())
print("Missing values:", loaded_df.isnull().sum().sum())
print("\nConversion rates:")
print(loaded_df.groupby("group")["converted"].mean())
