"""GlowStyle Beauty Trend, Short-Video & Stock Portal with YesStyle-Style Pop-Out Chat."""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step3_tools import (
    analyze_discount_campaigns,
    get_store_behavior_kpis,
    get_top_selling_products,
    get_viral_video_stock_forecast,
    recommend_product_bundles,
)
from step4_assistant import ask_assistant, create_assistant

HOST, PORT = "127.0.0.1", 8000
CHAT_LOCK = threading.Lock()
CHAT_SESSION = create_assistant(temperature=0.2)

def get_portal_data() -> dict:
    """Collect live KPIs, bestsellers, viral short-video impact, stock plan, and promos."""
    return {
        "kpis": get_store_behavior_kpis(),
        "top_products": get_top_selling_products(8)["top_products"],
        "bundles": recommend_product_bundles()["recommended_bundles"],
        "discounts": analyze_discount_campaigns(),
        "stock_forecast": get_viral_video_stock_forecast(14),
    }

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GlowStyle – Beauty Trend, Viral Video &amp; Inventory Portal</title>
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
  body { margin: 0; background: #f8f9fa; color: #1f2937; min-height: 100vh; }

  /* YesStyle-inspired Clean Top Header & Navigation */
  .top-promo {
    background: #2d1e2f; color: #fce7f3; text-align: center;
    padding: 7px 14px; font-size: 12px; letter-spacing: .2px;
  }
  .navbar {
    background: #fff; border-bottom: 1px solid #e5e7eb; padding: 14px 32px;
    display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 20;
  }
  .brand-wrap { display: flex; align-items: center; gap: 10px; }
  .brand-mark {
    width: 30px; height: 30px; border-radius: 7px; background: #52c41a; color: #fff;
    display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 16px;
  }
  .brand-name { font-size: 20px; font-weight: 800; color: #111827; letter-spacing: -.3px; }
  .brand-tag { font-size: 11px; color: #6b7280; background: #f3f4f6; padding: 3px 8px; border-radius: 10px; }
  .nav-tabs { display: flex; gap: 8px; }
  .nav-btn {
    border: none; background: transparent; padding: 8px 14px; border-radius: 8px;
    font-size: 13.5px; font-weight: 600; color: #4b5563; cursor: pointer;
  }
  .nav-btn:hover { background: #f3f4f6; color: #111827; }
  .nav-btn.active { background: #ecfdf5; color: #15803d; }

  .container { max-width: 1260px; margin: 0 auto; padding: 22px 28px 90px 28px; }
  .view { display: none; }
  .view.active { display: block; }

  /* KPI Strip */
  .kpi-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 22px; }
  .kpi-card {
    background: #fff; border: 1px solid #e5e7eb; border-radius: 12px; padding: 16px 18px;
    box-shadow: 0 1px 4px rgba(0,0,0,.04);
  }
  .kpi-lbl { font-size: 12px; color: #6b7280; font-weight: 500; }
  .kpi-val { font-size: 24px; font-weight: 800; color: #111827; margin: 5px 0 3px 0; }
  .kpi-val.green { color: #16a34a; }
  .kpi-val.rose { color: #be185d; }
  .kpi-sub { font-size: 11.5px; color: #6b7280; }

  .sec-title { font-size: 16px; font-weight: 700; color: #111827; margin: 22px 0 12px 0; display: flex; justify-content: space-between; align-items: center; }
  .sec-hint { font-size: 12px; font-weight: 400; color: #6b7280; }

  /* Product Visual Trend Grid */
  .prod-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 24px; }
  .prod-card {
    background: #fff; border: 1px solid #e5e7eb; border-radius: 12px; overflow: hidden;
    display: flex; flex-direction: column; box-shadow: 0 2px 6px rgba(0,0,0,.04);
  }
  .prod-img {
    height: 138px; display: flex; align-items: center; justify-content: center; position: relative;
  }
  .trend-badge {
    position: absolute; top: 10px; left: 10px; background: #111827; color: #fff;
    font-size: 10.5px; font-weight: 700; padding: 3px 8px; border-radius: 12px;
  }
  .stock-badge {
    position: absolute; top: 10px; right: 10px; font-size: 10.5px; font-weight: 700;
    padding: 3px 8px; border-radius: 12px;
  }
  .st-urgent { background: #fee2e2; color: #b91c1c; }
  .st-soon { background: #fef3c7; color: #b45309; }
  .st-ok { background: #dcfce7; color: #166534; }
  .prod-body { padding: 12px 14px; flex: 1; display: flex; flex-direction: column; }
  .prod-cat { font-size: 11px; color: #6b7280; text-transform: uppercase; letter-spacing: .4px; }
  .prod-name { font-size: 13.5px; font-weight: 700; color: #111827; margin: 3px 0 6px 0; }
  .prod-stats { font-size: 12px; color: #4b5563; display: flex; justify-content: space-between; margin-bottom: 8px; }
  .prod-restock {
    margin-top: auto; background: #f9fafb; border-top: 1px solid #f3f4f6;
    padding: 9px 14px; display: flex; justify-content: space-between; align-items: center; font-size: 12px;
  }

  /* Trending Short Videos Row */
  .video-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 24px; }
  .video-card {
    background: #fff; border: 1px solid #e5e7eb; border-radius: 12px; overflow: hidden;
    box-shadow: 0 2px 6px rgba(0,0,0,.04);
  }
  .video-thumb {
    height: 116px; padding: 12px; color: #fff; display: flex; flex-direction: column; justify-content: space-between;
    position: relative;
  }
  .play-icon {
    position: absolute; right: 12px; bottom: 10px; width: 32px; height: 32px; border-radius: 50%;
    background: rgba(255,255,255,.24); backdrop-filter: blur(4px);
    display: flex; align-items: center; justify-content: center; font-size: 13px;
  }
  .v-views { font-size: 11px; font-weight: 700; background: rgba(0,0,0,.35); padding: 3px 8px; border-radius: 10px; align-self: flex-start; }
  .v-title { font-size: 13px; font-weight: 700; line-height: 1.3; padding-right: 36px; }
  .video-meta { padding: 11px 13px; font-size: 12px; color: #374151; line-height: 1.5; }

  /* Card & Tables */
  .card { background: #fff; border: 1px solid #e5e7eb; border-radius: 12px; padding: 18px 20px; margin-bottom: 20px; box-shadow: 0 1px 4px rgba(0,0,0,.04); }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { padding: 10px; border-bottom: 1px solid #f3f4f6; text-align: left; }
  th { font-size: 12px; color: #4b5563; background: #f9fafb; font-weight: 600; }
  .mini-btn { background: #ecfdf5; color: #15803d; border: 1px solid #bbf7d0; border-radius: 6px; padding: 5px 10px; font-size: 12px; cursor: pointer; font-weight: 600; }
  .mini-btn:hover { background: #dcfce7; }

  /* YESSTYLE-STYLE FLOATING POP-OUT CHAT WIDGET (Bottom-Right) */
  .chat-launcher {
    position: fixed; right: 24px; bottom: 22px; z-index: 60;
    width: 58px; height: 58px; border-radius: 50%; border: none; cursor: pointer;
    background: #1ed700; color: #fff; font-size: 24px;
    box-shadow: 0 8px 24px rgba(30,215,0,.38); display: flex; align-items: center; justify-content: center;
  }
  .chat-launcher:hover { filter: brightness(0.95); transform: scale(1.04); }
  .chat-launcher.hidden { display: none; }

  .chat-popup {
    position: fixed; right: 24px; bottom: 22px; z-index: 70;
    width: 375px; height: 550px; border-radius: 12px; overflow: hidden;
    background: #f5f5f5; box-shadow: 0 14px 40px rgba(0,0,0,.22); border: 1px solid #e5e7eb;
    display: none; flex-direction: column; transition: width 0.22s ease;
  }
  .chat-popup.open { display: flex; }
  .chat-popup.expanded { width: 730px; }

  .chat-pop-header {
    background: #1ed700; color: #fff; padding: 13px 16px;
    display: flex; justify-content: space-between; align-items: center;
  }
  .chat-pop-title { display: flex; align-items: center; gap: 9px; font-size: 16px; font-weight: 700; }
  .chat-pop-ctrls { display: flex; align-items: center; gap: 10px; }
  .pop-icon-btn {
    background: none; border: none; color: #fff; font-size: 18px; cursor: pointer;
    padding: 2px 6px; border-radius: 4px; line-height: 1; font-weight: 700;
  }
  .pop-icon-btn:hover { background: rgba(255,255,255,.18); }

  .chat-pop-body { flex: 1; display: flex; min-height: 0; position: relative; }
  .chat-col { flex: 1; display: flex; flex-direction: column; min-width: 0; position: relative; background: #f4f4f5; }

  #messages { flex: 1; overflow-y: auto; padding: 14px; display: flex; flex-direction: column; gap: 10px; }
  .msg { max-width: 86%; padding: 10px 13px; border-radius: 10px; font-size: 13.2px; line-height: 1.5; box-shadow: 0 1px 3px rgba(0,0,0,.06); }
  .bot { align-self: flex-start; background: #fff; color: #1f2937; border-top-left-radius: 2px; }
  .user { align-self: flex-end; background: #16a34a; color: #fff; border-top-right-radius: 2px; white-space: pre-wrap; }
  .bot p { margin: 0 0 6px 0; } .bot p:last-of-type { margin-bottom: 0; }
  .bot ul, .bot ol { margin: 4px 0 6px 17px; padding: 0; } .bot li { margin-bottom: 3px; }
  .thinking { color: #6b7280; font-style: italic; }

  /* Subtle Right-Corner Report Preview Pill inside Pop-out Chat */
  .preview-pill {
    position: absolute; right: 10px; top: 8px; z-index: 10;
    background: rgba(255,255,255,.96); border: 1px solid #d1d5db; border-radius: 8px;
    padding: 5px 10px; font-size: 11px; color: #15803d; font-weight: 600; cursor: pointer;
    box-shadow: 0 2px 8px rgba(0,0,0,.08); display: none; align-items: center; gap: 6px;
  }
  .preview-pill.visible { display: flex; }
  .preview-pill:hover { background: #ecfdf5; border-color: #16a34a; }
  .pill-dot { width: 6px; height: 6px; border-radius: 50%; background: #16a34a; }

  form#chatForm { display: flex; align-items: center; gap: 8px; padding: 10px 12px; background: #fff; border-top: 1px solid #e5e7eb; }
  form#chatForm input { flex: 1; border: none; outline: none; font-size: 13.5px; padding: 6px 4px; color: #111827; }
  button.send-plane {
    background: none; border: none; color: #1f2937; font-size: 18px; cursor: pointer; padding: 4px 6px;
  }
  button.send-plane:hover { color: #16a34a; }
  button.send-plane:disabled { opacity: .35; cursor: wait; }

  /* Expandable Report Preview Panel beside Pop-out Chat */
  .preview-pane {
    width: 0; overflow: hidden; border-left: 0 solid #e5e7eb; background: #fafafa;
    display: flex; flex-direction: column; transition: width 0.22s ease;
  }
  .preview-pane.open { width: 355px; border-left-width: 1px; }
  .pv-head { padding: 10px 14px; background: #fff; border-bottom: 1px solid #e5e7eb; display: flex; justify-content: space-between; align-items: center; min-width: 355px; font-size: 13px; }
  .pv-tabs { display: flex; gap: 6px; padding: 8px 14px; border-bottom: 1px solid #e5e7eb; min-width: 355px; }
  .tab-btn { flex: 1; padding: 5px 8px; font-size: 11.5px; border: 1px solid #d1d5db; background: #fff; color: #4b5563; border-radius: 6px; cursor: pointer; }
  .tab-btn.active { background: #16a34a; color: #fff; border-color: #16a34a; }
  .pv-scroll { flex: 1; overflow-y: auto; padding: 12px 14px; min-width: 355px; }
  .doc-sheet { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 14px; font-size: 12px; line-height: 1.5; }
  .doc-sheet h3 { margin: 0 0 4px 0; font-size: 13px; border-bottom: 1px solid #e5e7eb; padding-bottom: 5px; }
  .doc-meta { font-size: 10.5px; color: #6b7280; margin-bottom: 8px; }
  .doc-role { font-size: 10.5px; font-weight: 700; text-transform: uppercase; color: #15803d; margin-top: 8px; }
  .doc-divider { border: none; border-top: 1px dashed #d1d5db; margin: 9px 0; }
  .pv-foot { padding: 10px 14px; background: #fff; border-top: 1px solid #e5e7eb; display: flex; gap: 6px; min-width: 355px; }
  .act-btn { flex: 1; padding: 7px; font-size: 11.5px; border-radius: 6px; border: 1px solid #d1d5db; background: #fff; cursor: pointer; font-weight: 600; color: #1f2937; }
  .act-btn.primary { background: #16a34a; color: #fff; border-color: #16a34a; }
</style>
</head>
<body>
  <div class="top-promo">GlowStyle Internal Operations · Live Viral Trend Tracking, Short-Video Attribution &amp; 14-Day Stock Forecast</div>
  <header class="navbar">
    <div class="brand-wrap">
      <div class="brand-mark">G</div>
      <span class="brand-name">glowstyle</span>
      <span class="brand-tag">Merchandising &amp; Stock Manager</span>
    </div>
    <nav class="nav-tabs">
      <button class="nav-btn active" onclick="switchView('trends', this)">Trends &amp; Stock</button>
      <button class="nav-btn" onclick="switchView('bundles', this)">Bundles &amp; Promos</button>
      <button class="nav-btn" onclick="toggleChat(true)">Chat Assistant</button>
    </nav>
  </header>

  <main class="container">
    <!-- TAB 1: TRENDS, PRODUCT VISUALS, VIRAL VIDEOS & STOCK FORECAST -->
    <section id="view-trends" class="view active">
      <div class="kpi-grid" id="kpiGrid"></div>

      <div class="sec-title">
        <span>Trending Products &amp; Stock Alert</span>
        <span class="sec-hint">Visual catalog tracked against viral demand</span>
      </div>
      <div class="prod-grid" id="productGrid"></div>

      <div class="sec-title">
        <span>Trending Short Videos Driving Purchases (TikTok &amp; Reels)</span>
        <span class="sec-hint">Orders attributed to viral short-form video campaigns</span>
      </div>
      <div class="video-grid" id="videoGrid"></div>

      <div class="card">
        <div class="sec-title" style="margin-top:0;">
          <span>14-Day Inventory Restock Forecast Report</span>
          <button class="mini-btn" onclick="askStockReport()">Generate AI Restock Brief</button>
        </div>
        <table id="stockTable"></table>
      </div>
    </section>

    <!-- TAB 2: BUNDLES & DISCOUNT CAMPAIGNS -->
    <section id="view-bundles" class="view">
      <div class="card">
        <div class="sec-title" style="margin-top:0;"><span>Top Cross-Sell Product Bundles (Push Together)</span></div>
        <table id="bundleTable"></table>
      </div>
      <div class="card">
        <div class="sec-title" style="margin-top:0;"><span>Discount Tier Profitability (0% / 10% / 20% / 30%)</span></div>
        <table id="discountTable"></table>
      </div>
    </section>
  </main>

  <!-- Floating YesStyle-Style Green Chat Launcher -->
  <button id="chatLauncher" class="chat-launcher" onclick="toggleChat(true)" title="Open GlowStyle Assistant">💬</button>

  <!-- Floating Pop-Out Chat Support Window (YesStyle Style) -->
  <section id="chatPopup" class="chat-popup">
    <div class="chat-pop-header">
      <div class="chat-pop-title">💬 <span>GlowStyle Assistant</span></div>
      <div class="chat-pop-ctrls">
        <button class="pop-icon-btn" onclick="resetChat()" title="New chat" style="font-size:13px;">↻</button>
        <button class="pop-icon-btn" onclick="toggleChat(false)" title="Minimize">&minus;</button>
        <button class="pop-icon-btn" onclick="toggleChat(false)" title="Close">&times;</button>
      </div>
    </div>

    <div class="chat-pop-body">
      <div class="chat-col">
        <button id="previewPill" class="preview-pill" onclick="togglePreview(true)">
          <span class="pill-dot"></span><span>Report Preview</span>
        </button>

        <div id="messages">
          <div class="msg bot"><p>Hi there! Welcome back to GlowStyle. Go ahead and ask me anything about trending products, viral video sales, stock restock plans, or promo campaigns.</p></div>
        </div>

        <form id="chatForm">
          <input id="input" type="text" placeholder="Type your message" autocomplete="off" required />
          <button id="sendBtn" class="send-plane" type="submit" title="Send">&#10148;</button>
        </form>
      </div>

      <div id="previewPane" class="preview-pane">
        <div class="pv-head">
          <strong>File Preview</strong>
          <button class="pop-icon-btn" style="color:#6b7280;" onclick="togglePreview(false)">&times;</button>
        </div>
        <div class="pv-tabs">
          <button id="tabLatest" class="tab-btn active" onclick="setPreviewMode('latest')">Latest Reply</button>
          <button id="tabFull" class="tab-btn" onclick="setPreviewMode('full')">Full Chat</button>
        </div>
        <div class="pv-scroll"><div id="docSheet" class="doc-sheet"></div></div>
        <div class="pv-foot">
          <button class="act-btn primary" onclick="downloadDoc()">Download .doc</button>
          <button class="act-btn" onclick="downloadTxt()">Download .txt</button>
          <button id="copyBtn" class="act-btn" onclick="copyReport()">Copy</button>
        </div>
      </div>
    </div>
  </section>

<script>
  const DATA = __PORTAL_JSON__;

  const PRODUCT_STYLES = {
    "Relief Sun SPF50+ Sunscreen": { bg: "#fef9c3", accent: "#eab308", shape: "tube" },
    "Vitamin C Glow Serum":        { bg: "#ffedd5", accent: "#f97316", shape: "dropper" },
    "Snail Mucin Power Essence":   { bg: "#f3e8ff", accent: "#9333ea", shape: "pump" },
    "Heartleaf Cleansing Oil":     { bg: "#dcfce7", accent: "#16a34a", shape: "pump" },
    "Dewy Glow Cushion":           { bg: "#fce7f3", accent: "#db2777", shape: "compact" },
    "Velvet Blur Lip Tint":        { bg: "#ffe4e6", accent: "#e11d48", shape: "lip" },
    "Centella Soothing Toner":     { bg: "#ecfdf5", accent: "#059669", shape: "bottle" },
    "Barrier Ceramide Cream":      { bg: "#e0f2fe", accent: "#0284c7", shape: "jar" },
  };

  function productSvg(name) {
    const s = PRODUCT_STYLES[name] || { bg: "#f3f4f6", accent: "#6b7280", shape: "bottle" };
    if (s.shape === "dropper") {
      return `<svg width="64" height="92" viewBox="0 0 64 92"><rect x="26" y="4" width="12" height="16" rx="5" fill="#1f2937"/><rect x="22" y="18" width="20" height="8" rx="2" fill="#d1d5db"/><rect x="14" y="26" width="36" height="60" rx="8" fill="${s.accent}"/><rect x="19" y="40" width="26" height="28" rx="3" fill="rgba(255,255,255,.88)"/></svg>`;
    }
    if (s.shape === "compact") {
      return `<svg width="78" height="78" viewBox="0 0 78 78"><circle cx="39" cy="39" r="33" fill="${s.accent}"/><circle cx="39" cy="39" r="24" fill="rgba(255,255,255,.85)"/><circle cx="39" cy="39" r="14" fill="${s.bg}"/></svg>`;
    }
    if (s.shape === "lip") {
      return `<svg width="56" height="92" viewBox="0 0 56 92"><rect x="20" y="6" width="16" height="28" rx="4" fill="#111827"/><rect x="18" y="34" width="20" height="52" rx="6" fill="${s.accent}"/><rect x="22" y="48" width="12" height="22" rx="2" fill="rgba(255,255,255,.85)"/></svg>`;
    }
    if (s.shape === "tube") {
      return `<svg width="66" height="92" viewBox="0 0 66 92"><path d="M14 10 L52 10 L46 72 L20 72 Z" fill="${s.accent}"/><rect x="24" y="72" width="18" height="14" rx="3" fill="#fff" stroke="#d1d5db"/><rect x="22" y="26" width="22" height="24" rx="3" fill="rgba(255,255,255,.88)"/></svg>`;
    }
    return `<svg width="64" height="92" viewBox="0 0 64 92"><rect x="24" y="8" width="16" height="12" rx="3" fill="#374151"/><rect x="15" y="20" width="34" height="66" rx="9" fill="${s.accent}"/><rect x="20" y="36" width="24" height="28" rx="3" fill="rgba(255,255,255,.88)"/></svg>`;
  }

  function renderPortal() {
    const k = DATA.kpis;
    const sf = DATA.stock_forecast;
    const urgentCount = sf.stock_plan.filter(r => r.stock_status === "Urgent Restock").length;
    document.getElementById("kpiGrid").innerHTML = `
      <div class="kpi-card"><div class="kpi-lbl">Total Net Revenue</div><div class="kpi-val green">$${k.total_net_revenue_usd.toLocaleString()}</div><div class="kpi-sub">Net profit: $${k.total_net_profit_usd.toLocaleString()}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Store Conversion Rate</div><div class="kpi-val">${k.conversion_rate_pct}%</div><div class="kpi-sub">${k.total_orders.toLocaleString()} orders / ${k.total_sessions.toLocaleString()} sessions</div></div>
      <div class="kpi-card"><div class="kpi-lbl">14-Day Units to Restock</div><div class="kpi-val rose">${sf.total_units_to_restock.toLocaleString()} units</div><div class="kpi-sub">${urgentCount} SKUs marked Urgent Restock</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Best Profit Promo Tier</div><div class="kpi-val">10% OFF</div><div class="kpi-sub">Top total profit: $24,388 (63.8% conv)</div></div>
    `;

    document.getElementById("productGrid").innerHTML = sf.stock_plan.slice(0, 8).map(item => {
      const st = PRODUCT_STYLES[item.product] || { bg: "#f3f4f6" };
      const stCls = item.stock_status === "Urgent Restock" ? "st-urgent" : (item.stock_status === "Restock Soon" ? "st-soon" : "st-ok");
      return `
        <div class="prod-card">
          <div class="prod-img" style="background:${st.bg};">
            <span class="trend-badge">🔥 +${item.trend_lift_pct}% Video Lift</span>
            <span class="stock-badge ${stCls}">${item.stock_status}</span>
            ${productSvg(item.product)}
          </div>
          <div class="prod-body">
            <div class="prod-cat">${item.category} · $${item.unit_price_usd.toFixed(2)}</div>
            <div class="prod-name">${item.product}</div>
            <div class="prod-stats"><span>Stock: <strong>${item.current_stock}</strong></span><span>14d Need: <strong>${item.forecast_demand_units}</strong></span></div>
          </div>
          <div class="prod-restock">
            <span>Restock: <strong style="color:#be185d;">+${item.recommended_restock_units}</strong></span>
            <button class="mini-btn" onclick="askProductStock('${item.product}')">Ask AI</button>
          </div>
        </div>
      `;
    }).join("");

    const vColors = [
      "linear-gradient(135deg,#be185d,#7e22ce)",
      "linear-gradient(135deg,#ea580c,#db2777)",
      "linear-gradient(135deg,#0f766e,#2563eb)",
      "linear-gradient(135deg,#4f46e5,#9333ea)",
    ];
    document.getElementById("videoGrid").innerHTML = sf.stock_plan.slice(0, 4).map((item, i) => `
      <div class="video-card">
        <div class="video-thumb" style="background:${vColors[i % 4]};">
          <span class="v-views">▶ ${(item.video_views_k / 1000).toFixed(2)}M views</span>
          <div class="v-title">${item.viral_video}</div>
          <div class="play-icon">▶</div>
        </div>
        <div class="video-meta">
          <div><strong>Product:</strong> ${item.product}</div>
          <div><strong>Video-Driven Orders:</strong> ${item.video_driven_orders} orders (+${item.trend_lift_pct}% lift)</div>
          <div><strong>Prep Stock:</strong> <strong style="color:#be185d;">+${item.recommended_restock_units} units</strong></div>
        </div>
      </div>
    `).join("");

    document.getElementById("stockTable").innerHTML =
      "<thead><tr><th>Product</th><th>Viral Short Video</th><th>Video Orders</th><th>Current Stock</th><th>14d Forecast</th><th>Prepare Restock</th><th>Status</th></tr></thead><tbody>" +
      sf.stock_plan.map(r => {
        const cls = r.stock_status === "Urgent Restock" ? "st-urgent" : (r.stock_status === "Restock Soon" ? "st-soon" : "st-ok");
        return `<tr><td><strong>${r.product}</strong></td><td>${r.viral_video} (${(r.video_views_k/1000).toFixed(2)}M)</td><td>${r.video_driven_orders}</td><td>${r.current_stock}</td><td>${r.forecast_demand_units}</td><td><strong style="color:#be185d;">+${r.recommended_restock_units}</strong></td><td><span class="stock-badge ${cls}" style="position:static;">${r.stock_status}</span></td></tr>`;
      }).join("") + "</tbody>";

    document.getElementById("bundleTable").innerHTML =
      "<thead><tr><th>Primary Product</th><th>Push Together With</th><th>Co-Purchases</th><th>Avg Bundle Revenue</th></tr></thead><tbody>" +
      DATA.bundles.map(b => `<tr><td><strong>${b.ProductName}</strong></td><td>${b.PairedProduct}</td><td><strong>${b.co_purchase_orders}</strong></td><td>$${b.avg_order_revenue_usd.toFixed(2)}</td></tr>`).join("") + "</tbody>";

    document.getElementById("discountTable").innerHTML =
      "<thead><tr><th>Discount Tier</th><th>Sessions</th><th>Conversion</th><th>Revenue / Session</th><th>Net Profit / Session</th><th>Total Profit</th></tr></thead><tbody>" +
      DATA.discounts.discount_tiers.map(t => `<tr><td><strong>${t.DiscountPct}% OFF</strong></td><td>${t.sessions.toLocaleString()}</td><td>${t.conversion_rate_pct}%</td><td>$${t.revenue_per_session_usd.toFixed(2)}</td><td><strong>$${t.profit_per_session_usd.toFixed(2)}</strong></td><td>$${t.total_profit_usd.toLocaleString()}</td></tr>`).join("") + "</tbody>";
  }

  function switchView(id, btn) {
    document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
    document.getElementById("view-" + id).classList.add("active");
    document.querySelectorAll(".nav-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
  }

  /* Pop-Out Chat & Expandable Report Preview */
  const chatPopup = document.getElementById("chatPopup");
  const chatLauncher = document.getElementById("chatLauncher");
  const messages = document.getElementById("messages");
  const form = document.getElementById("chatForm");
  const input = document.getElementById("input");
  const sendBtn = document.getElementById("sendBtn");
  const previewPill = document.getElementById("previewPill");
  const previewPane = document.getElementById("previewPane");
  const docSheet = document.getElementById("docSheet");
  const tabLatest = document.getElementById("tabLatest");
  const tabFull = document.getElementById("tabFull");
  const copyBtn = document.getElementById("copyBtn");

  const transcript = [];
  let previewMode = "latest";
  let latestRawReply = "";

  function toggleChat(open) {
    chatPopup.classList.toggle("open", open);
    chatLauncher.classList.toggle("hidden", open);
    if (open) setTimeout(() => input.focus(), 120);
  }

  function askStockReport() {
    toggleChat(true);
    submitText("Summarize our 14-day stock restock report based on trending short videos and tell me which top 3 products need urgent inventory preparation.");
  }

  function askProductStock(prod) {
    toggleChat(true);
    submitText(`Check viral video demand and stock forecast for ${prod}, and recommend how many units to restock plus the best bundle pair.`);
  }

  function escapeHtml(s) { return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"); }
  function stripMarkdown(t) { return t.replace(/\*\*(.*?)\*\*/g,"$1").replace(/\*(.*?)\*/g,"$1").replace(/^\s*[\*\-]\s+/gm,"- ").replace(/^#+\s*/gm,"").trim(); }
  function renderCleanHtml(text) {
    const lines = text.split(/\r?\n/); let html = "", inUl = false, inOl = false;
    const close = () => { if (inUl) { html += "</ul>"; inUl = false; } if (inOl) { html += "</ol>"; inOl = false; } };
    const fmt = (s) => escapeHtml(s).replace(/\*\*(.+?)\*\*/g,"<strong>$1</strong>").replace(/\*(.+?)\*/g,"<em>$1</em>");
    for (const raw of lines) {
      const line = raw.trim(); if (!line) { close(); continue; }
      const ul = line.match(/^[\*\-•]\s+(.*)$/); const ol = line.match(/^\d+\.\s+(.*)$/);
      if (ul) { if (inOl) { html += "</ol>"; inOl = false; } if (!inUl) { html += "<ul>"; inUl = true; } html += "<li>"+fmt(ul[1])+"</li>"; }
      else if (ol) { if (inUl) { html += "</ul>"; inUl = false; } if (!inOl) { html += "<ol>"; inOl = true; } html += "<li>"+fmt(ol[1])+"</li>"; }
      else { close(); html += "<p>"+fmt(line.replace(/^#+\s*/,""))+"</p>"; }
    }
    close(); return html || "<p></p>";
  }

  function getPreviewContent() {
    const dateStr = new Date().toLocaleString();
    if (previewMode === "latest") {
      return {
        filenameBase: "glowstyle_stock_trend_report",
        html: `<h3>GlowStyle Trend &amp; Stock Brief</h3><div class="doc-meta">Generated: ${escapeHtml(dateStr)}</div>${renderCleanHtml(latestRawReply)}`,
        plain: `GlowStyle Trend & Stock Brief\nGenerated: ${dateStr}\n\n${stripMarkdown(latestRawReply)}\n`,
      };
    }
    const htmlBlocks = transcript.map(m => `<div class="doc-role">${escapeHtml(m.role)}</div>${m.role==="Manager"?`<p>${escapeHtml(m.raw)}</p>`:renderCleanHtml(m.raw)}`).join('<hr class="doc-divider">');
    const plainBlocks = transcript.map(m => `${m.role}:\n${stripMarkdown(m.raw)}`).join("\n\n---\n\n");
    return {
      filenameBase: "glowstyle_full_report",
      html: `<h3>GlowStyle Conversation Summary</h3><div class="doc-meta">Generated: ${escapeHtml(dateStr)}</div>${htmlBlocks}`,
      plain: `GlowStyle Conversation Summary\nGenerated: ${dateStr}\n\n${plainBlocks}\n`,
    };
  }

  function updatePreview() {
    if (!latestRawReply) return;
    docSheet.innerHTML = getPreviewContent().html;
    if (!previewPane.classList.contains("open")) previewPill.classList.add("visible");
  }

  function togglePreview(open) {
    if (open) { updatePreview(); previewPane.classList.add("open"); chatPopup.classList.add("expanded"); previewPill.classList.remove("visible"); }
    else { previewPane.classList.remove("open"); chatPopup.classList.remove("expanded"); if (latestRawReply) previewPill.classList.add("visible"); }
  }

  function setPreviewMode(mode) {
    previewMode = mode; tabLatest.classList.toggle("active", mode === "latest"); tabFull.classList.toggle("active", mode === "full"); updatePreview();
  }

  function triggerDownload(name, content, mime) {
    const blob = new Blob([content], {type: mime}); const url = URL.createObjectURL(blob);
    const a = document.createElement("a"); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(url);
  }
  function downloadDoc() {
    const c = getPreviewContent();
    triggerDownload(c.filenameBase+".doc", `<html><head><meta charset="utf-8"><style>body{font-family:Arial,sans-serif;line-height:1.5;}</style></head><body>${c.html}</body></html>`, "application/msword;charset=utf-8");
  }
  function downloadTxt() { const c = getPreviewContent(); triggerDownload(c.filenameBase+".txt", c.plain, "text/plain;charset=utf-8"); }
  async function copyReport() { await navigator.clipboard.writeText(getPreviewContent().plain); copyBtn.textContent = "Copied!"; setTimeout(() => { copyBtn.textContent = "Copy"; }, 1400); }

  function addUser(text) {
    transcript.push({role: "Manager", raw: text});
    const d = document.createElement("div"); d.className = "msg user"; d.textContent = text;
    messages.appendChild(d); messages.scrollTop = messages.scrollHeight;
  }
  function addBot(text, isThinking = false) {
    const d = document.createElement("div"); d.className = "msg bot" + (isThinking ? " thinking" : "");
    if (isThinking) { d.textContent = text; }
    else { latestRawReply = text; transcript.push({role: "Assistant", raw: text}); d.innerHTML = renderCleanHtml(text); updatePreview(); }
    messages.appendChild(d); messages.scrollTop = messages.scrollHeight; return d;
  }

  async function submitText(text) {
    if (sendBtn.disabled) return;
    addUser(text); input.value = ""; sendBtn.disabled = true;
    let s = 0; const wait = addBot("Analyzing trends & stock... (0s)", true);
    const timer = setInterval(() => { s += 1; wait.textContent = `Analyzing trends & stock... (${s}s)`; }, 1000);
    try {
      const res = await fetch("/chat", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({message: text}) });
      const data = await res.json(); clearInterval(timer); wait.remove();
      addBot(data.reply || ("Error: " + data.error));
    } catch (e) { clearInterval(timer); wait.remove(); addBot("Connection error: " + e); }
    finally { sendBtn.disabled = false; input.focus(); }
  }

  async function resetChat() {
    await fetch("/reset", {method: "POST"});
    transcript.length = 0; latestRawReply = ""; togglePreview(false); previewPill.classList.remove("visible");
    messages.innerHTML = '<div class="msg bot"><p>Hi again! Fresh session started — what trends or stock plans would you like to check?</p></div>';
  }

  form.addEventListener("submit", e => { e.preventDefault(); if (input.value.trim()) submitText(input.value.trim()); });
  renderPortal();
  if (new URLSearchParams(window.location.search).get("chat") === "open") toggleChat(true);
</script>
</body>
</html>"""

PORTAL_HTML = HTML_PAGE.replace("__PORTAL_JSON__", json.dumps(get_portal_data()))

class GlowStyleHandler(BaseHTTPRequestHandler):
    """Serve the GlowStyle Trend/Video/Stock Portal and integrated Pop-out AI Chat API."""

    def do_GET(self):
        path = self.path.split("?")[0]
        if path not in ("/", "/index.html"):
            self.send_response(204); self.end_headers(); return
        body = PORTAL_HTML.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        global CHAT_SESSION
        if self.path == "/reset":
            with CHAT_LOCK: CHAT_SESSION = create_assistant(temperature=0.2)
            body = b'{"status":"ok"}'
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
            return
        if self.path != "/chat":
            self.send_error(404); return
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length).decode("utf-8"))
        user_msg = payload.get("message", "")
        t0 = time.time()
        print(f"[GlowStyle AI] Query: {user_msg[:80]}", flush=True)
        try:
            with CHAT_LOCK:
                reply, tools = ask_assistant(CHAT_SESSION, user_msg)
            print(f"[GlowStyle AI] Replied in {time.time() - t0:.1f}s | Tools: {tools}", flush=True)
            body = json.dumps({"reply": reply}).encode("utf-8")
            self.send_response(200)
        except Exception as exc:
            print(f"[GlowStyle AI] Error after {time.time() - t0:.1f}s: {exc}", flush=True)
            body = json.dumps({"error": str(exc)}).encode("utf-8")
            self.send_response(500)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), GlowStyleHandler)
    print(f"GlowStyle Trend & Stock Portal running at http://{HOST}:{PORT}", flush=True)
    server.serve_forever()
