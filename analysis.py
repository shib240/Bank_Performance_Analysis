import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("bank_data.csv")

# Clean Year column
df["Year"] = df["Year"].astype(int)

# If ROA and ROE are still decimals, convert them to percentage
df["ROA"] = df["ROA"] * 100
df["ROE"] = df["ROE"] * 100

# -------------------------------
# ROE Comparison for 2024
# -------------------------------
df_2024 = df[df["Year"] == 2024]

plt.figure()
plt.bar(df_2024["Bank"], df_2024["ROE"])
plt.title("ROE Comparison of Big 4 Australian Banks - 2024")
plt.xlabel("Bank")
plt.ylabel("ROE (%)")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("roe_2024.png", dpi=200)
plt.show()

# -------------------------------
# ROA Trend from 2020 to 2024
# -------------------------------
plt.figure()

for bank in df["Bank"].unique():
    bank_data = df[df["Bank"] == bank].sort_values("Year")
    plt.plot(bank_data["Year"], bank_data["ROA"], marker="o", label=bank)

plt.title("ROA Trend of Big 4 Australian Banks (2020–2024)")
plt.xlabel("Year")
plt.ylabel("ROA (%)")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("roa_trend.png", dpi=200)
plt.show()

# -------------------------------
# Top 2 Banks in 2024 by ROE
# -------------------------------
top2 = df_2024.sort_values("ROE", ascending=False).head(2)

print("Top 2 banks in 2024 by ROE:")
print(top2[["Bank", "ROE"]])

# -------------------------------
# Average Performance Over 5 Years
# -------------------------------
average_performance = (
    df.groupby("Bank")[["ROA", "ROE"]]
    .mean()
    .sort_values("ROE", ascending=False)
)

print("\nAverage performance over 5 years:")
print(average_performance)

# -------------------------------
# Best Overall Bank by Average ROE
# -------------------------------
best_overall_bank = average_performance.index[0]

print("\nBest overall bank based on average ROE:", best_overall_bank)

import os

# Folder name
folder_name = "bank-analysis"

# Create folder
os.makedirs(folder_name, exist_ok=True)

# Create requirements.txt
with open(f"{folder_name}/requirements.txt", "w") as f:
    f.write("pandas\nmatplotlib\n")

# Create .gitignore
with open(f"{folder_name}/.gitignore", "w") as f:
    f.write("__pycache__/\n*.pyc\n.ipynb_checkpoints/\n.DS_Store\n")

# Create README.md
with open(f"{folder_name}/README.md", "w") as f:
    f.write("# Australian Bank Analysis\n\nPython project analyzing banks using ROA and ROE.\n")

print("Folder and files created successfully!")
