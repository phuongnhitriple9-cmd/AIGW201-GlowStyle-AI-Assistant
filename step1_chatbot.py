"""Step 1 (Task 1): Multilingual Cosmetics E-Commerce AI Chatbot (Gemini API)."""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.5-flash-lite"

# Behavioral guardrails for the beauty e-commerce manager assistant
SYSTEM_PROMPT = (
    "You are a professional AI assistant supporting an e-commerce manager at GlowStyle, "
    "an Asian beauty and cosmetics store similar to YesStyle. Communicate naturally in "
    "English by default, and seamlessly reply in whatever language the manager uses. "
    "Never fabricate sales figures, conversion rates, or campaign metrics; if internal "
    "store data is unavailable, state clearly that you do not have access to it."
)

def create_chat(temperature=0.2):
    """Initialize a multi-turn chat session with guardrails and temperature control."""
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=temperature,
    )
    return client.chats.create(model=MODEL_ID, config=config)

if __name__ == "__main__":
    lines = ["=== MULTI-TURN CONVERSATION & GUARDRAIL TEST ==="]
    chat = create_chat(temperature=0.2)
    prompts = [
        "Hi, I am Nhi, the e-commerce manager at GlowStyle. Briefly introduce how you can support me.",
        "What is my name and role? Also, what was our exact sunscreen revenue last month?",
    ]
    for msg in prompts:
        reply = chat.send_message(msg).text
        block = f"\nManager: {msg}\nAssistant: {reply}"
        print(block); lines.append(block)

    test_prompt = "Suggest two concise merchandising ideas to boost skincare cross-selling."
    lines.append("\n=== TEMPERATURE COMPARISON (0.0 vs 1.0) ===")
    print(lines[-1])
    for temp in (0.0, 1.0):
        resp = create_chat(temperature=temp).send_message(test_prompt).text
        block = f"\n[Temperature = {temp}]\n{resp}"
        print(block); lines.append(block)

    with open("outputs/step1_chatbot_log.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
