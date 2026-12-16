#!/usr/bin/env python
# coding: utf-8

# # Chennai Weather Mini-Analysis
# 
# ## Overview
# 
# This notebook analyzes a **synthetic** sample of 12 daily Chennai weather rows dated January 1 to January 12, 2026. These values are illustrative and are not official or observed weather records.

# ## Load the data
# 
# The path candidates support running this notebook from the repository root, the `notebooks` folder, or the parent assessment folder.

# In[1]:


import csv
from pathlib import Path
from statistics import mean

data_candidates = (
    Path("../data/chennai_weather.csv"),
    Path("data/chennai_weather.csv"),
    Path("week1-assessment/data/chennai_weather.csv"),
)
data_path = next((path for path in data_candidates if path.is_file()), None)
if data_path is None:
    raise FileNotFoundError("Could not find data/chennai_weather.csv from the current working directory")

with data_path.open(newline="", encoding="utf-8") as csv_file:
    rows = list(csv.DictReader(csv_file))
if not rows:
    raise ValueError(f"No weather rows found in {data_path}")

for row in rows:
    row["mean_temp_c"] = float(row["mean_temp_c"])
    row["max_temp_c"] = float(row["max_temp_c"])
    row["rainfall_mm"] = float(row["rainfall_mm"])

print(f"Loaded {len(rows)} synthetic daily rows from {data_path}")


# ## Summary statistics
# 
# Calculate daily temperature and rainfall summaries. A timing cell demonstrates a simple check on this small in-memory sample.

# In[2]:


temperatures = [row["mean_temp_c"] for row in rows]
rainfall = [row["rainfall_mm"] for row in rows]
wettest_day = max(rows, key=lambda row: row["rainfall_mm"])

summary = {
    "days": len(rows),
    "mean_temperature_c": round(mean(temperatures), 2),
    "minimum_mean_temperature_c": min(temperatures),
    "maximum_mean_temperature_c": max(temperatures),
    "total_rainfall_mm": round(sum(rainfall), 1),
    "wet_days": sum(amount > 0 for amount in rainfall),
    "wettest_date": wettest_day["date"],
    "wettest_day_rainfall_mm": wettest_day["rainfall_mm"],
}
for name, value in summary.items():
    print(f"{name}: {value}")

get_ipython().run_line_magic('timeit', 'mean(temperatures)')


# ## Findings
# 
# All conclusions below describe only the synthetic sample; they should not be generalized to Chennai's climate.

# In[3]:


print(f"The sample covers {summary['days']} days, January 1 to January 12, 2026.")
print(f"Mean daily mean-temperature: {summary['mean_temperature_c']:.2f} C.")
print(f"Daily mean-temperature ranges from {summary['minimum_mean_temperature_c']:.1f} to {summary['maximum_mean_temperature_c']:.1f} C.")
print(f"Rainfall totals {summary['total_rainfall_mm']:.1f} mm across {summary['wet_days']} wet days.")
print(f"The maximum daily rainfall is {summary['wettest_day_rainfall_mm']:.1f} mm on {summary['wettest_date']}.")

