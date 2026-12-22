# GlowStyle – Beauty Commerce Management Portal & AI Assistant (AIGW201 Coursework)

**Student:** Le Thi Phuong Nhi (ID: 001515855)  
**Module:** AIGW201 – Introduction to Artificial Intelligence (FPT Greenwich)

## Overview
This repository contains the Minimum Viable Product (MVP) web portal and integrated AI Assistant built for an Asian beauty and cosmetics e-commerce manager (modeled on YesStyle). The system combines:
- **Task 1 (`step1_chatbot.py`):** Multilingual English AI Chatbot using Google Gemini API (`google-genai`) with behavioral guardrails, multi-turn conversation history, and temperature experiments.
- **Task 2 (`step2a_pipeline.py`, `step2b_train_ann.py`):** Reproducible data preprocessing pipeline (imputation, EDA, correlation matrix, One-Hot Encoding, stratified split, `StandardScaler`) and a **TensorFlow/Keras Artificial Neural Network (ANN)** benchmarked against Logistic Regression.
- **Task 3 (`step3_tools.py`, `step4_assistant.py`, `step5_demo.py`, `portal_app.py`):** Five deterministic analytics & Keras ANN prediction tools bound via Gemini Function Calling inside the **GlowStyle Management Portal**.

## Quick Start
1. Install dependencies:
   ```bash
   pip install pandas scikit-learn matplotlib tensorflow google-genai python-dotenv
   ```
2. Configure your Gemini API key (copy `.env.example` to `.env`):
   ```bash
   cp .env.example .env
   # Edit .env and set GEMINI_API_KEY=your_key_here
   ```
3. Run the pipeline and launch the management portal:
   ```bash
   python3 step0_generate_data.py
   python3 step2a_pipeline.py
   python3 step2b_train_ann.py
   python3 portal_app.py
   ```
   Open `http://127.0.0.1:8000` in your browser.
