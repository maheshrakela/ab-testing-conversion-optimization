# %%

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the CSV from the data folder
df = pd.read_csv("../data/ab_test_data.csv")

print("Dataset loaded successfully!")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

df.head()


# %%

# Inspect column data types and non-null values
df.info()

print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nDuplicate user IDs:")
print(df["user_id"].duplicated().sum())

print("\nUnique group values:")
print(df["group"].unique())

print("\nUnique conversion values:")
print(sorted(df["converted"].unique()))


# %%

# Keep the original data unchanged
df_clean = df.copy()

# Validate required columns
required_columns = {"user_id", "group", "converted"}

assert required_columns.issubset(df_clean.columns), (
    "Required columns are missing!"
)

# Validate missing values
assert not df_clean[list(required_columns)].isnull().any().any(), (
    "Missing values found!"
)

# Validate unique users
assert df_clean["user_id"].is_unique, (
    "Duplicate users found!"
)

# Validate experiment groups
assert set(df_clean["group"].unique()) == {"A", "B"}, (
    "Unexpected experiment group!"
)

# Validate binary conversion values
assert set(df_clean["converted"].unique()).issubset({0, 1}), (
    "Invalid conversion values!"
)

# Validate equal allocation
group_counts = df_clean["group"].value_counts()

assert group_counts["A"] == 10000
assert group_counts["B"] == 10000

print("All data quality checks passed!")
print("Rows available for analysis:", len(df_clean))


# %%

summary = (
    df_clean.groupby("group")
    .agg(
        total_users=("user_id", "nunique"),
        conversions=("converted", "sum"),
        conversion_rate=("converted", "mean")
    )
)

# Convert rate into a percentage for easier interpretation
summary["conversion_rate_pct"] = (
    summary["conversion_rate"] * 100
)

print(summary.round(4))


# %%

rate_a = summary.loc["A", "conversion_rate"]
rate_b = summary.loc["B", "conversion_rate"]

# Absolute difference in conversion rates
absolute_lift = rate_b - rate_a

# Relative percentage change compared with A
relative_lift = (rate_b - rate_a) / rate_a * 100

print(f"Version A conversion rate: {rate_a:.2%}")
print(f"Version B conversion rate: {rate_b:.2%}")
print(f"Absolute lift: {absolute_lift * 100:.2f} percentage points")
print(f"Relative lift: {relative_lift:.2f}%")


# %%

# Prepare chart data
rates = summary["conversion_rate_pct"]

plt.figure(figsize=(8, 5))

bars = plt.bar(
    rates.index,
    rates.values,
    tick_label=["Version A (Control)", "Version B (Treatment)"]
)

plt.title("A/B Test: Conversion Rate Comparison")
plt.xlabel("Experiment Version")
plt.ylabel("Conversion Rate (%)")

plt.ylim(0, max(rates.values) * 1.2)

# Display percentages above each bar
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.2f}%",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.show()


# %% [markdown]
#
#
# ## Exploratory Data Analysis — Findings
#
# ### Data Quality
# - Total eligible users: 20,000
# - Version A users: 10,000
# - Version B users: 10,000
# - Missing values: 0
# - Duplicate user IDs: 0
#
# ### Conversion Performance
# - Version A conversion rate:  0.0985
# - Version B conversion rate:  0.1117
# - Absolute lift: 1.32 percentage points
# - Relative lift: 13.40%
#
# ### Preliminary Observation
# Version B has the higher observed conversion rate (0.1117) and the size of the difference is 0.0132.
#
# ### Important Limitation
# These are simulated data. The observed difference alone does
# not establish that the redesign is effective. Statistical
# testing is required before recommending a launch.
