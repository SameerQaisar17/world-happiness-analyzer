import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset
file_path = Path(__file__).parent / "happiness_report.csv"

df = pd.read_csv(file_path)

# Clean dataset
df.columns = df.columns.str.strip()

df = df.drop_duplicates()
df = df.dropna(subset=["Country name", "Life Ladder"])

# Sort countries by happiness score
df = df.sort_values(by="Life Ladder", ascending=False)

# Basic analysis
print("\n🌍 WORLD HAPPINESS REPORT ANALYSIS")
print("=" * 45)

print(f"\nTotal countries: {df['Country name'].nunique()}")
print(f"Average happiness score: {df['Life Ladder'].mean():.2f}")

print("\n🏆 TOP 10 HAPPIEST COUNTRIES")
print(df.nlargest(10, "Life Ladder")[
    ["Country name", "Life Ladder"]
].to_string(index=False))

print("\n😔 10 LEAST HAPPY COUNTRIES")
print(df.nsmallest(10, "Life Ladder")[
    ["Country name", "Life Ladder"]
].to_string(index=False))

# GDP analysis
if "Log GDP per capita" in df.columns:
    print("\n💰 GDP AND HAPPINESS")
    print(
        df[["Log GDP per capita", "Life Ladder"]]
        .corr()
    )

# Social support analysis
if "Social support" in df.columns:
    print("\n🤝 SOCIAL SUPPORT AND HAPPINESS")
    print(
        df[["Social support", "Life Ladder"]]
        .corr()
    )

# Create visualizations
sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# Top 10 happiest countries
top_10 = df.nlargest(10, "Life Ladder")

sns.barplot(
    data=top_10,
    x="Life Ladder",
    y="Country name",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Top 10 Happiest Countries")

# Least happy countries
bottom_10 = df.nsmallest(10, "Life Ladder")

sns.barplot(
    data=bottom_10,
    x="Life Ladder",
    y="Country name",
    ax=axes[0, 1]
)
axes[0, 1].set_title("10 Least Happy Countries")

# GDP vs happiness
if "Log GDP per capita" in df.columns:
    sns.regplot(
        data=df,
        x="Log GDP per capita",
        y="Life Ladder",
        ax=axes[1, 0],
        scatter_kws={"alpha": 0.4}
    )
    axes[1, 0].set_title("GDP vs Happiness")

# Social support vs happiness
if "Social support" in df.columns:
    sns.regplot(
        data=df,
        x="Social support",
        y="Life Ladder",
        ax=axes[1, 1],
        scatter_kws={"alpha": 0.4}
    )
    axes[1, 1].set_title("Social Support vs Happiness")

plt.tight_layout()

output_path = Path(__file__).parent / "happiness_analysis.png"
plt.savefig(output_path, dpi=300, bbox_inches="tight")

print("\n📊 Analysis chart saved as happiness_analysis.png")

plt.show()