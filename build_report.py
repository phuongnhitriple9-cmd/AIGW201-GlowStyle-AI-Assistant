"""Step 6: Build the Academic Coursework HTML Report for GlowStyle Beauty Commerce MVP."""

import html
import os
import re

os.makedirs("report", exist_ok=True)

def read_text(path, strip_emoji=False):
    """Read a UTF-8 file and escape HTML entities for clean selectable code blocks."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()
    if strip_emoji:
        # Remove color emoji glyphs so the PDF stays strictly black and white
        text = re.sub(r"[\U00010000-\U0010ffff\u2600-\u27bf]", "", text)
    return html.escape(text)

code_step0 = read_text("step0_generate_data.py")
code_step1 = read_text("step1_chatbot.py")
code_step2a = read_text("step2a_pipeline.py")
code_step2b = read_text("step2b_train_ann.py")
code_step3 = read_text("step3_tools.py")
code_step4 = read_text("step4_assistant.py")
code_step5 = read_text("step5_demo.py")

log_step1 = read_text("outputs/step1_chatbot_log.txt", strip_emoji=True)
log_step5 = read_text("outputs/step5_manager_demo_log.txt", strip_emoji=True)

report_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>AIGW201 Coursework – Le Thi Phuong Nhi (001515855)</title>
<style>
  @page {{
    size: A4;
    margin: 20mm 18mm 20mm 18mm;
  }}
  body {{
    font-family: "Times New Roman", Times, serif;
    font-size: 12pt;
    line-height: 1.5;
    color: #000000;
    background: #ffffff;
    max-width: 820px;
    margin: 0 auto;
  }}
  a {{
    color: #000000;
    text-decoration: underline;
  }}
  h1, h2, h3 {{
    font-family: "Times New Roman", Times, serif;
    color: #000000;
    page-break-after: avoid;
  }}
  h1 {{
    font-size: 16pt;
    font-weight: bold;
    margin-bottom: 6px;
    border-bottom: 1.5px solid #000000;
    padding-bottom: 6px;
  }}
  h2 {{
    font-size: 14pt;
    font-weight: bold;
    margin-top: 20px;
    border-bottom: 1px solid #000000;
    padding-bottom: 3px;
  }}
  h3 {{
    font-size: 12pt;
    font-weight: bold;
    margin-top: 14px;
    color: #000000;
  }}
  .meta-box {{
    background: #ffffff;
    border: 1px solid #000000;
    padding: 10px 14px;
    margin: 12px 0 16px 0;
    font-family: "Times New Roman", Times, serif;
    font-size: 12pt;
    color: #000000;
  }}
  .meta-box p {{ margin: 3px 0; }}
  .arch-flow {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    background: #ffffff;
    border: 1px solid #000000;
    padding: 10px 8px;
    margin: 12px 0;
    font-family: "Times New Roman", Times, serif;
    font-size: 10.5pt;
    color: #000000;
    text-align: center;
    page-break-inside: avoid;
  }}
  .arch-node {{
    background: #ffffff;
    border: 1px solid #000000;
    padding: 6px 7px;
    flex: 1;
  }}
  .arch-node strong {{ display: block; color: #000000; margin-bottom: 2px; }}
  .arch-arrow {{ font-weight: bold; color: #000000; font-size: 12pt; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px 0;
    font-family: "Times New Roman", Times, serif;
    font-size: 11.5pt;
    color: #000000;
    page-break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #000000;
    padding: 6px 8px;
    text-align: left;
    color: #000000;
  }}
  th {{
    background: #f2f2f2;
    font-family: "Times New Roman", Times, serif;
    font-weight: bold;
    color: #000000;
  }}
  td.num, th.num {{ text-align: right; }}
  code {{
    font-family: "Courier New", Courier, monospace;
    font-size: 10.5pt;
    color: #000000;
  }}
  pre {{
    background: #fafafa;
    border: 1px solid #999999;
    border-left: 3px solid #000000;
    padding: 8px 10px;
    font-family: "Courier New", Courier, monospace;
    font-size: 8.2pt;
    line-height: 1.38;
    color: #000000;
    white-space: pre-wrap;
    word-wrap: break-word;
    margin: 8px 0 12px 0;
  }}
  pre code {{
    font-size: 8.2pt;
    color: #000000;
  }}
  pre.log {{
    background: #ffffff;
    border-left: 3px solid #000000;
    font-size: 8.5pt;
    color: #000000;
  }}
  figure {{
    margin: 12px 0 16px 0;
    text-align: center;
    page-break-inside: avoid;
  }}
  figure img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #000000;
    filter: grayscale(100%) contrast(1.06);
  }}
  figcaption {{
    font-family: "Times New Roman", Times, serif;
    font-size: 11pt;
    font-style: italic;
    color: #000000;
    margin-top: 5px;
  }}
  ul {{ margin: 6px 0 10px 0; padding-left: 22px; }}
  li {{ margin-bottom: 4px; color: #000000; }}
  .refs li {{ font-size: 12pt; margin-bottom: 6px; color: #000000; }}
  .page-break {{ page-break-before: always; }}
</style>
</head>
<body>

<h1>AIGW201 – Introduction to Artificial Intelligence</h1>
<div class="meta-box">
  <p><strong>Coursework Title:</strong> GlowStyle Beauty Commerce Portal – MVP AI Assistant for Cosmetics Merchandising, User Behavior Analytics &amp; Promo Optimization</p>
  <p><strong>Student Name:</strong> Le Thi Phuong Nhi &nbsp;|&nbsp; <strong>Student ID:</strong> 001515855</p>
  <p><strong>Module:</strong> AIGW201 Introduction to AI (60% Weight) &nbsp;|&nbsp; <strong>Submission Date:</strong> 22 December 2026</p>
  <p><strong>GitHub Repository:</strong> <a href="https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant" style="color:#000000;">https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant</a></p>
</div>

<h2>1. Executive Summary &amp; System Architecture</h2>
<p>
  This coursework delivers a Minimum Viable Product (MVP) web-based management portal—<strong>GlowStyle</strong>, modeled on Asian beauty e-commerce platforms
  such as YesStyle—featuring an integrated <strong>AI Assistant chatbot</strong> designed for an e-commerce and merchandising manager. Rather than standing alone,
  the AI chatbot operates as an embedded decision-support feature inside the store management portal, fulfilling all three project requirements:
  (a) natural human-like conversation in English (with multilingual support), (b) data analysis covering shopper behavior, best-selling products, cross-sell
  product pairings, and discount tier profitability, and (c) binary purchase-conversion classification powered by a trained <strong>Artificial Neural Network (ANN)</strong>.
</p>
<p>
  Grounded in the Intelligent Agent paradigm (FPT Greenwich, Week 1, Slides 17–21), the architecture pairs a Large Language Model
  (Google Gemini API, <code>gemini-3.5-flash-lite</code>) for Natural Language Understanding (NLU) and Natural Language Generation (NLG) with deterministic Python
  analytics and a TensorFlow/Keras ANN accessed via <strong>Function Calling</strong>. Because numerical queries and predictive scoring are executed by verified code
  instead of probabilistic text generation, the assistant minimizes hallucination while delivering actionable retail insights.
</p>

<div class="arch-flow">
  <div class="arch-node"><strong>1. GlowStyle Portal</strong>KPIs, Bestsellers, Bundles &amp; Embedded Chat</div>
  <div class="arch-arrow">&rarr;</div>
  <div class="arch-node"><strong>2. Gemini LLM</strong>NLU, Context History &amp; Guardrails</div>
  <div class="arch-arrow">&harr;</div>
  <div class="arch-node"><strong>3. Function Calling</strong>6 Analytics Tools &amp; Keras ANN Inference</div>
  <div class="arch-arrow">&rarr;</div>
  <div class="arch-node"><strong>4. Manager Brief</strong>Grounded Numbers &amp; Report Preview (.doc/.txt)</div>
</div>

<h3>1.1 Reproducible Cosmetics E-Commerce Dataset &amp; Environment Setup (Step 0)</h3>
<p>
  To support user behavior tracking, product bundling, and discount elasticity testing within a single consistent schema, a reproducible benchmark dataset of
  <strong>6,000 Asian beauty shopping sessions</strong> across 10 K-Beauty skincare and makeup products was generated (<code>seed=42</code>), incorporating realistic
  missing values (24 missing <code>SessionMinutes</code> and 18 missing <code>SkinType</code> records) to demonstrate Week 4 data-cleaning procedures.
  All API credentials are isolated in a local <code>.env</code> file loaded through <code>os.getenv("GEMINI_API_KEY")</code> to avoid hardcoding secrets.
  The full reproducible source code, dataset, trained model artifacts, and web portal are publicly hosted on GitHub at
  <a href="https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant" style="color:#000000;">https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant</a>.
</p>
<pre><code>{code_step0}</code></pre>

<h2>2. Task 1: AI Chatbot Development (Gemini API)</h2>
<h3>2.1 Theoretical Foundation</h3>
<p>
  Natural dialogue aligns with the <em>Acting Humanly</em> perspective of AI (Turing Test), which requires Natural Language Processing to converse fluently
  (FPT Greenwich, Week 1, Slide 4). Contemporary chatbots implement Natural Language Understanding (NLU) and Natural Language Generation (NLG) through
  Transformer-based Large Language Models relying on self-attention mechanisms (FPT Greenwich, Week 8, Slides 6, 43–48; Vaswani et al., 2017).
  Because LLMs operate via next-token prediction (Stanford Online, 2023), three engineering controls were implemented in <code>step1_chatbot.py</code>:
</p>
<ul>
  <li><strong>System Prompt Guardrails:</strong> Defines the GlowStyle beauty-store assistant persona, defaults to natural English with multilingual adaptability, and explicitly forbids inventing store sales figures when data is unavailable.</li>
  <li><strong>Multi-Turn Context Window:</strong> Maintained via <code>client.chats.create(...)</code> so the assistant retains the manager's name, role, and prior discussion points across turns.</li>
  <li><strong>Temperature Evaluation:</strong> Tested <code>temperature = 0.0</code> (deterministic decoding) versus <code>temperature = 1.0</code> (higher sampling randomness), selecting a conservative value (<code>0.2</code>) for consistent business recommendations.</li>
</ul>

<h3>2.2 Task 1 Python Source Code (<code>step1_chatbot.py</code>)</h3>
<pre><code>{code_step1}</code></pre>

<h3>2.3 Task 1 Experimental Results &amp; Temperature Discussion</h3>
<pre class="log">{log_step1}</pre>
<p>
  <strong>Analysis:</strong> In Turn 2, the assistant accurately recalled the manager's identity (<em>Nhi, e-commerce manager at GlowStyle</em>) and properly
  refused to invent last month's sunscreen revenue because no dataset tools were attached yet—confirming guardrail effectiveness. Under <code>temperature = 0.0</code>,
  responses remained concise and repeatable; under <code>temperature = 1.0</code>, output became richer in merchandising vocabulary (e.g., <em>"Smart Cart Power-Up Recommendations"</em>,
  <em>pimple patches</em>, <em>free shipping threshold</em>) at the cost of higher variability. A low setting (<code>0.2</code>) was adopted for the integrated assistant.
</p>

<h2 class="page-break">3. Task 2: Data Pipeline &amp; Artificial Neural Network (ANN)</h2>
<h3>3.1 Data Cleaning, EDA &amp; Feature Preprocessing</h3>
<p>
  Following the supervised learning workflow in Week 4 (FPT Greenwich, Week 4, Slides 13–21, 26), the 6,000 beauty shopping sessions were processed through
  a structured pipeline in <code>step2a_pipeline.py</code>:
</p>
<ul>
  <li><strong>Cleaning &amp; Imputation:</strong> Removed non-predictive identifier <code>SessionID</code>; imputed 24 missing <code>SessionMinutes</code> entries with the median and 18 missing <code>SkinType</code> entries with the mode (Week 4, Slide 14).</li>
  <li><strong>Exploratory Data Analysis (EDA):</strong> Overall purchase conversion reached <strong>64.57%</strong> (3,874 completed orders), generating <strong>$149,606.50</strong> in net revenue. As shown in Figure 1, <em>Vitamin C Glow Serum</em> ($23,916.00) and <em>Relief Sun SPF50+ Sunscreen</em> ($20,782.80) lead store revenue, while the correlation matrix confirms positive linear drivers of conversion: <code>CartItems</code> (<em>r</em> = +0.34), <code>SessionMinutes</code> (<em>r</em> = +0.25), <code>PagesViewed</code> (<em>r</em> = +0.24), and <code>DiscountPct</code> (<em>r</em> = +0.23).</li>
  <li><strong>Encoding, Splitting &amp; Scaling:</strong> Applied One-Hot Encoding across categorical attributes (<code>SkinType</code>, <code>Channel</code>, <code>Category</code>) yielding 19 numeric features, executed a stratified 80/20 split (4,800 train / 1,200 test), and standardized features using <code>StandardScaler</code> fitted strictly on the training set (Week 4, Slides 14–15).</li>
</ul>

<h3>3.2 Data Pipeline Source Code (<code>step2a_pipeline.py</code>)</h3>
<pre><code>{code_step2a}</code></pre>

<figure>
  <img src="../outputs/eda_cosmetics_analysis.png" alt="Top Selling Cosmetics and Correlation Matrix">
  <figcaption>Figure 1: Exploratory Data Analysis — Top 6 best-selling beauty products by net revenue (left) and numeric behavior correlation matrix (right).</figcaption>
</figure>

<h3>3.3 ANN Architecture &amp; Baseline Comparison</h3>
<p>
  Aligned with Week 6 lectures and tutorials (FPT Greenwich, Week 6, Slides 11–15, 20–21; ANN Lecture Slides, 46–62), a Feedforward Artificial Neural Network
  was constructed with <strong>TensorFlow/Keras</strong>:
  <code>Input(19) &rarr; Dense(32, ReLU) &rarr; Dropout(0.2) &rarr; Dense(16, ReLU) &rarr; Dense(1, Sigmoid)</code>.
  ReLU hidden layers learn non-linear engagement–discount interactions while mitigating vanishing gradients, Dropout (0.2) limits overfitting, and the Sigmoid
  output produces purchase probability trained with <strong>Binary Cross-Entropy</strong> loss, the <strong>Adam</strong> optimizer, and <code>EarlyStopping</code>
  (patience = 5). Performance was benchmarked against a <strong>Logistic Regression</strong> baseline (Week 4, Slide 33) on the identical test split.
</p>

<h3>3.4 ANN Training &amp; Evaluation Source Code (<code>step2b_train_ann.py</code>)</h3>
<pre><code>{code_step2b}</code></pre>

<h3>3.5 Quantitative Model Evaluation</h3>
<table>
  <thead>
    <tr>
      <th>Model</th>
      <th class="num">Accuracy</th>
      <th class="num">Precision</th>
      <th class="num">Recall</th>
      <th class="num">F1-Score</th>
      <th class="num">ROC-AUC</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>ANN (TensorFlow/Keras, stopped Epoch 17)</strong></td>
      <td class="num"><strong>74.33%</strong></td>
      <td class="num">78.58%</td>
      <td class="num"><strong>82.84%</strong></td>
      <td class="num"><strong>80.65%</strong></td>
      <td class="num"><strong>0.8066</strong></td>
    </tr>
    <tr>
      <td>Logistic Regression (Baseline)</td>
      <td class="num">75.00%</td>
      <td class="num">79.50%</td>
      <td class="num">82.58%</td>
      <td class="num">81.01%</td>
      <td class="num">0.8157</td>
    </tr>
  </tbody>
</table>

<figure>
  <img src="../outputs/ann_training_history.png" alt="ANN Training and Validation Curves">
  <figcaption>Figure 2: Keras ANN accuracy and Binary Cross-Entropy loss curves (converged smoothly at Epoch 17 with EarlyStopping).</figcaption>
</figure>

<figure>
  <img src="../outputs/model_comparison_cm.png" alt="Confusion Matrix Comparison">
  <figcaption>Figure 3: Confusion matrix comparison on 1,200 held-out test sessions (Keras ANN vs. Logistic Regression).</figcaption>
</figure>

<p>
  <strong>Comparative Evaluation:</strong> Both models achieve strong conversion prediction performance on unseen shopping sessions (~74.3–75.0% accuracy,
  &gt;80.6% F1-score, and ~0.81 ROC-AUC). The Keras ANN captures slightly higher Recall (<strong>82.84%</strong> vs. 82.58%), identifying more prospective buyers,
  while Logistic Regression remains closely competitive on structured tabular attributes and provides direct coefficient interpretability compared to the opaque
  hidden representations of an ANN (FPT Greenwich, Week 6, Slide 11).
</p>

<h2 class="page-break">4. Task 3: Function Calling &amp; Integrated GlowStyle Web Portal</h2>
<h3>4.1 Specialized Merchandising Tools &amp; Intelligent Agent Loop</h3>
<p>
  Six deterministic functions were implemented in <code>step3_tools.py</code> and bound to Gemini Function Calling in <code>step4_assistant.py</code>:
  (1) <code>get_store_behavior_kpis()</code> for session engagement and channel conversion,
  (2) <code>get_top_selling_products(top_n)</code> for bestseller ranking,
  (3) <code>recommend_product_bundles(product_name)</code> for co-purchase cross-selling analysis,
  (4) <code>analyze_discount_campaigns()</code> comparing conversion versus net profit across 0%, 10%, 20%, and 30% discounts,
  (5) <code>get_viral_video_stock_forecast(horizon_days)</code> calculating 14-day warehouse restock quantities driven by trending TikTok/Reels short videos (identifying 663 total units to restock, led by Relief Sun SPF50+ Sunscreen +240, Vitamin C Glow Serum +173, and Velvet Blur Lip Tint +133), and
  (6) <code>predict_promo_conversion(...)</code> running real-time inference via the saved Keras ANN and <code>StandardScaler</code>.
</p>

<h3>4.2 Merchandising &amp; ANN Tools Source Code (<code>step3_tools.py</code>)</h3>
<pre><code>{code_step3}</code></pre>

<h3>4.3 Function Calling Assistant Source Code (<code>step4_assistant.py</code>)</h3>
<pre><code>{code_step4}</code></pre>

<h3>4.4 Integrated GlowStyle Management Portal MVP (<code>portal_app.py</code>)</h3>
<p>
  To reflect real Asian beauty e-commerce operations (inspired by YesStyle), the chatbot is implemented as a floating bottom-right <strong>pop-out assistant window</strong>
  inside the <strong>GlowStyle Trend, Viral Video &amp; Inventory Management Portal</strong> (<code>portal_app.py</code>, served at <code>http://127.0.0.1:8000</code>).
  Managers visually inspect trending product cards, viral TikTok/Reels short videos driving order surges, and a 14-day inventory restock table, then pop out the
  <strong>GlowStyle Assistant</strong> (or click <em>Ask AI</em> / <em>Generate AI Restock Brief</em>) to query live analytics, predict promo lift with the ANN, and expand the
  corner <strong>Report Preview</strong> panel to preview and download clean <code>.doc</code> or <code>.txt</code> reports.
</p>

<figure>
  <img src="../outputs/portal_ui_preview.png" alt="GlowStyle Beauty Commerce Management Portal Interface">
  <figcaption>Figure 4: Live GlowStyle Beauty Trend, Viral Short-Video &amp; Inventory Management Portal with the YesStyle-style floating pop-out AI Assistant window.</figcaption>
</figure>

<h3>4.5 End-to-End Manager Demo Script (<code>step5_demo.py</code>) &amp; Verified Results</h3>
<pre><code>{code_step5}</code></pre>

<figure>
  <img src="../outputs/step5_bundles_and_promo.png" alt="Discount Tier Profitability and ANN Promo Lift">
  <figcaption>Figure 5: Net profit per session vs. conversion rate across discount tiers (left) and Keras ANN predicted conversion lift for Vitamin C Glow Serum on TikTok (right).</figcaption>
</figure>

<pre class="log">{log_step5}</pre>

<h2 class="page-break">5. Limitations, Ethics &amp; Future Improvements</h2>
<ul>
  <li><strong>Hallucination &amp; Sycophancy:</strong> Delegating all KPI calculations, bundle frequencies, and ANN predictions to Function Calling prevented numerical fabrication during testing (including Turn 6's refusal to invent supplier costs). However, qualitative marketing advice generated by the LLM remains probabilistic and requires human manager oversight (Stanford Online, 2023).</li>
  <li><strong>Explainability ("Black Box" Risk):</strong> As highlighted in Week 6 (Slide 11) and Week 1 (Slide 15: <em>Lack of Transparency</em>), internal hidden-layer weights in an ANN are opaque to non-technical stakeholders. Future versions should incorporate SHAP or LIME explanations so managers can see exactly which behavior or discount variable drove each prediction.</li>
  <li><strong>Simulated Dataset &amp; Dynamic Seasonality:</strong> This MVP uses a controlled 6,000-session benchmark dataset to evaluate end-to-end architecture without exposing proprietary retail records. Production deployment would connect to live POS/e-commerce databases and retrain periodically to handle seasonal beauty trends (e.g., summer SPF spikes, holiday gift sets).</li>
  <li><strong>Privacy, Governance &amp; Security:</strong> Consistent with Week 1 (Slide 15: <em>Need for Governance and Regulation</em>), session identifiers are excluded before modeling, API credentials are isolated in <code>.env</code>, and production deployment would require anonymization and access controls before transmitting shopper data to external LLM APIs.</li>
</ul>

<h2>6. References</h2>
<ul class="refs">
  <li>Abadi, M. et al. (2016) <em>TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems</em>. Available at: https://www.tensorflow.org/ (Accessed: 22 December 2026).</li>
  <li>FPT Greenwich (2025) <em>AIGW201 Introduction to Artificial Intelligence – Week 1: Introduction to AI and Intelligent Agents</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>FPT Greenwich (2025) <em>AIGW201 Introduction to Artificial Intelligence – Week 4: Machine Learning – Supervised Learning &amp; Data Preprocessing</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>FPT Greenwich (2025) <em>AIGW201 Introduction to Artificial Intelligence – Week 6: Artificial Neural Network and Deep Learning</em> [Lecture Slides &amp; Updated ANN Slides]. FPT Greenwich.</li>
  <li>FPT Greenwich (2025) <em>AIGW201 Introduction to Artificial Intelligence – Week 8: Natural Language Processing (NLP)</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>Google AI (2026) <em>Google GenAI Python SDK &amp; Gemini API Function Calling Documentation</em>. Available at: https://ai.google.dev/gemini-api/docs (Accessed: 22 December 2026).</li>
  <li>Pedregosa, F. et al. (2011) 'Scikit-learn: Machine Learning in Python', <em>Journal of Machine Learning Research</em>, 12, pp. 2825–2830.</li>
  <li>Stanford Online (2023) <em>How Large Language Models Work</em> [Video]. Available at: https://www.youtube.com/watch?v=I7zvCSGMkoc (Accessed: 22 December 2026).</li>
  <li>Vaswani, A. et al. (2017) 'Attention Is All You Need', <em>Advances in Neural Information Processing Systems (NeurIPS)</em>, 30.</li>
</ul>

</body>
</html>
"""

out_html = "report/AIGW201_Coursework_LeThiPhuongNhi_001515855.html"
with open(out_html, "w", encoding="utf-8") as f:
    f.write(report_html)

print("Generated HTML report:", out_html, f"({os.path.getsize(out_html):,} bytes)")
