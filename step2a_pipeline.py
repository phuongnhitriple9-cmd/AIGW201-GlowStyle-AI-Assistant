"""Step 2A (Task 2): Cosmetics Data Cleaning, EDA, and Preprocessing Pipeline."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

RAW_PATH = "data/cosmetics_ecommerce.csv"
CLEAN_PATH = "data/cosmetics_clean.csv"
MODEL_FEATURES = [
    "Age", "UnitPriceUSD", "SessionMinutes", "PagesViewed",
    "CartItems", "PastOrders", "DiscountPct",
    "SkinType", "Channel", "Category",
]

def load_and_clean_data(path=RAW_PATH):
    """Load raw CSV, drop ID column, and impute missing numerical/categorical values."""
    df = pd.read_csv(path).drop(columns=["SessionID"])
    miss_num = int(df["SessionMinutes"].isna().sum())
    miss_cat = int(df["SkinType"].isna().sum())
    df["SessionMinutes"] = df["SessionMinutes"].fillna(df["SessionMinutes"].median())
    df["SkinType"] = df["SkinType"].fillna(df["SkinType"].mode()[0])
    print(f"Loaded {len(df)} sessions | Imputed {miss_num} SessionMinutes (median) & {miss_cat} SkinType (mode).")
    print(f"Overall conversion rate: {df['Purchased'].mean():.2%} | Total revenue: ${df['NetRevenueUSD'].sum():,.2f}")
    return df

def save_eda_plots(df, out_path="outputs/eda_cosmetics_analysis.png"):
    """Plot top-selling beauty products and numeric correlation matrix heatmap."""
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4))

    top_rev = (
        df[df["Purchased"] == 1].groupby("ProductName")["NetRevenueUSD"].sum()
        .sort_values(ascending=True).tail(6)
    )
    top_rev.plot(kind="barh", ax=axes[0], color="#e07a9a")
    axes[0].set(title="Top 6 Best-Selling Products by Net Revenue (USD)", xlabel="Net Revenue (USD)", ylabel="")
    axes[0].grid(axis="x", alpha=0.25)

    num_cols = ["SessionMinutes", "PagesViewed", "CartItems", "PastOrders", "DiscountPct", "Purchased"]
    corr = df[num_cols].corr()
    im = axes[1].imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    axes[1].set_xticks(range(len(num_cols)), num_cols, rotation=32, ha="right", fontsize=8.5)
    axes[1].set_yticks(range(len(num_cols)), num_cols, fontsize=8.5)
    axes[1].set_title("Correlation Matrix (Behavior & Conversion)")
    for i in range(len(num_cols)):
        for j in range(len(num_cols)):
            axes[1].text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=axes[1], fraction=0.046)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

def prepare_ml_data(df):
    """One-hot encode categoricals, split stratified 80/20, and fit StandardScaler on train."""
    X = pd.get_dummies(df[MODEL_FEATURES], drop_first=True, dtype=float)
    y = df["Purchased"].values
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, list(X.columns)

if __name__ == "__main__":
    clean_df = load_and_clean_data()
    clean_df.to_csv(CLEAN_PATH, index=False)
    save_eda_plots(clean_df)
    X_tr, X_te, y_tr, y_te, _, cols = prepare_ml_data(clean_df)
    print(f"Preprocessed shapes -> Train: {X_tr.shape}, Test: {X_te.shape} ({len(cols)} features)")
    print("Saved cleaned dataset and outputs/eda_cosmetics_analysis.png")
