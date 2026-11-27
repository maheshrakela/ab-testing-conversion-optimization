# A/B Testing: Conversion Optimization

An exploratory A/B testing project comparing conversion rates for a simulated
landing-page redesign. The analysis covers data validation, exploratory
analysis, hypothesis tests, confidence intervals, and experiment power and
sample-size planning.

## Project contents

- `notebooks/ab_testing_analysis.ipynb` — end-to-end analysis
- `notebooks/EDA_Project.py` — exploratory data analysis script
- `data/ab_test_data.csv` — simulated experiment data for 20,000 users
- `reports/AB_Testing_Dashboard.xlsx` — Excel dashboard
- `generate_data.py` — reproducible data generator

The dataset is simulated; it does not represent actual users or a real
experiment. The observed conversion-rate difference alone should not be used
to make a product-launch decision.

## Results

In the included simulated dataset, Version A has a 9.85% conversion rate and
Version B has an 11.17% conversion rate, an observed lift of 1.32 percentage
points (13.40% relative). The notebook also performs chi-square and
two-proportion z-tests, estimates confidence intervals, and explores sample
size and statistical power.

## Requirements

- Python 3.10 or newer
- Packages listed in `requirements.txt`

## Run locally

From the project root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python generate_data.py
jupyter notebook notebooks/ab_testing_analysis.ipynb
```

The notebook reads `data/ab_test_data.csv`. Run `generate_data.py` from the
project root to recreate the deterministic simulated dataset.
