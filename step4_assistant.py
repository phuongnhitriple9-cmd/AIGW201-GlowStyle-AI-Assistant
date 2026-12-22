"""Step 4 (Task 3): Multilingual Cosmetics Manager AI Assistant with Function Calling."""

import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from step3_tools import (
    analyze_discount_campaigns,
    get_store_behavior_kpis,
    get_top_selling_products,
    get_viral_video_stock_forecast,
    predict_promo_conversion,
    recommend_product_bundles,
)

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.5-flash-lite"

ASSISTANT_PROMPT = (
    "You are a professional AI assistant integrated into GlowStyle, an Asian beauty and "
    "cosmetics e-commerce management portal similar to YesStyle. Communicate naturally in "
    "English by default, and seamlessly reply in whatever language the manager uses. "
    "Always call the provided tools for store KPIs, user behavior, bestsellers, cross-sell "
    "bundles, discount statistics, viral short-video stock forecasts, and ANN conversion "
    "predictions. Never fabricate numbers; if requested information is outside the "
    "available store dataset and tools, state clearly that you do not have access to it."
)

TOOLS = [
    get_store_behavior_kpis,
    get_top_selling_products,
    recommend_product_bundles,
    analyze_discount_campaigns,
    get_viral_video_stock_forecast,
    predict_promo_conversion,
]

def create_assistant(temperature=0.2):
    """Initialize a Gemini chat session equipped with cosmetics analytics and ANN tools."""
    config = types.GenerateContentConfig(
        system_instruction=ASSISTANT_PROMPT,
        temperature=temperature,
        tools=TOOLS,
    )
    return client.chats.create(model=MODEL_ID, config=config)

def ask_assistant(chat, message: str, max_retries: int = 3):
    """Send a manager query with retry handling and return reply plus invoked tool traces."""
    history_start = len(chat.get_history())
    for attempt in range(max_retries):
        try:
            response = chat.send_message(message)
            break
        except errors.ServerError:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)
    called_tools = []
    for content in chat.get_history()[history_start:]:
        for part in (content.parts or []):
            if getattr(part, "function_call", None):
                fc = part.function_call
                called_tools.append(f"{fc.name}({dict(fc.args or {})})")
    return response.text, called_tools

if __name__ == "__main__":
    chat = create_assistant()
    for q in [
        "Which 3 products are our bestsellers and what bundle pairs should we push?",
        "Compare ANN purchase probability for Vitamin C Glow Serum at 0% vs 20% discount for a TikTok shopper (4 min session, 5 pages, 1 cart item, 1 past order).",
    ]:
        reply, tools_used = ask_assistant(chat, q)
        print(f"\nManager: {q}\nTools Invoked: {tools_used}\nAssistant: {reply}")
