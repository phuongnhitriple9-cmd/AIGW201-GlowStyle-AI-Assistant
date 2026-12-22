"""Step 6: Build Strict Harvard-Formatted Black-and-White Academic Report for GlowStyle MVP."""

import html
import os
import re

os.makedirs("report", exist_ok=True)

def read_text(path, strip_emoji=False):
    """Read a UTF-8 file and escape HTML entities for clean selectable code blocks."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()
    if strip_emoji:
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
    margin: 25.4mm 25.4mm 25.4mm 25.4mm;
    @bottom-right {{
      content: counter(page);
      font-family: "Times New Roman", Times, serif;
      font-size: 12pt;
      color: #000000;
    }}
  }}
  @page :first {{
    @bottom-right {{ content: none; }}
  }}
  body {{
    font-family: "Times New Roman", Times, serif;
    font-size: 12pt;
    line-height: 1.5;
    color: #000000;
    background: #ffffff;
    margin: 0 auto;
  }}
  a {{
    color: #000000;
    text-decoration: underline;
  }}
  p {{
    text-align: justify;
    margin: 0 0 10pt 0;
  }}
  /* Formal Harvard Academic Cover Page */
  .cover-page {{
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 215mm;
    text-align: center;
    padding: 4mm 0;
  }}
  .cover-top {{
    font-size: 13pt;
    font-weight: bold;
    letter-spacing: 0.6px;
    text-transform: uppercase;
  }}
  .cover-mid {{
    margin: auto 0;
    padding: 10mm 0;
    border-top: 1.5px solid #000000;
    border-bottom: 1.5px solid #000000;
  }}
  .cover-module {{
    font-size: 14pt;
    font-weight: bold;
    margin-bottom: 10pt;
  }}
  .cover-title {{
    font-size: 17pt;
    font-weight: bold;
    line-height: 1.35;
    margin: 0 0 10pt 0;
  }}
  .cover-sub {{
    font-size: 12pt;
    font-style: italic;
  }}
  .cover-meta {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 6mm;
    font-size: 11.5pt;
    page-break-inside: avoid;
  }}
  .cover-meta td {{
    border: 1px solid #000000;
    padding: 7px 12px;
    text-align: left;
  }}
  .cover-meta td.lbl {{
    width: 34%;
    font-weight: bold;
    background: #f2f2f2;
  }}
  /* Headings */
  h1, h2, h3 {{
    font-family: "Times New Roman", Times, serif;
    color: #000000;
    page-break-after: avoid;
    text-align: left;
  }}
  h1 {{
    font-size: 15pt;
    font-weight: bold;
    border-bottom: 1px solid #000000;
    padding-bottom: 4pt;
    margin: 0 0 12pt 0;
  }}
  h2 {{
    font-size: 13.5pt;
    font-weight: bold;
    margin-top: 18pt;
    margin-bottom: 8pt;
    border-bottom: 1px solid #000000;
    padding-bottom: 3pt;
  }}
  h3 {{
    font-size: 12pt;
    font-weight: bold;
    margin-top: 13pt;
    margin-bottom: 6pt;
  }}
  /* Table of Contents */
  .toc-list {{
    list-style: none;
    padding-left: 0;
    margin: 10pt 0 16pt 0;
  }}
  .toc-list li {{
    margin-bottom: 6pt;
    border-bottom: 1px dotted #999999;
    padding-bottom: 2pt;
  }}
  .toc-sub {{
    padding-left: 18pt;
    font-size: 11.5pt;
  }}
  /* Architecture Diagram */
  .arch-flow {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 5px;
    background: #ffffff;
    border: 1px solid #000000;
    padding: 9px 7px;
    margin: 12pt 0;
    font-size: 10.5pt;
    text-align: center;
    page-break-inside: avoid;
  }}
  .arch-node {{
    background: #ffffff;
    border: 1px solid #000000;
    padding: 6px;
    flex: 1;
  }}
  .arch-node strong {{ display: block; margin-bottom: 2px; }}
  .arch-arrow {{ font-weight: bold; font-size: 12pt; }}
  /* Academic Tables */
  table.data-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10pt 0 14pt 0;
    font-size: 11.5pt;
    page-break-inside: avoid;
  }}
  table.data-table th, table.data-table td {{
    border: 1px solid #000000;
    padding: 6px 8px;
    text-align: left;
  }}
  table.data-table th {{
    background: #f2f2f2;
    font-weight: bold;
  }}
  table.data-table td.num, table.data-table th.num {{ text-align: right; }}
  /* Selectable Monospace Source Code Blocks */
  code {{
    font-family: "Courier New", Courier, monospace;
    font-size: 10.5pt;
    color: #000000;
  }}
  pre {{
    background: #fafafa;
    border: 1px solid #888888;
    border-left: 3px solid #000000;
    padding: 8px 10px;
    font-family: "Courier New", Courier, monospace;
    font-size: 8pt;
    line-height: 1.35;
    color: #000000;
    white-space: pre-wrap;
    word-wrap: break-word;
    margin: 8pt 0 12pt 0;
  }}
  pre code {{ font-size: 8pt; }}
  pre.log {{
    background: #ffffff;
    border-left: 3px solid #000000;
    font-size: 8.2pt;
  }}
  /* Figures (Strict Grayscale / Black and White) */
  figure {{
    margin: 12pt 0 16pt 0;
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
    margin-top: 6pt;
    text-align: center;
  }}
  ul {{ margin: 6pt 0 10pt 0; padding-left: 22pt; }}
  li {{ margin-bottom: 4pt; text-align: justify; }}
  /* Cite Them Right Harvard Reference List (0.5-inch Hanging Indent, Alphabetical, No Bullets) */
  .harvard-refs {{
    list-style: none;
    padding-left: 0;
    margin: 10pt 0 0 0;
  }}
  .harvard-refs li {{
    padding-left: 12.7mm;
    text-indent: -12.7mm;
    margin-bottom: 10pt;
    text-align: left;
    line-height: 1.5;
  }}
  .page-break {{ page-break-before: always; }}
</style>
</head>
<body>

<!-- FORMAL HARVARD COVER PAGE -->
<div class="cover-page">
  <div class="cover-top">
    FPT Greenwich &ndash; University of Greenwich<br>
    Faculty of Computing &amp; Artificial Intelligence
  </div>

  <div class="cover-mid">
    <div class="cover-module">Module: AIGW201 &ndash; Introduction to Artificial Intelligence</div>
    <div class="cover-title">
      GlowStyle Beauty Commerce Portal:<br>
      An MVP AI Chatbot Assistant for Cosmetics Merchandising, User Behaviour Analytics, and Inventory Forecasting
    </div>
    <div class="cover-sub">Individual Coursework Report (60% of Module Grade)</div>
  </div>

  <table class="cover-meta">
    <tr><td class="lbl">Student Name</td><td>Le Thi Phuong Nhi</td></tr>
    <tr><td class="lbl">Student ID</td><td>001515855</td></tr>
    <tr><td class="lbl">Submission Date</td><td>22 December 2026</td></tr>
    <tr><td class="lbl">Source Code Repository</td><td><a href="https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant">https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant</a></td></tr>
    <tr><td class="lbl">Referencing Style</td><td>Harvard (Cite Them Right)</td></tr>
  </table>
</div>

<!-- TABLE OF CONTENTS -->
<h1>Table of Contents</h1>
<ul class="toc-list">
  <li><strong>1. Executive Summary and System Architecture</strong></li>
  <li class="toc-sub">1.1 Reproducible Cosmetics E-Commerce Dataset and Environment Setup</li>
  <li><strong>2. Task 1: AI Chatbot Development (Google Gemini API)</strong></li>
  <li class="toc-sub">2.1 Theoretical Foundation</li>
  <li class="toc-sub">2.2 Task 1 Source Code and Experimental Results</li>
  <li><strong>3. Task 2: Data Pipeline and Artificial Neural Network (ANN)</strong></li>
  <li class="toc-sub">3.1 Data Cleaning, Exploratory Data Analysis, and Feature Preprocessing</li>
  <li class="toc-sub">3.2 ANN Architecture, Baseline Comparison, and Quantitative Evaluation</li>
  <li><strong>4. Task 3: Function Calling and Integrated GlowStyle Web Portal</strong></li>
  <li class="toc-sub">4.1 Specialized Merchandising Tools and Intelligent Agent Loop</li>
  <li class="toc-sub">4.2 Integrated GlowStyle Management Portal with Pop-Out AI Assistant</li>
  <li class="toc-sub">4.3 End-to-End Manager Demonstration and Verified Results</li>
  <li><strong>5. Limitations, Ethics, and Future Improvements</strong></li>
  <li><strong>6. References</strong></li>
</ul>

<h2 class="page-break">1. Executive Summary and System Architecture</h2>
<p>
  This coursework presents a Minimum Viable Product (MVP) web-based management portal, <strong>GlowStyle</strong>, modelled on Asian beauty e-commerce platforms
  such as YesStyle, incorporating an integrated <strong>AI Assistant chatbot</strong> designed for an e-commerce and merchandising manager. Rather than operating
  as an isolated chat window, the AI chatbot functions as an embedded decision-support feature inside the store management portal, fulfilling all three project
  specifications: (a) natural human-like conversation in English (with multilingual support), (b) data analysis covering shopper behaviour, best-selling products,
  cross-sell product pairings, viral short-video purchase attribution, and discount tier profitability, and (c) binary purchase-conversion classification powered
  by a trained <strong>Artificial Neural Network (ANN)</strong>.
</p>
<p>
  Grounded in the Intelligent Agent paradigm (FPT Greenwich, 2025a, slides 17&ndash;21), the architecture pairs a Large Language Model
  (Google Gemini API, <code>gemini-3.5-flash-lite</code>) (Google AI, 2026) for Natural Language Understanding (NLU) and Natural Language Generation (NLG) with
  deterministic Python analytics and a TensorFlow/Keras ANN (Abadi et al., 2016) accessed via <strong>Function Calling</strong>. Because numerical queries and
  predictive scoring are executed by verified code rather than probabilistic text generation, the assistant minimizes hallucination while delivering actionable
  retail insights.
</p>

<div class="arch-flow">
  <div class="arch-node"><strong>1. GlowStyle Portal</strong>KPIs, Trends, Videos &amp; Pop-Out Chat</div>
  <div class="arch-arrow">&rarr;</div>
  <div class="arch-node"><strong>2. Gemini LLM</strong>NLU, Context History &amp; Guardrails</div>
  <div class="arch-arrow">&harr;</div>
  <div class="arch-node"><strong>3. Function Calling</strong>6 Analytics Tools &amp; Keras ANN Inference</div>
  <div class="arch-arrow">&rarr;</div>
  <div class="arch-node"><strong>4. Manager Brief</strong>Grounded Metrics &amp; Report Preview</div>
</div>

<h3>1.1 Reproducible Cosmetics E-Commerce Dataset and Environment Setup (Step 0)</h3>
<p>
  To support shopper behaviour tracking, product bundling, short-video stock forecasting, and discount elasticity testing within one unified schema, a reproducible
  benchmark dataset of <strong>6,000 Asian beauty shopping sessions</strong> across 10 K-Beauty skincare and makeup products was generated (<code>seed=42</code>),
  incorporating realistic missing values (24 missing <code>SessionMinutes</code> and 18 missing <code>SkinType</code> records) to demonstrate Week 4 data-cleaning
  procedures (FPT Greenwich, 2025b, slide 14). All API credentials are isolated in a local <code>.env</code> file loaded through
  <code>os.getenv("GEMINI_API_KEY")</code> to avoid hardcoding secrets. The complete reproducible source code, dataset, trained model artifacts, and web portal
  are publicly hosted on GitHub at
  <a href="https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant">https://github.com/phuongnhitriple9-cmd/AIGW201-GlowStyle-AI-Assistant</a>.
</p>
<pre><code>{code_step0}</code></pre>

<h2 class="page-break">2. Task 1: AI Chatbot Development (Google Gemini API)</h2>
<h3>2.1 Theoretical Foundation</h3>
<p>
  Natural dialogue corresponds to the <em>Acting Humanly</em> perspective of artificial intelligence (the Turing Test), which requires Natural Language Processing
  to communicate fluently in human language (FPT Greenwich, 2025a, slide 4). Contemporary chatbots implement Natural Language Understanding (NLU) and Natural
  Language Generation (NLG) through Transformer-based Large Language Models relying on self-attention mechanisms (FPT Greenwich, 2025d, slides 6, 43&ndash;48;
  Vaswani et al., 2017). Because LLMs generate text via probabilistic next-token prediction (Stanford Online, 2023), three engineering controls were implemented
  in <code>step1_chatbot.py</code>:
</p>
<ul>
  <li><strong>System Prompt Guardrails:</strong> Defines the GlowStyle beauty-store assistant persona, defaults to natural English with multilingual adaptability, and explicitly forbids inventing store sales figures when data is unavailable.</li>
  <li><strong>Multi-Turn Context Window:</strong> Maintained via <code>client.chats.create(...)</code> so the assistant retains the manager's name, role, and prior discussion points across turns.</li>
  <li><strong>Temperature Evaluation:</strong> Tested <code>temperature = 0.0</code> (deterministic decoding) versus <code>temperature = 1.0</code> (higher sampling randomness), selecting a conservative value (<code>0.2</code>) for consistent business recommendations.</li>
</ul>

<h3>2.2 Task 1 Source Code (<code>step1_chatbot.py</code>) and Experimental Results</h3>
<pre><code>{code_step1}</code></pre>
<pre class="log">{log_step1}</pre>
<p>
  <strong>Analysis:</strong> In Turn 2, the assistant accurately recalled the manager's identity (<em>Nhi, e-commerce manager at GlowStyle</em>) and properly
  refused to invent last month's sunscreen revenue because no dataset tools were attached yet, confirming guardrail effectiveness. Under <code>temperature = 0.0</code>,
  responses remained concise and repeatable; under <code>temperature = 1.0</code>, output became richer in merchandising vocabulary (such as smart cart
  recommendations and free-shipping thresholds) at the cost of higher variability. A low setting (<code>0.2</code>) was therefore adopted for the integrated assistant.
</p>

<h2 class="page-break">3. Task 2: Data Pipeline and Artificial Neural Network (ANN)</h2>
<h3>3.1 Data Cleaning, Exploratory Data Analysis, and Feature Preprocessing</h3>
<p>
  Following the supervised learning workflow covered in Week 4 (FPT Greenwich, 2025b, slides 13&ndash;21, 26), the 6,000 beauty shopping sessions were processed
  through a structured pipeline in <code>step2a_pipeline.py</code> using <code>pandas</code> and <code>scikit-learn</code> (Pedregosa et al., 2011):
</p>
<ul>
  <li><strong>Cleaning and Imputation:</strong> Removed non-predictive identifier <code>SessionID</code>; imputed 24 missing <code>SessionMinutes</code> entries with the median and 18 missing <code>SkinType</code> entries with the mode (FPT Greenwich, 2025b, slide 14).</li>
  <li><strong>Exploratory Data Analysis (EDA):</strong> Overall purchase conversion reached <strong>64.57%</strong> (3,874 completed orders), generating <strong>$149,606.50</strong> in net revenue. As shown in Figure 1, <em>Vitamin C Glow Serum</em> ($23,916.00) and <em>Relief Sun SPF50+ Sunscreen</em> ($20,782.80) lead store revenue, while the correlation matrix confirms positive linear drivers of conversion: <code>CartItems</code> (<em>r</em> = +0.34), <code>SessionMinutes</code> (<em>r</em> = +0.25), <code>PagesViewed</code> (<em>r</em> = +0.24), and <code>DiscountPct</code> (<em>r</em> = +0.23).</li>
  <li><strong>Encoding, Splitting, and Scaling:</strong> Applied One-Hot Encoding across categorical attributes (<code>SkinType</code>, <code>Channel</code>, <code>Category</code>) yielding 19 numeric features, executed a stratified 80/20 split (4,800 train / 1,200 test), and standardized features using <code>StandardScaler</code> fitted strictly on the training set to prevent data leakage (FPT Greenwich, 2025b, slides 14&ndash;15).</li>
</ul>
<pre><code>{code_step2a}</code></pre>

<figure>
  <img src="../outputs/eda_cosmetics_analysis.png" alt="Top Selling Cosmetics and Correlation Matrix">
  <figcaption>Figure 1: Exploratory Data Analysis &ndash; Top 6 best-selling beauty products by net revenue (left) and numeric behaviour correlation matrix (right).</figcaption>
</figure>

<h3>3.2 ANN Architecture, Baseline Comparison, and Quantitative Evaluation</h3>
<p>
  Aligned with Week 6 lectures and tutorials (FPT Greenwich, 2025c, slides 11&ndash;15, 20&ndash;21), a Feedforward Artificial Neural Network was implemented
  with <strong>TensorFlow/Keras</strong> (Abadi et al., 2016):
  <code>Input(19) &rarr; Dense(32, ReLU) &rarr; Dropout(0.2) &rarr; Dense(16, ReLU) &rarr; Dense(1, Sigmoid)</code>.
  ReLU hidden layers learn non-linear engagement&ndash;discount interactions while mitigating vanishing gradients, Dropout (0.2) limits overfitting, and the
  Sigmoid output produces purchase probability trained with <strong>Binary Cross-Entropy</strong> loss, the <strong>Adam</strong> optimizer, and
  <code>EarlyStopping</code> (patience = 5). Performance was benchmarked against a <strong>Logistic Regression</strong> baseline (FPT Greenwich, 2025b, slide 33)
  on the identical test split in <code>step2b_train_ann.py</code>.
</p>
<pre><code>{code_step2b}</code></pre>

<table class="data-table">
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
  <strong>Comparative Evaluation:</strong> Both models achieve strong conversion prediction performance on unseen shopping sessions (74.33%&ndash;75.00% accuracy,
  over 80.6% F1-score, and approximately 0.81 ROC-AUC). The Keras ANN captures slightly higher Recall (<strong>82.84%</strong> vs. 82.58%), identifying more
  prospective buyers, whereas Logistic Regression remains closely competitive on structured tabular attributes and provides direct coefficient interpretability
  compared to the opaque hidden representations of an ANN (FPT Greenwich, 2025c, slide 11).
</p>

<h2 class="page-break">4. Task 3: Function Calling and Integrated GlowStyle Web Portal</h2>
<h3>4.1 Specialized Merchandising Tools and Intelligent Agent Loop</h3>
<p>
  Six deterministic functions were implemented in <code>step3_tools.py</code> and bound to Gemini Function Calling (Google AI, 2026) in <code>step4_assistant.py</code>:
  (1) <code>get_store_behavior_kpis()</code> for session engagement and channel conversion,
  (2) <code>get_top_selling_products(top_n)</code> for bestseller ranking,
  (3) <code>recommend_product_bundles(product_name)</code> for co-purchase cross-selling analysis,
  (4) <code>analyze_discount_campaigns()</code> comparing conversion versus net profit across 0%, 10%, 20%, and 30% discounts,
  (5) <code>get_viral_video_stock_forecast(horizon_days)</code> calculating 14-day warehouse restock quantities driven by trending TikTok and Reels short videos
  (identifying 663 total units to restock, led by Relief Sun SPF50+ Sunscreen +240, Vitamin C Glow Serum +173, and Velvet Blur Lip Tint +133), and
  (6) <code>predict_promo_conversion(...)</code> running real-time inference via the saved Keras ANN and <code>StandardScaler</code>.
</p>
<pre><code>{code_step3}</code></pre>
<pre><code>{code_step4}</code></pre>

<h3>4.2 Integrated GlowStyle Management Portal with Pop-Out AI Assistant (<code>portal_app.py</code>)</h3>
<p>
  To reflect real Asian beauty e-commerce operations (inspired by YesStyle), the chatbot is implemented as a floating bottom-right <strong>pop-out assistant window</strong>
  inside the <strong>GlowStyle Trend, Viral Video, and Inventory Management Portal</strong> (<code>portal_app.py</code>, served at <code>http://127.0.0.1:8000</code>).
  Managers visually inspect trending product cards, viral TikTok and Reels short videos driving order surges, and a 14-day inventory restock table, then pop out
  the <strong>GlowStyle Assistant</strong> (or click <em>Ask AI</em> / <em>Generate AI Restock Brief</em>) to query live analytics, predict promo lift with the ANN,
  and expand the corner <strong>Report Preview</strong> panel to preview and download clean <code>.doc</code> or <code>.txt</code> reports.
</p>

<figure>
  <img src="../outputs/portal_ui_preview.png" alt="GlowStyle Beauty Trend, Viral Short-Video and Inventory Management Portal">
  <figcaption>Figure 4: Live GlowStyle Beauty Trend, Viral Short-Video, and Inventory Management Portal with the floating pop-out AI Assistant window.</figcaption>
</figure>

<h3>4.3 End-to-End Manager Demonstration (<code>step5_demo.py</code>) and Verified Results</h3>
<pre><code>{code_step5}</code></pre>

<figure>
  <img src="../outputs/step5_bundles_and_promo.png" alt="Discount Tier Profitability and ANN Promo Lift">
  <figcaption>Figure 5: Net profit per session versus conversion rate across discount tiers (left) and Keras ANN predicted conversion lift for Vitamin C Glow Serum on TikTok (right).</figcaption>
</figure>

<pre class="log">{log_step5}</pre>

<h2 class="page-break">5. Limitations, Ethics, and Future Improvements</h2>
<ul>
  <li><strong>Hallucination and Sycophancy:</strong> Delegating all KPI calculations, bundle frequencies, stock forecasts, and ANN predictions to Function Calling prevented numerical fabrication during testing (including Turn 6's refusal to invent supplier costs). However, qualitative marketing advice generated by the LLM remains probabilistic and requires human manager oversight (Stanford Online, 2023).</li>
  <li><strong>Explainability ("Black Box" Risk):</strong> As highlighted in Week 6 (FPT Greenwich, 2025c, slide 11) and Week 1 (FPT Greenwich, 2025a, slide 15: <em>Lack of Transparency</em>), internal hidden-layer weights in an ANN are opaque to non-technical stakeholders. Future versions should incorporate SHAP or LIME explanations so managers can inspect exactly which behavioural or discount variable drove each prediction.</li>
  <li><strong>Simulated Dataset and Dynamic Seasonality:</strong> This MVP uses a controlled 6,000-session benchmark dataset to evaluate end-to-end architecture without exposing proprietary retail records. Production deployment would connect to live point-of-sale databases and retrain periodically to capture seasonal beauty trends (such as summer sunscreen peaks and holiday gift bundles).</li>
  <li><strong>Privacy, Governance, and Security:</strong> Consistent with Week 1 (FPT Greenwich, 2025a, slide 15: <em>Need for Governance and Regulation</em>), session identifiers are excluded before modelling, API credentials are isolated in <code>.env</code>, and production deployment would enforce data anonymization and role-based access control prior to transmitting customer attributes to external cloud LLM APIs.</li>
</ul>

<h2>6. References</h2>
<ul class="harvard-refs">
  <li>Abadi, M., Agarwal, A., Barham, P., Brevdo, E., Chen, Z., Citro, C., Corrado, G.S., Davis, A., Dean, J., Devin, M., Ghemawat, S., Goodfellow, I., Harp, A., Irving, G., Isard, M., Jia, Y., Jozefowicz, R., Kaiser, L., Kudlur, M., Levenberg, J., Mane, D., Monga, R., Moore, S., Murray, D., Olah, C., Schuster, M., Shlens, J., Steiner, B., Sutskever, I., Talwar, K., Tucker, P., Vanhoucke, V., Vasudevan, V., Viegas, F., Vinyals, O., Warden, P., Wattenberg, M., Wicke, M., Yu, Y. and Zheng, X. (2016) <em>TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems</em>. Available at: https://www.tensorflow.org/ (Accessed: 22 December 2026).</li>
  <li>FPT Greenwich (2025a) <em>AIGW201 Introduction to Artificial Intelligence &ndash; Week 1: A Brief Introduction about AI and Intelligent Agents</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>FPT Greenwich (2025b) <em>AIGW201 Introduction to Artificial Intelligence &ndash; Week 4: Machine Learning &ndash; Supervised Learning and Data Preprocessing</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>FPT Greenwich (2025c) <em>AIGW201 Introduction to Artificial Intelligence &ndash; Week 6: Artificial Neural Network and Deep Learning</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>FPT Greenwich (2025d) <em>AIGW201 Introduction to Artificial Intelligence &ndash; Week 8: Natural Language Processing (NLP)</em> [Lecture Slides]. FPT Greenwich.</li>
  <li>Google AI (2026) <em>Google GenAI Python SDK and Gemini API Function Calling Documentation</em>. Available at: https://ai.google.dev/gemini-api/docs (Accessed: 22 December 2026).</li>
  <li>Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M. and Duchesnay, E. (2011) 'Scikit-learn: Machine Learning in Python', <em>Journal of Machine Learning Research</em>, 12, pp. 2825&ndash;2830.</li>
  <li>Stanford Online (2023) <em>How Large Language Models Work</em> [Video]. Available at: https://www.youtube.com/watch?v=I7zvCSGMkoc (Accessed: 22 December 2026).</li>
  <li>Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, L. and Polosukhin, I. (2017) 'Attention Is All You Need', <em>Advances in Neural Information Processing Systems (NeurIPS)</em>, 30, pp. 5998&ndash;6008.</li>
</ul>

</body>
</html>
"""

out_html = "report/AIGW201_Coursework_LeThiPhuongNhi_001515855.html"
with open(out_html, "w", encoding="utf-8") as f:
    f.write(report_html)

print("Generated Harvard-formatted HTML report:", out_html, f"({os.path.getsize(out_html):,} bytes)")
