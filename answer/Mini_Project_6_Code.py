import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("cars.csv")
print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print("duplicates:", df.duplicated().sum())

df = df.drop_duplicates()
df["Year"] = pd.to_datetime(df["Year"]).dt.year
for col in ["Miles_per_Gallon", "Horsepower"]:
    df[col] = df[col].fillna(df.groupby("Cylinders")[col].transform("median"))
df = df.dropna(subset=["Miles_per_Gallon", "Horsepower"])
print("after cleaning:", df.shape, df.isna().sum().sum())

num = ["Miles_per_Gallon", "Cylinders", "Displacement", "Horsepower", "Weight_in_lbs", "Acceleration", "Year"]
print(df.describe().round(2))
print(df["Origin"].value_counts())
print(df["Cylinders"].value_counts().sort_index())
print(df.groupby("Origin")[["Miles_per_Gallon", "Horsepower", "Weight_in_lbs"]].mean().round(2))
print(df.groupby("Year")["Miles_per_Gallon"].mean().round(2))
print(df.groupby("Cylinders")["Miles_per_Gallon"].mean().round(2))
corr = df[num].corr()
print(corr.round(2))
q1, q3 = df["Horsepower"].quantile([0.25, 0.75])
iqr = q3 - q1
print("hp outliers:", ((df["Horsepower"] > q3 + 1.5 * iqr) | (df["Horsepower"] < q1 - 1.5 * iqr)).sum())

plt.rcParams.update({"figure.dpi": 130, "axes.spines.top": False, "axes.spines.right": False})
colors = {"USA": "#1F77B4", "Europe": "#2CA02C", "Japan": "#D62728"}

fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(df["Miles_per_Gallon"], bins=20, color="#1F77B4", edgecolor="white")
ax.axvline(df["Miles_per_Gallon"].mean(), color="black", linestyle="--", label="Mean")
ax.set_title("Distribution of Fuel Efficiency"); ax.set_xlabel("Miles per gallon"); ax.set_ylabel("Number of cars"); ax.legend()
fig.tight_layout(); fig.savefig("fig/1_mpg_hist.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
order = ["USA", "Europe", "Japan"]
ax.boxplot([df.loc[df["Origin"] == o, "Miles_per_Gallon"] for o in order], tick_labels=order)
ax.set_title("Fuel Efficiency by Origin"); ax.set_ylabel("Miles per gallon")
fig.tight_layout(); fig.savefig("fig/2_mpg_by_origin.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
for o in order:
    s = df[df["Origin"] == o]
    ax.scatter(s["Weight_in_lbs"], s["Miles_per_Gallon"], s=18, alpha=0.7, color=colors[o], label=o)
m, b = np.polyfit(df["Weight_in_lbs"], df["Miles_per_Gallon"], 1)
xs = np.linspace(df["Weight_in_lbs"].min(), df["Weight_in_lbs"].max(), 50)
ax.plot(xs, m * xs + b, color="black", linewidth=1)
ax.set_title("Weight vs Fuel Efficiency"); ax.set_xlabel("Weight (lbs)"); ax.set_ylabel("Miles per gallon"); ax.legend()
fig.tight_layout(); fig.savefig("fig/3_weight_vs_mpg.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
yr = df.groupby("Year")["Miles_per_Gallon"].mean()
ax.plot(yr.index, yr.values, marker="o", color="#1F77B4")
ax.set_title("Average Fuel Efficiency by Model Year"); ax.set_xlabel("Model year"); ax.set_ylabel("Average MPG")
fig.tight_layout(); fig.savefig("fig/4_mpg_by_year.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6.2, 5))
im = ax.imshow(corr.values, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(num))); ax.set_yticks(range(len(num)))
ax.set_xticklabels(num, rotation=45, ha="right"); ax.set_yticklabels(num)
for i in range(len(num)):
    for j in range(len(num)):
        ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", fontsize=7)
fig.colorbar(im, ax=ax, shrink=0.8); ax.set_title("Correlation Matrix")
fig.tight_layout(); fig.savefig("fig/5_correlation.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
cnt = df.groupby(["Cylinders", "Origin"]).size().unstack(fill_value=0)[order]
cnt.plot(kind="bar", stacked=True, ax=ax, color=[colors[o] for o in order])
ax.set_title("Cars by Cylinders and Origin"); ax.set_xlabel("Cylinders"); ax.set_ylabel("Number of cars"); plt.setp(ax.get_xticklabels(), rotation=0)
fig.tight_layout(); fig.savefig("fig/6_cylinders_origin.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
sc = ax.scatter(df["Horsepower"], df["Acceleration"], c=df["Cylinders"], cmap="viridis", s=18)
fig.colorbar(sc, label="Cylinders")
ax.set_title("Horsepower vs Acceleration Time"); ax.set_xlabel("Horsepower"); ax.set_ylabel("Seconds to accelerate")
fig.tight_layout(); fig.savefig("fig/7_hp_vs_accel.png"); plt.close(fig)

df.to_csv("cars_clean.csv", index=False)
