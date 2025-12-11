# cleaning.py
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import json
import os

# ------------------- 1. PATH SETUP (ROBUST) -------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DATASET_DIR = PROJECT_ROOT / "dataset"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

# Ensure outputs folder exists
os.makedirs(OUTPUTS_DIR, exist_ok=True)

csv_path = DATASET_DIR / "INvideos.csv"
category_json_path = DATASET_DIR / "IN_category_id.json"

print("Project root:", PROJECT_ROOT)
print("Dataset path:", csv_path)

# ------------------- 2. LOAD DATA -------------------
if not csv_path.exists():
    raise FileNotFoundError(f"Could not find dataset file at: {csv_path}")

df = pd.read_csv(csv_path, encoding="latin1")

# ------------------- 3. CLEAN COLUMN NAMES -------------------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nCleaned column names:")
print(df.columns)

# ------------------- 4. EXPLORE DATA -------------------
print("\n===== DATA INFO =====")
print(df.info())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATES =====")
print(df.duplicated().sum())

print("\n===== FIRST 5 ROWS =====")
print(df.head())

# ------------------- 5. CLEANING STEPS -------------------

# 5.1 Remove duplicates
df = df.drop_duplicates()
print("\nDuplicates removed. New shape:", df.shape)

# 5.2 Fill missing description
df['description'] = df['description'].fillna("No description available")

# 5.3 Convert dates
df['trending_date'] = pd.to_datetime(df['trending_date'], format="%y.%d.%m", errors='coerce')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# 5.4 Clean text columns
df['title'] = df['title'].astype(str).str.strip()
df['channel_title'] = df['channel_title'].astype(str).str.strip()
df['tags'] = df['tags'].astype(str).str.replace('"', "").str.replace("'", "")
df['description'] = df['description'].astype(str).str.strip()


# ------------------- 6. OUTLIER DETECTION -------------------
print("\n===== OUTLIER DETECTION =====")

numeric_cols = ["views", "likes", "dislikes", "comment_count"]

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"{col}: {len(outliers)} outliers detected")


# ------------------- 7. SAVE CLEANED DATA -------------------
cleaned_csv_path = OUTPUTS_DIR / "INvideos_cleaned.csv"
df.to_csv(cleaned_csv_path, index=False)
print("\nCleaned dataset saved to:", cleaned_csv_path)


# ------------------- 8. CATEGORY MERGING -------------------
print("\nMerging category names...")

if not category_json_path.exists():
    raise FileNotFoundError(f"Category JSON not found at: {category_json_path}")

with open(category_json_path, "r", encoding="utf-8") as f:
    data = json.load(f)


# Flatten JSON and extract category names
categories = pd.json_normalize(data["items"])[["id", "snippet.title"]]
categories.columns = ["category_id", "category_name"]
categories["category_id"] = categories["category_id"].astype(int)

df = df.merge(categories, on="category_id", how="left")

print("\nCategory names merged!")
print(df[["category_id", "category_name"]].head())


# ------------------- 9. SAVE FINAL DATASET -------------------
final_csv_path = OUTPUTS_DIR / "INvideos_final.csv"
df.to_csv(final_csv_path, index=False)
print("\nFinal dataset saved to:", final_csv_path)


# ------------------- 10. SAVE VIEWS DISTRIBUTION PLOT -------------------
plt.figure(figsize=(8,5))
df["views"].hist(bins=50)
plt.title("Views Distribution")
plt.xlabel("Views")
plt.ylabel("Frequency")

plot_path = OUTPUTS_DIR / "views_distribution.png"
plt.savefig(plot_path, bbox_inches="tight")
plt.close()

print("\nViews distribution plot saved to:", plot_path)


top_views = df.sort_values(by="views", ascending=False).head(10)
print("\n===== TOP 10 MOST VIEWED VIDEOS =====")
print(top_views[["title", "channel_title", "views", "likes", "category_name"]])

category_counts = df["category_name"].value_counts()
print("\n===== VIDEO COUNT BY CATEGORY =====")
print(category_counts)

plt.figure(figsize=(10,5))
category_counts.plot(kind="bar")
plt.title("Video Count by Category")
plt.xlabel("Category")
plt.ylabel("Number of Videos")
plot_path2 = OUTPUTS_DIR / "category_video_counts.png"
plt.savefig(plot_path2, bbox_inches="tight")
plt.close()
print("Saved plot:", plot_path2)

views_by_cat = df.groupby("category_name")["views"].sum().sort_values(ascending=False)
print("\n===== TOTAL VIEWS BY CATEGORY =====")
print(views_by_cat)

plt.figure(figsize=(10,5))
views_by_cat.plot(kind="bar")
plt.title("Total Views by Category")
plt.xlabel("Category")
plt.ylabel("Total Views")
plot_path3 = OUTPUTS_DIR / "category_total_views.png"
plt.savefig(plot_path3, bbox_inches="tight")
plt.close()
print("Saved plot:", plot_path3)

plt.figure(figsize=(7,5))
plt.scatter(df["views"], df["likes"], alpha=0.3)
plt.title("Likes vs Views")
plt.xlabel("Views")
plt.ylabel("Likes")
plot_path4 = OUTPUTS_DIR / "likes_vs_views.png"
plt.savefig(plot_path4, bbox_inches="tight")
plt.close()
print("Saved plot:", plot_path4)

import seaborn as sns

plt.figure(figsize=(7,5))
sns.heatmap(df[["views", "likes", "dislikes", "comment_count"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plot_path5 = OUTPUTS_DIR / "correlation_heatmap.png"
plt.savefig(plot_path5, bbox_inches="tight")
plt.close()
print("Saved plot:", plot_path5)

# ------------------- 11. TOP 10 MOST VIEWED VIDEOS -------------------
top_views = df.sort_values(by="views", ascending=False).head(10)
print("\n===== TOP 10 MOST VIEWED VIDEOS =====")
print(top_views[["title", "channel_title", "views", "likes", "category_name"]])

# ------------------- 12. VIDEO COUNT BY CATEGORY -------------------
category_counts = df["category_name"].value_counts()
print("\n===== VIDEO COUNT BY CATEGORY =====")
print(category_counts)

plt.figure(figsize=(10,5))
category_counts.plot(kind="bar")
plt.title("Video Count by Category")
plt.xlabel("Category")
plt.ylabel("Number of Videos")
plot_cat_count = OUTPUTS_DIR / "category_video_counts.png"
plt.savefig(plot_cat_count, bbox_inches="tight")
plt.close()
print("Saved:", plot_cat_count)

# ------------------- 13. TOTAL VIEWS BY CATEGORY -------------------
views_by_cat = df.groupby("category_name")["views"].sum().sort_values(ascending=False)
print("\n===== TOTAL VIEWS BY CATEGORY =====")
print(views_by_cat)

plt.figure(figsize=(10,5))
views_by_cat.plot(kind="bar", color="orange")
plt.title("Total Views by Category")
plt.xlabel("Category")
plt.ylabel("Total Views")
plot_cat_views = OUTPUTS_DIR / "category_total_views.png"
plt.savefig(plot_cat_views, bbox_inches="tight")
plt.close()
print("Saved:", plot_cat_views)

# ------------------- 14. LIKES VS VIEWS SCATTER PLOT -------------------
plt.figure(figsize=(7,5))
plt.scatter(df["views"], df["likes"], alpha=0.3)
plt.title("Likes vs Views")
plt.xlabel("Views")
plt.ylabel("Likes")
plot_scatter = OUTPUTS_DIR / "likes_vs_views.png"
plt.savefig(plot_scatter, bbox_inches="tight")
plt.close()
print("Saved:", plot_scatter)

# ------------------- 15. CORRELATION HEATMAP -------------------
import seaborn as sns

plt.figure(figsize=(7,5))
sns.heatmap(
    df[["views", "likes", "dislikes", "comment_count"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plot_heatmap = OUTPUTS_DIR / "correlation_heatmap.png"
plt.savefig(plot_heatmap, bbox_inches="tight")
plt.close()
print("Saved:", plot_heatmap)
