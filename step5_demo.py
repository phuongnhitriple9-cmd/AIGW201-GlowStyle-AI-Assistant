"""Step 5: End-to-End Cosmetics Manager Demo Suite and Merchandising Visual Export."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from step3_tools import analyze_discount_campaigns, predict_promo_conversion
from step4_assistant import ask_assistant, create_assistant

DEMO_SCENARIOS = [
    ("1. Natural English Greeting (No Tool)",
     "Hi! I am preparing our weekly GlowStyle merchandising and promo review. Briefly tell me how you can assist me."),
    ("2. User Behavior & Bestsellers (Tools: KPIs + Top Products)",
     "Summarize our user behavior KPIs across channels and list our top 4 best-selling beauty products."),
    ("3. Cross-Sell Bundle Strategy (Tool: Product Bundles)",
     "Which products should we bundle and push together to increase order value?"),
    ("4. Discount Campaign Analysis (Tool: Discount Tiers)",
     "Analyze our discount tiers (0%, 10%, 20%, 30%) and recommend the best discount strategy to balance conversion and net profit."),
    ("5. ANN Promo Conversion Prediction (Tool: Keras ANN)",
     "Predict purchase probability for a TikTok shopper viewing Vitamin C Glow Serum (4 min session, 5 pages, 1 cart item, 1 past order) at 0% discount versus 20% discount."),
    ("6. Guardrail Test (Out-of-Scope Query)",
     "What is YesStyle's private 2026 supplier contract cost and our warehouse rent?"),
    ("7. Multilingual Action Plan (Vietnamese)",
     "Dựa trên toàn bộ số liệu vừa phân tích, hãy tóm tắt 3 hành động ưu tiên cho chiến dịch khuyến mãi tuần tới bằng tiếng Việt."),
]

def save_promo_chart(out_path="outputs/step5_bundles_and_promo.png"):
    """Plot discount tier conversion vs. profit per session and ANN promo lift."""
    tiers = analyze_discount_campaigns()["discount_tiers"]
    disc_labels = [f"{t['DiscountPct']}%" for t in tiers]
    conv_vals = [t["conversion_rate_pct"] for t in tiers]
    prof_vals = [t["profit_per_session_usd"] for t in tiers]

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.1))
    ax0 = axes[0]
    bars = ax0.bar(disc_labels, prof_vals, color=["#94a3b8", "#f4a261", "#e07a9a", "#a78bfa"], width=0.52)
    ax0.set(title="Net Profit per Session vs. Conversion by Discount Tier", xlabel="Discount Tier", ylabel="Net Profit / Session (USD)")
    ax0.set_ylim(0, max(prof_vals) * 1.25)
    for b in bars:
        ax0.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.18, f"${b.get_height():.2f}", ha="center", fontsize=9, fontweight="bold")
    ax0_twin = ax0.twinx()
    ax0_twin.plot(disc_labels, conv_vals, color="#102a43", marker="o", linewidth=2, label="Conversion Rate (%)")
    ax0_twin.set_ylabel("Conversion Rate (%)")
    ax0_twin.set_ylim(0, 100)

    ann_probs = [
        predict_promo_conversion("Vitamin C Glow Serum", d, 4.0, 5, 1, 1, "TikTok")["conversion_probability_pct"]
        for d in (0, 10, 20, 30)
    ]
    bars1 = axes[1].bar(disc_labels, ann_probs, color=["#94a3b8", "#f4a261", "#e07a9a", "#be185d"], width=0.52)
    axes[1].axhline(50, color="gray", linestyle="--", linewidth=1, label="Decision Threshold (50%)")
    axes[1].set(title="ANN Predicted Conversion (Vitamin C Serum, TikTok)", xlabel="Discount Offered", ylabel="Purchase Probability (%)", ylim=(0, 100))
    axes[1].legend(loc="upper left")
    for b in bars1:
        axes[1].text(b.get_x() + b.get_width() / 2, b.get_height() + 2, f"{b.get_height():.1f}%", ha="center", fontsize=9, fontweight="bold")

    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

if __name__ == "__main__":
    chat = create_assistant(temperature=0.2)
    log_lines = ["=== END-TO-END GLOWSTYLE COSMETICS MANAGER DEMO LOG ==="]
    for title, query in DEMO_SCENARIOS:
        reply, tools = ask_assistant(chat, query)
        block = f"\n--- {title} ---\nManager: {query}\nTools Invoked: {tools}\nAssistant: {reply}\n"
        print(block)
        log_lines.append(block)
    with open("outputs/step5_manager_demo_log.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines))
    save_promo_chart()
    print("Saved demo log and outputs/step5_bundles_and_promo.png")
