"""Step 0: Generate Reproducible Cosmetics E-Commerce Dataset & Verify Environment."""

import os
import numpy as np
import pandas as pd
import sklearn
import tensorflow as tf
from dotenv import load_dotenv
from google import genai

# Catalog inspired by Asian beauty e-commerce (e.g., YesStyle K-Beauty lines)
PRODUCTS = [
    ("Relief Sun SPF50+ Sunscreen", "Sunscreen", 18.0, "Centella Soothing Toner"),
    ("Vitamin C Glow Serum", "Serum", 24.0, "Relief Sun SPF50+ Sunscreen"),
    ("Snail Mucin Power Essence", "Serum", 22.0, "Barrier Ceramide Cream"),
    ("Heartleaf Cleansing Oil", "Cleanser", 20.0, "Low-pH Foaming Cleanser"),
    ("Centella Soothing Toner", "Toner", 19.0, "Vitamin C Glow Serum"),
    ("Velvet Blur Lip Tint", "Makeup", 14.0, "Dewy Glow Cushion"),
    ("Dewy Glow Cushion", "Makeup", 28.0, "Velvet Blur Lip Tint"),
    ("Barrier Ceramide Cream", "Moisturizer", 26.0, "Snail Mucin Power Essence"),
    ("Collagen Hydrogel Sheet Mask", "Mask", 12.0, "Centella Soothing Toner"),
    ("Low-pH Foaming Cleanser", "Cleanser", 15.0, "Heartleaf Cleansing Oil"),
]
PROD_WEIGHTS = [0.16, 0.14, 0.12, 0.11, 0.10, 0.11, 0.08, 0.07, 0.06, 0.05]
SKIN_TYPES = ["Oily", "Dry", "Combination", "Sensitive"]
CHANNELS = ["Mobile App", "Instagram", "TikTok", "Direct Web"]
DISCOUNTS = [0, 10, 20, 30]

def generate_cosmetics_dataset(n_rows=6000, seed=42, out_path="data/cosmetics_ecommerce.csv"):
    """Create a realistic beauty e-commerce user-behavior and transaction dataset."""
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(PRODUCTS), size=n_rows, p=PROD_WEIGHTS)
    product_names = [PRODUCTS[i][0] for i in idx]
    categories = [PRODUCTS[i][1] for i in idx]
    unit_prices = np.array([PRODUCTS[i][2] for i in idx])

    # Co-viewed / cross-sell paired product (70% routine match, 30% discovery)
    paired_products = [
        PRODUCTS[i][3] if rng.random() < 0.70 else PRODUCTS[rng.integers(len(PRODUCTS))][0]
        for i in idx
    ]
    age = rng.integers(18, 46, size=n_rows)
    skin_type = rng.choice(SKIN_TYPES, size=n_rows, p=[0.30, 0.22, 0.30, 0.18])
    channel = rng.choice(CHANNELS, size=n_rows, p=[0.40, 0.25, 0.20, 0.15])
    session_min = np.round(rng.gamma(shape=2.6, scale=2.5, size=n_rows).clip(0.5, 30.0), 1)
    pages_viewed = np.clip((session_min * rng.uniform(0.9, 1.8, size=n_rows)).astype(int) + 1, 1, 35)
    cart_items = rng.choice([0, 1, 2, 3, 4, 5], size=n_rows, p=[0.18, 0.30, 0.25, 0.15, 0.08, 0.04])
    past_orders = rng.poisson(lam=2.4, size=n_rows).clip(0, 15)
    discount_pct = rng.choice(DISCOUNTS, size=n_rows, p=[0.30, 0.32, 0.25, 0.13])

    # Non-linear conversion probability model driven by engagement, loyalty, and promo fit
    promo_lift = np.where(discount_pct == 0, -0.55,
                 np.where(discount_pct == 10, 0.25,
                 np.where(discount_pct == 20, 0.95, 1.10)))
    channel_lift = np.where(channel == "Mobile App", 0.35, np.where(channel == "TikTok", 0.20, 0.0))
    cat_lift = np.where(np.isin(categories, ["Sunscreen", "Serum", "Makeup"]), 0.25, 0.0)
    interaction = 0.22 * (cart_items >= 2) * (discount_pct >= 10)
    logit = (
        -3.1 + 0.14 * session_min + 0.06 * pages_viewed + 0.75 * cart_items
        + 0.24 * past_orders + promo_lift + channel_lift + cat_lift + interaction
        - 0.025 * np.maximum(unit_prices - 20, 0) + rng.normal(0, 0.45, size=n_rows)
    )
    prob = 1.0 / (1.0 + np.exp(-logit))
    purchased = (rng.random(n_rows) < prob).astype(int)

    qty = np.where(purchased == 1, np.maximum(cart_items, 1), 0)
    net_revenue = np.round(qty * unit_prices * (1.0 - discount_pct / 100.0), 2)
    # Assume 45% unit cost of goods sold (COGS) to evaluate real discount profitability
    net_profit = np.round(np.where(purchased == 1, net_revenue - qty * unit_prices * 0.45, 0.0), 2)

    df = pd.DataFrame({
        "SessionID": [f"GS-{100000 + i}" for i in range(n_rows)],
        "Age": age,
        "SkinType": skin_type,
        "Channel": channel,
        "ProductName": product_names,
        "Category": categories,
        "PairedProduct": paired_products,
        "UnitPriceUSD": unit_prices,
        "SessionMinutes": session_min,
        "PagesViewed": pages_viewed,
        "CartItems": cart_items,
        "PastOrders": past_orders,
        "DiscountPct": discount_pct,
        "Purchased": purchased,
        "NetRevenueUSD": net_revenue,
        "NetProfitUSD": net_profit,
    })

    # Inject small realistic missingness (~0.5%) for Week 4 data-cleaning demonstration
    miss_sess = rng.choice(n_rows, size=24, replace=False)
    miss_skin = rng.choice(n_rows, size=18, replace=False)
    df.loc[miss_sess, "SessionMinutes"] = np.nan
    df.loc[miss_skin, "SkinType"] = np.nan
    df.to_csv(out_path, index=False)
    return df

if __name__ == "__main__":
    load_dotenv()
    df = generate_cosmetics_dataset()
    print("Libraries OK -> pandas:", pd.__version__, "| sklearn:", sklearn.__version__,
          "| tf:", tf.__version__, "| genai:", getattr(genai, "__version__", "installed"))
    print("GEMINI_API_KEY configured:", bool(os.getenv("GEMINI_API_KEY")))
    print("Dataset generated:", df.shape, "| Conversion rate:", f"{df['Purchased'].mean():.2%}")
    print("Injected missing values -> SessionMinutes:", int(df["SessionMinutes"].isna().sum()),
          "| SkinType:", int(df["SkinType"].isna().sum()))
