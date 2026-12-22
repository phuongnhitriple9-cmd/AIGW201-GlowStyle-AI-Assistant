"""Step 3: Cosmetics Analytics, Cross-Sell Bundle, Discount Strategy, and ANN Tools."""

import joblib
import pandas as pd
import tensorflow as tf

CLEAN_DF = pd.read_csv("data/cosmetics_clean.csv")
ANN_MODEL = tf.keras.models.load_model("outputs/ann_conversion_model.keras")
ARTIFACTS = joblib.load("outputs/preprocess_artifacts.joblib")

PRODUCT_META = (
    CLEAN_DF.groupby("ProductName")[["Category", "UnitPriceUSD"]].first().to_dict("index")
)

def get_store_behavior_kpis() -> dict:
    """Return overall user behavior, conversion, revenue, profit, and channel KPIs."""
    by_channel = (
        CLEAN_DF.groupby("Channel")
        .agg(
            sessions=("Purchased", "count"),
            conversion_rate_pct=("Purchased", lambda s: round(float(s.mean() * 100), 2)),
            avg_session_min=("SessionMinutes", lambda s: round(float(s.mean()), 2)),
            net_revenue_usd=("NetRevenueUSD", lambda s: round(float(s.sum()), 2)),
        )
        .reset_index()
        .sort_values("conversion_rate_pct", ascending=False)
        .to_dict(orient="records")
    )
    return {
        "total_sessions": int(len(CLEAN_DF)),
        "total_orders": int(CLEAN_DF["Purchased"].sum()),
        "conversion_rate_pct": round(float(CLEAN_DF["Purchased"].mean() * 100), 2),
        "avg_session_minutes": round(float(CLEAN_DF["SessionMinutes"].mean()), 2),
        "avg_pages_viewed": round(float(CLEAN_DF["PagesViewed"].mean()), 2),
        "avg_cart_items": round(float(CLEAN_DF["CartItems"].mean()), 2),
        "total_net_revenue_usd": round(float(CLEAN_DF["NetRevenueUSD"].sum()), 2),
        "total_net_profit_usd": round(float(CLEAN_DF["NetProfitUSD"].sum()), 2),
        "channel_performance": by_channel,
    }

def get_top_selling_products(top_n: int = 5) -> dict:
    """Return top-selling beauty products ranked by total net revenue and orders."""
    top_n = max(1, min(int(top_n), 10))
    summary = (
        CLEAN_DF.groupby(["ProductName", "Category", "UnitPriceUSD"])
        .agg(
            orders=("Purchased", "sum"),
            conversion_rate_pct=("Purchased", lambda s: round(float(s.mean() * 100), 2)),
            net_revenue_usd=("NetRevenueUSD", lambda s: round(float(s.sum()), 2)),
            net_profit_usd=("NetProfitUSD", lambda s: round(float(s.sum()), 2)),
        )
        .reset_index()
        .sort_values("net_revenue_usd", ascending=False)
        .head(top_n)
    )
    return {"top_products": summary.to_dict(orient="records")}

def recommend_product_bundles(product_name: str = "") -> dict:
    """Identify the strongest cross-sell product pairings from completed purchases."""
    bought = CLEAN_DF[CLEAN_DF["Purchased"] == 1].copy()
    bought = bought[bought["ProductName"] != bought["PairedProduct"]]
    if product_name.strip():
        mask = bought["ProductName"].str.lower().str.contains(product_name.strip().lower(), na=False)
        bought = bought[mask]
        if bought.empty:
            return {"error": f"No product matching '{product_name}'.", "available_products": list(PRODUCT_META.keys())}
    pairs = (
        bought.groupby(["ProductName", "PairedProduct"])
        .agg(
            co_purchase_orders=("Purchased", "count"),
            avg_order_revenue_usd=("NetRevenueUSD", lambda s: round(float(s.mean()), 2)),
        )
        .reset_index()
        .sort_values("co_purchase_orders", ascending=False)
        .head(6)
    )
    return {"filter": product_name or "All Products", "recommended_bundles": pairs.to_dict(orient="records")}

def analyze_discount_campaigns() -> dict:
    """Compare conversion rate, revenue, and net profit per session across discount tiers."""
    tiers = (
        CLEAN_DF.groupby("DiscountPct")
        .agg(
            sessions=("Purchased", "count"),
            conversion_rate_pct=("Purchased", lambda s: round(float(s.mean() * 100), 2)),
            revenue_per_session_usd=("NetRevenueUSD", lambda s: round(float(s.mean()), 2)),
            profit_per_session_usd=("NetProfitUSD", lambda s: round(float(s.mean()), 2)),
            total_profit_usd=("NetProfitUSD", lambda s: round(float(s.sum()), 2)),
        )
        .reset_index()
        .sort_values("DiscountPct")
    )
    best_row = tiers.loc[tiers["profit_per_session_usd"].idxmax()]
    return {
        "discount_tiers": tiers.to_dict(orient="records"),
        "optimal_profit_discount_pct": int(best_row["DiscountPct"]),
        "optimal_profit_per_session_usd": float(best_row["profit_per_session_usd"]),
    }

def predict_promo_conversion(
    product_name: str,
    discount_pct: int = 20,
    session_minutes: float = 6.0,
    pages_viewed: int = 8,
    cart_items: int = 2,
    past_orders: int = 2,
    channel: str = "Mobile App",
    skin_type: str = "Combination",
    age: int = 26,
) -> dict:
    """Predict purchase conversion probability using the trained Keras ANN model."""
    matched_name = next(
        (p for p in PRODUCT_META if product_name.strip().lower() in p.lower()),
        "Vitamin C Glow Serum",
    )
    meta = PRODUCT_META[matched_name]
    row = pd.DataFrame([{
        "Age": age,
        "UnitPriceUSD": meta["UnitPriceUSD"],
        "SessionMinutes": session_minutes,
        "PagesViewed": pages_viewed,
        "CartItems": cart_items,
        "PastOrders": past_orders,
        "DiscountPct": discount_pct,
        "SkinType": skin_type,
        "Channel": channel,
        "Category": meta["Category"],
    }])
    encoded = pd.get_dummies(row, dtype=float).reindex(columns=ARTIFACTS["feature_cols"], fill_value=0.0)
    scaled = ARTIFACTS["scaler"].transform(encoded)
    prob = float(ANN_MODEL.predict(scaled, verbose=0)[0][0])
    expected_profit = round(prob * max(cart_items, 1) * meta["UnitPriceUSD"] * (1.0 - discount_pct / 100.0 - 0.45), 2)
    return {
        "product": matched_name,
        "discount_pct": int(discount_pct),
        "conversion_probability_pct": round(prob * 100, 2),
        "predicted_outcome": "Purchase" if prob >= 0.5 else "No Purchase",
        "expected_net_profit_usd": expected_profit,
        "model_used": "TensorFlow/Keras ANN",
    }

# Viral short-video campaigns (TikTok / Reels) linked to store SKUs and warehouse stock
VIRAL_VIDEO_TRACKER = {
    "Relief Sun SPF50+ Sunscreen": {"video": "GRWM Glass Skin Routine (TikTok)", "views_k": 1850, "trend_lift": 1.45, "current_stock": 280},
    "Vitamin C Glow Serum": {"video": "7-Day Brightening Challenge (Reels)", "views_k": 1420, "trend_lift": 1.38, "current_stock": 240},
    "Snail Mucin Power Essence": {"video": "Hydration Barrier Test (TikTok)", "views_k": 1190, "trend_lift": 1.32, "current_stock": 260},
    "Heartleaf Cleansing Oil": {"video": "Double Cleanse Pore Clear (TikTok)", "views_k": 980, "trend_lift": 1.28, "current_stock": 290},
    "Dewy Glow Cushion": {"video": "12-Hour Dewy Wear Test (Reels)", "views_k": 860, "trend_lift": 1.25, "current_stock": 210},
    "Velvet Blur Lip Tint": {"video": "K-Idol Blurred Lip Hack (TikTok)", "views_k": 1540, "trend_lift": 1.42, "current_stock": 220},
    "Centella Soothing Toner": {"video": "Redness Rescue Overnight (Reels)", "views_k": 720, "trend_lift": 1.18, "current_stock": 310},
    "Barrier Ceramide Cream": {"video": "Winter Dry Skin Fix (TikTok)", "views_k": 640, "trend_lift": 1.15, "current_stock": 270},
}

def get_viral_video_stock_forecast(horizon_days: int = 14) -> dict:
    """Estimate inventory restock quantities driven by viral short-video purchase demand."""
    horizon_days = max(7, min(int(horizon_days), 60))
    bought = CLEAN_DF[CLEAN_DF["Purchased"] == 1]
    social = bought[bought["Channel"].isin(["TikTok", "Instagram"])]
    report = []
    for prod, meta in VIRAL_VIDEO_TRACKER.items():
        total_orders = int((bought["ProductName"] == prod).sum())
        video_orders = int((social["ProductName"] == prod).sum())
        # Scale 30-day historical velocity by viral trend lift + 20% safety stock buffer
        daily_rate = (total_orders / 30.0) * meta["trend_lift"]
        forecast_demand = int(round(daily_rate * horizon_days * 1.20))
        restock_qty = max(0, forecast_demand - meta["current_stock"])
        status = "Urgent Restock" if restock_qty >= 120 else ("Restock Soon" if restock_qty > 0 else "Healthy")
        report.append({
            "product": prod,
            "category": PRODUCT_META[prod]["Category"],
            "unit_price_usd": PRODUCT_META[prod]["UnitPriceUSD"],
            "viral_video": meta["video"],
            "video_views_k": meta["views_k"],
            "video_driven_orders": video_orders,
            "trend_lift_pct": int(round((meta["trend_lift"] - 1.0) * 100)),
            "current_stock": meta["current_stock"],
            "forecast_demand_units": forecast_demand,
            "recommended_restock_units": restock_qty,
            "stock_status": status,
        })
    report.sort(key=lambda r: r["recommended_restock_units"], reverse=True)
    return {
        "horizon_days": horizon_days,
        "total_units_to_restock": sum(r["recommended_restock_units"] for r in report),
        "stock_plan": report,
    }

if __name__ == "__main__":
    print("=== KPIs ===", get_store_behavior_kpis()["conversion_rate_pct"], "%")
    print("=== TOP 3 ===", [p["ProductName"] for p in get_top_selling_products(3)["top_products"]])
    print("=== TOP BUNDLES ===", recommend_product_bundles()["recommended_bundles"][:2])
    print("=== DISCOUNTS ===", analyze_discount_campaigns()["optimal_profit_discount_pct"], "% optimal")
    print("=== ANN 0% vs 20% ===",
          predict_promo_conversion("Vitamin C Glow Serum", 0)["conversion_probability_pct"], "% vs",
          predict_promo_conversion("Vitamin C Glow Serum", 20)["conversion_probability_pct"], "%")
