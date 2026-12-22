"""GlowStyle Beauty Commerce Management Portal with Integrated AI Assistant."""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step3_tools import (
    analyze_discount_campaigns,
    get_store_behavior_kpis,
    get_top_selling_products,
    recommend_product_bundles,
)
from step4_assistant import ask_assistant, create_assistant

HOST, PORT = "127.0.0.1", 8000
CHAT_LOCK = threading.Lock()
CHAT_SESSION = create_assistant(temperature=0.2)

def get_portal_data() -> dict:
    """Collect live store behavior, bestsellers, cross-sell bundles, and discount stats."""
    return {
        "kpis": get_store_behavior_kpis(),
        "top_products": get_top_selling_products(8)["top_products"],
        "bundles": recommend_product_bundles()["recommended_bundles"],
        "discounts": analyze_discount_campaigns(),
    }

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GlowStyle – Beauty Commerce Management Portal</title>
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
  body { margin: 0; background: #fdf8f9; color: #2b2129; min-height: 100vh; display: flex; }

  /* YesStyle-inspired Soft Rose & Berry Sidebar */
  .sidebar {
    width: 235px; background: #2d1e2f; color: #fff;
    display: flex; flex-direction: column; padding: 22px 16px; flex-shrink: 0;
  }
  .brand { font-size: 20px; font-weight: 800; letter-spacing: .5px; color: #fbcfe8; }
  .brand-sub { font-size: 11.5px; color: #d6bcfa; margin: 3px 0 26px 0; opacity: .85; }
  .nav-item {
    display: flex; align-items: center; gap: 10px;
    padding: 10px 13px; border-radius: 10px; margin-bottom: 6px;
    color: #f3e8ff; font-size: 13.5px; cursor: pointer; border: none; background: transparent; text-align: left; width: 100%;
  }
  .nav-item:hover { background: rgba(255,255,255,0.09); }
  .nav-item.active { background: #be185d; color: #fff; font-weight: 600; }
  .sidebar-footer { margin-top: auto; font-size: 11.5px; color: #d8b4c8; border-top: 1px solid rgba(255,255,255,0.12); padding-top: 12px; line-height: 1.5; }

  /* Main Workspace */
  .main { flex: 1; display: flex; flex-direction: column; min-width: 0; }
  .topbar {
    background: #fff; border-bottom: 1px solid #f3dce4; padding: 15px 28px;
    display: flex; justify-content: space-between; align-items: center;
  }
  .topbar h1 { margin: 0; font-size: 18.5px; color: #2d1e2f; }
  .topbar-sub { font-size: 12px; color: #7c6876; margin-top: 2px; }
  .ai-toggle-btn {
    background: linear-gradient(135deg, #be185d, #db2777); color: #fff; border: none; border-radius: 22px;
    padding: 9px 18px; font-size: 13px; font-weight: 600; cursor: pointer;
    display: flex; align-items: center; gap: 8px; box-shadow: 0 4px 12px rgba(190,24,93,.22);
  }
  .ai-toggle-btn:hover { filter: brightness(1.05); }
  .ai-dot { width: 8px; height: 8px; border-radius: 50%; background: #fde68a; }

  .content { padding: 22px 28px; overflow-y: auto; flex: 1; }
  .section-view { display: none; }
  .section-view.active { display: block; }

  /* KPI Cards */
  .kpi-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 20px; }
  .kpi-card {
    background: #fff; border: 1px solid #f3dce4; border-radius: 12px; padding: 16px 18px;
    box-shadow: 0 2px 8px rgba(45,30,47,.04);
  }
  .kpi-label { font-size: 12px; color: #7c6876; font-weight: 500; margin-bottom: 6px; }
  .kpi-value { font-size: 24px; font-weight: 700; color: #2d1e2f; }
  .kpi-value.accent { color: #be185d; }
  .kpi-note { font-size: 11.5px; color: #7c6876; margin-top: 4px; }

  /* Cards & Charts */
  .panel-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 20px; }
  .card {
    background: #fff; border: 1px solid #f3dce4; border-radius: 12px; padding: 18px 20px;
    box-shadow: 0 2px 8px rgba(45,30,47,.04); margin-bottom: 18px;
  }
  .card h2 { margin: 0 0 14px 0; font-size: 15px; color: #2d1e2f; display: flex; justify-content: space-between; align-items: center; }
  .bar-row { margin-bottom: 12px; }
  .bar-meta { display: flex; justify-content: space-between; font-size: 13px; margin-bottom: 5px; }
  .bar-track { height: 10px; background: #fce7f3; border-radius: 6px; overflow: hidden; }
  .bar-fill { height: 100%; border-radius: 6px; background: linear-gradient(90deg, #ec4899, #be185d); }
  .bar-fill.soft { background: linear-gradient(90deg, #f59e0b, #ea580c); }

  /* Tables */
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { padding: 10px 10px; border-bottom: 1px solid #f3dce4; text-align: left; }
  th { font-size: 12px; color: #6b4c5e; background: #fdf2f8; font-weight: 600; }
  .tag { display: inline-block; padding: 3px 9px; border-radius: 12px; font-size: 11px; font-weight: 600; background: #fce7f3; color: #9d174d; }
  .tag.best { background: #dcfce7; color: #166534; }
  .tbl-btn { background: #fdf2f8; color: #be185d; border: 1px solid #fbcfe8; border-radius: 7px; padding: 5px 10px; font-size: 12px; cursor: pointer; font-weight: 500; }
  .tbl-btn:hover { background: #fce7f3; }

  /* Floating AI Assistant Button */
  .fab-ai {
    position: fixed; right: 24px; bottom: 24px; z-index: 40;
    background: linear-gradient(135deg, #be185d, #db2777); color: #fff; border: none; border-radius: 28px;
    padding: 12px 19px; font-size: 13.5px; font-weight: 600; cursor: pointer;
    box-shadow: 0 8px 24px rgba(190,24,93,.32); display: flex; align-items: center; gap: 8px;
  }
  .fab-ai:hover { transform: translateY(-1px); }
  .fab-ai.hidden { display: none; }

  /* Integrated AI Assistant Side Drawer */
  .ai-drawer {
    position: fixed; top: 0; right: -450px; width: 430px; height: 100vh; z-index: 50;
    background: #fff; border-left: 1px solid #f3dce4;
    box-shadow: -8px 0 32px rgba(45,30,47,.16);
    display: flex; flex-direction: column; transition: right 0.25s ease, width 0.22s ease;
  }
  .ai-drawer.open { right: 0; }
  .ai-drawer.preview-expanded { width: 780px; }

  .ai-header {
    background: #2d1e2f; color: #fff; padding: 14px 18px;
    display: flex; justify-content: space-between; align-items: center;
  }
  .ai-header h2 { margin: 0; font-size: 15.5px; font-weight: 600; }
  .ai-hdr-actions { display: flex; gap: 8px; align-items: center; }
  .ai-hdr-btn { background: rgba(255,255,255,0.12); color: #fff; border: 1px solid rgba(255,255,255,0.2); border-radius: 6px; padding: 5px 10px; font-size: 12px; cursor: pointer; }
  .ai-hdr-btn:hover { background: rgba(255,255,255,0.22); }
  .ai-close { background: none; border: none; color: #e9d5ff; font-size: 20px; cursor: pointer; padding: 0 4px; }
  .ai-close:hover { color: #fff; }

  .ai-body { flex: 1; display: flex; min-height: 0; position: relative; }
  .ai-chat-col { flex: 1; display: flex; flex-direction: column; min-width: 0; position: relative; }

  #messages { flex: 1; overflow-y: auto; padding: 16px; display: flex; flex-direction: column; gap: 12px; }
  .msg { max-width: 88%; padding: 10px 14px; border-radius: 12px; line-height: 1.54; font-size: 13.5px; }
  .user { align-self: flex-end; background: #be185d; color: #fff; border-bottom-right-radius: 3px; white-space: pre-wrap; }
  .bot { align-self: flex-start; background: #fdf8f9; border: 1px solid #f3dce4; color: #2b2129; border-bottom-left-radius: 3px; }
  .bot p { margin: 0 0 7px 0; }
  .bot p:last-of-type { margin-bottom: 0; }
  .bot ul, .bot ol { margin: 5px 0 7px 18px; padding: 0; }
  .bot li { margin-bottom: 3px; }
  .thinking { color: #8c6d7d; font-style: italic; }

  form#chatForm { display: flex; gap: 8px; padding: 12px 14px; border-top: 1px solid #f3dce4; background: #fff; }
  form#chatForm input { flex: 1; padding: 10px 12px; border: 1px solid #e5c6d2; border-radius: 8px; font-size: 13.5px; outline: none; }
  form#chatForm input:focus { border-color: #be185d; }
  button.send { background: #be185d; color: #fff; border: none; border-radius: 8px; padding: 0 16px; font-size: 13.5px; cursor: pointer; font-weight: 500; }
  button.send:disabled { opacity: 0.5; cursor: wait; }

  /* Subtle Right-Corner Report Preview Pill */
  .preview-pill {
    position: absolute; right: 12px; top: 10px; z-index: 10;
    background: rgba(255,255,255,0.96); border: 1px solid #f3c4d6; border-radius: 9px;
    padding: 6px 11px; font-size: 11.5px; color: #831843; cursor: pointer;
    box-shadow: 0 3px 10px rgba(45,30,47,.08); display: none; align-items: center; gap: 7px;
  }
  .preview-pill.visible { display: flex; }
  .preview-pill:hover { background: #fdf2f8; border-color: #be185d; }
  .pill-dot { width: 6px; height: 6px; border-radius: 50%; background: #be185d; }

  /* Expandable Report Preview Drawer */
  .preview-pane {
    width: 0; overflow: hidden; border-left: 0 solid #f3dce4; background: #fdf8f9;
    display: flex; flex-direction: column; transition: width 0.22s ease;
  }
  .preview-pane.open { width: 350px; border-left-width: 1px; }
  .pv-head { padding: 11px 14px; background: #fff; border-bottom: 1px solid #f3dce4; display: flex; justify-content: space-between; align-items: center; min-width: 350px; }
  .pv-head strong { font-size: 13px; color: #2d1e2f; }
  .pv-tabs { display: flex; gap: 6px; padding: 8px 14px; border-bottom: 1px solid #f3dce4; min-width: 350px; }
  .tab-btn { flex: 1; padding: 5px 8px; font-size: 11.5px; border: 1px solid #e5c6d2; background: #fff; color: #6b4c5e; border-radius: 6px; cursor: pointer; }
  .tab-btn.active { background: #be185d; color: #fff; border-color: #be185d; }
  .pv-scroll { flex: 1; overflow-y: auto; padding: 12px 14px; min-width: 350px; }
  .doc-sheet { background: #fff; border: 1px solid #f3dce4; border-radius: 8px; padding: 14px 16px; font-size: 12.5px; line-height: 1.5; color: #2b2129; }
  .doc-sheet h3 { margin: 0 0 4px 0; font-size: 13.5px; color: #2d1e2f; border-bottom: 1px solid #f3dce4; padding-bottom: 5px; }
  .doc-meta { font-size: 10.5px; color: #7c6876; margin-bottom: 10px; }
  .doc-role { font-size: 10.5px; font-weight: 700; text-transform: uppercase; color: #9d174d; margin-top: 8px; }
  .doc-divider { border: none; border-top: 1px dashed #e5c6d2; margin: 10px 0; }
  .pv-foot { padding: 10px 14px; background: #fff; border-top: 1px solid #f3dce4; display: flex; gap: 6px; min-width: 350px; }
  .act-btn { flex: 1; padding: 7px 8px; font-size: 12px; border-radius: 6px; border: 1px solid #e5c6d2; background: #fff; color: #2b2129; cursor: pointer; font-weight: 500; }
  .act-btn:hover { background: #fdf2f8; }
  .act-btn.primary { background: #be185d; color: #fff; border-color: #be185d; }
  .act-btn.primary:hover { background: #9d174d; }
</style>
</head>
<body>
  <nav class="sidebar">
    <div class="brand">GlowStyle</div>
    <div class="brand-sub">Beauty Commerce Manager</div>
    <button class="nav-item active" onclick="switchView('overview', this)">Store Overview</button>
    <button class="nav-item" onclick="switchView('bestsellers', this)">Bestsellers &amp; Bundles</button>
    <button class="nav-item" onclick="switchView('promos', this)">Discount Campaigns</button>
    <div class="sidebar-footer">
      Store: GlowStyle K-Beauty<br>
      Department: E-Commerce &amp; Merchandising<br>
      Tracked Sessions: 6,000
    </div>
  </nav>

  <main class="main">
    <div class="topbar">
      <div>
        <h1 id="pageTitle">Store Overview &amp; User Behavior</h1>
        <div class="topbar-sub">Monitor shopper engagement, best-selling skincare/makeup, cross-sell combos, and promo profitability</div>
      </div>
      <button class="ai-toggle-btn" onclick="toggleAssistant(true)">
        <span class="ai-dot"></span> AI Assistant
      </button>
    </div>

    <div class="content">
      <!-- OVERVIEW -->
      <section id="view-overview" class="section-view active">
        <div class="kpi-grid" id="kpiGrid"></div>
        <div class="panel-grid">
          <div class="card">
            <h2>Conversion Rate by Traffic Channel</h2>
            <div id="channelBars"></div>
          </div>
          <div class="card">
            <h2>Top 5 Best-Selling Products (Net Revenue)</h2>
            <div id="topProductBars"></div>
          </div>
        </div>
        <div class="card">
          <h2>Top Recommended Product Bundles (Push Together)</h2>
          <table id="bundleTableOverview"></table>
        </div>
      </section>

      <!-- BESTSELLERS & BUNDLES -->
      <section id="view-bestsellers" class="section-view">
        <div class="card">
          <h2>Best-Selling Beauty Catalog</h2>
          <table id="bestsellerTable"></table>
        </div>
        <div class="card">
          <h2>Cross-Sell Product Pairings (Frequently Bought Together)</h2>
          <table id="bundleTableFull"></table>
        </div>
      </section>

      <!-- DISCOUNT CAMPAIGNS -->
      <section id="view-promos" class="section-view">
        <div class="card">
          <h2>Discount Tier Performance (Conversion vs. Net Profit)</h2>
          <table id="discountTable"></table>
        </div>
      </section>
    </div>
  </main>

  <button id="fabAi" class="fab-ai" onclick="toggleAssistant(true)">
    <span class="ai-dot"></span> AI Assistant
  </button>

  <!-- Integrated AI Assistant Side Drawer -->
  <aside id="aiDrawer" class="ai-drawer">
    <div class="ai-header">
      <h2>GlowStyle Assistant</h2>
      <div class="ai-hdr-actions">
        <button class="ai-hdr-btn" onclick="resetChat()">New Chat</button>
        <button class="ai-close" onclick="toggleAssistant(false)" title="Close">&times;</button>
      </div>
    </div>

    <div class="ai-body">
      <div class="ai-chat-col">
        <button id="previewPill" class="preview-pill" onclick="togglePreview(true)">
          <span class="pill-dot"></span>
          <span><strong>Report Preview</strong></span>
        </button>

        <div id="messages">
          <div class="msg bot"><p>Hi there! Welcome back to GlowStyle. How can I help with your store insights, product bundles, or promo planning today?</p></div>
        </div>

        <form id="chatForm">
          <input id="input" type="text" placeholder="Ask about bestsellers, bundles, or promo strategy..." autocomplete="off" required />
          <button class="send" id="sendBtn" type="submit">Send</button>
        </form>
      </div>

      <div id="previewPane" class="preview-pane">
        <div class="pv-head">
          <strong>File Preview</strong>
          <button class="ai-close" style="color:#7c6876;" onclick="togglePreview(false)">&times;</button>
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
  </aside>

<script>
  const DATA = __PORTAL_JSON__;

  function renderPortal() {
    const k = DATA.kpis;
    document.getElementById("kpiGrid").innerHTML = `
      <div class="kpi-card"><div class="kpi-label">Total Net Revenue</div><div class="kpi-value accent">$${k.total_net_revenue_usd.toLocaleString()}</div><div class="kpi-note">Net profit: $${k.total_net_profit_usd.toLocaleString()}</div></div>
      <div class="kpi-card"><div class="kpi-label">Conversion Rate</div><div class="kpi-value">${k.conversion_rate_pct}%</div><div class="kpi-note">${k.total_orders.toLocaleString()} / ${k.total_sessions.toLocaleString()} sessions</div></div>
      <div class="kpi-card"><div class="kpi-label">Avg. Session Engagement</div><div class="kpi-value">${k.avg_session_minutes} min</div><div class="kpi-note">${k.avg_pages_viewed} pages · ${k.avg_cart_items} cart items</div></div>
      <div class="kpi-card"><div class="kpi-label">Optimal Discount Tier</div><div class="kpi-value accent">${DATA.discounts.optimal_profit_discount_pct}% OFF</div><div class="kpi-note">Best profit: $${DATA.discounts.optimal_profit_per_session_usd.toFixed(2)} / session</div></div>
    `;

    document.getElementById("channelBars").innerHTML = k.channel_performance.map(c => `
      <div class="bar-row">
        <div class="bar-meta"><strong>${c.Channel}</strong><span>${c.conversion_rate_pct}% conv · $${c.net_revenue_usd.toLocaleString()}</span></div>
        <div class="bar-track"><div class="bar-fill" style="width:${c.conversion_rate_pct}%"></div></div>
      </div>
    `).join("");

    const maxRev = Math.max(...DATA.top_products.slice(0, 5).map(p => p.net_revenue_usd));
    document.getElementById("topProductBars").innerHTML = DATA.top_products.slice(0, 5).map(p => `
      <div class="bar-row">
        <div class="bar-meta"><strong>${p.ProductName}</strong><span>$${p.net_revenue_usd.toLocaleString()} (${p.orders} orders)</span></div>
        <div class="bar-track"><div class="bar-fill soft" style="width:${(p.net_revenue_usd / maxRev * 100).toFixed(1)}%"></div></div>
      </div>
    `).join("");

    document.getElementById("bestsellerTable").innerHTML =
      "<thead><tr><th>Product</th><th>Category</th><th>Unit Price</th><th>Orders</th><th>Conversion</th><th>Net Revenue</th><th>Action</th></tr></thead><tbody>" +
      DATA.top_products.map(p => `
        <tr>
          <td><strong>${p.ProductName}</strong></td>
          <td><span class="tag">${p.Category}</span></td>
          <td>$${p.UnitPriceUSD.toFixed(2)}</td>
          <td>${p.orders}</td>
          <td>${p.conversion_rate_pct}%</td>
          <td><strong>$${p.net_revenue_usd.toLocaleString()}</strong></td>
          <td><button class="tbl-btn" onclick="askPromoAdvice('${p.ProductName}')">Plan Promo</button></td>
        </tr>
      `).join("") + "</tbody>";

    const bundleRows =
      "<thead><tr><th>Primary Product</th><th>Push Together With</th><th>Co-Purchases</th><th>Avg Bundle Revenue</th><th>Action</th></tr></thead><tbody>" +
      DATA.bundles.map(b => `
        <tr>
          <td><strong>${b.ProductName}</strong></td>
          <td>${b.PairedProduct}</td>
          <td><strong>${b.co_purchase_orders}</strong></td>
          <td>$${b.avg_order_revenue_usd.toFixed(2)}</td>
          <td><button class="tbl-btn" onclick="askBundlePitch('${b.ProductName}', '${b.PairedProduct}')">Campaign Idea</button></td>
        </tr>
      `).join("") + "</tbody>";
    document.getElementById("bundleTableOverview").innerHTML = bundleRows;
    document.getElementById("bundleTableFull").innerHTML = bundleRows;

    const optDisc = DATA.discounts.optimal_profit_discount_pct;
    document.getElementById("discountTable").innerHTML =
      "<thead><tr><th>Discount Tier</th><th>Sessions</th><th>Conversion Rate</th><th>Revenue / Session</th><th>Net Profit / Session</th><th>Recommendation</th></tr></thead><tbody>" +
      DATA.discounts.discount_tiers.map(t => `
        <tr>
          <td><strong>${t.DiscountPct}% OFF</strong></td>
          <td>${t.sessions.toLocaleString()}</td>
          <td>${t.conversion_rate_pct}%</td>
          <td>$${t.revenue_per_session_usd.toFixed(2)}</td>
          <td><strong>$${t.profit_per_session_usd.toFixed(2)}</strong></td>
          <td>${t.DiscountPct === optDisc ? '<span class="tag best">Optimal Profit</span>' : '<span class="tag">Benchmark</span>'}</td>
        </tr>
      `).join("") + "</tbody>";
  }

  function switchView(viewId, btn) {
    document.querySelectorAll(".section-view").forEach(el => el.classList.remove("active"));
    document.getElementById("view-" + viewId).classList.add("active");
    document.querySelectorAll(".nav-item").forEach(el => el.classList.remove("active"));
    btn.classList.add("active");
    const titles = {
      overview: "Store Overview & User Behavior",
      bestsellers: "Best-Selling Catalog & Cross-Sell Bundles",
      promos: "Discount Campaign Profitability",
    };
    document.getElementById("pageTitle").textContent = titles[viewId];
  }

  /* Integrated AI Assistant Logic */
  const aiDrawer = document.getElementById("aiDrawer");
  const fabAi = document.getElementById("fabAi");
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

  function toggleAssistant(open) {
    aiDrawer.classList.toggle("open", open);
    fabAi.classList.toggle("hidden", open);
    if (open) setTimeout(() => input.focus(), 200);
  }

  function askPromoAdvice(product) {
    toggleAssistant(true);
    submitText(`Compare expected conversion and net profit for ${product} at 0%, 10%, and 20% discount for an average Mobile App shopper, and recommend which promo to run.`);
  }

  function askBundlePitch(p1, p2) {
    toggleAssistant(true);
    submitText(`We want to push ${p1} together with ${p2}. Check our bundle & discount data and recommend a concise promo offer.`);
  }

  function escapeHtml(str) { return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function stripMarkdown(text) {
    return text.replace(/\*\*(.*?)\*\*/g, "$1").replace(/\*(.*?)\*/g, "$1").replace(/^\s*[\*\-]\s+/gm, "- ").replace(/^#+\s*/gm, "").trim();
  }
  function renderCleanHtml(text) {
    const lines = text.split(/\r?\n/);
    let html = "", inUl = false, inOl = false;
    const closeLists = () => { if (inUl) { html += "</ul>"; inUl = false; } if (inOl) { html += "</ol>"; inOl = false; } };
    const fmt = (s) => escapeHtml(s).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/\*(.+?)\*/g, "<em>$1</em>");
    for (const raw of lines) {
      const line = raw.trim();
      if (!line) { closeLists(); continue; }
      const ul = line.match(/^[\*\-•]\s+(.*)$/);
      const ol = line.match(/^\d+\.\s+(.*)$/);
      if (ul) { if (inOl) { html += "</ol>"; inOl = false; } if (!inUl) { html += "<ul>"; inUl = true; } html += "<li>" + fmt(ul[1]) + "</li>"; }
      else if (ol) { if (inUl) { html += "</ul>"; inUl = false; } if (!inOl) { html += "<ol>"; inOl = true; } html += "<li>" + fmt(ol[1]) + "</li>"; }
      else { closeLists(); html += "<p>" + fmt(line.replace(/^#+\s*/, "")) + "</p>"; }
    }
    closeLists();
    return html || "<p></p>";
  }

  function getPreviewContent() {
    const dateStr = new Date().toLocaleString();
    if (previewMode === "latest") {
      return {
        filenameBase: "glowstyle_merchandising_report",
        html: `<h3>GlowStyle Merchandising Brief</h3><div class="doc-meta">Generated: ${escapeHtml(dateStr)}</div>${renderCleanHtml(latestRawReply)}`,
        plain: `GlowStyle Merchandising Brief\nGenerated: ${dateStr}\n\n${stripMarkdown(latestRawReply)}\n`,
      };
    }
    const htmlBlocks = transcript.map((m) => `<div class="doc-role">${escapeHtml(m.role)}</div>${m.role === "Manager" ? `<p>${escapeHtml(m.raw)}</p>` : renderCleanHtml(m.raw)}`).join('<hr class="doc-divider">');
    const plainBlocks = transcript.map((m) => `${m.role}:\n${stripMarkdown(m.raw)}`).join("\n\n---\n\n");
    return {
      filenameBase: "glowstyle_conversation_summary",
      html: `<h3>GlowStyle Manager Conversation Summary</h3><div class="doc-meta">Generated: ${escapeHtml(dateStr)}</div>${htmlBlocks}`,
      plain: `GlowStyle Manager Conversation Summary\nGenerated: ${dateStr}\n\n${plainBlocks}\n`,
    };
  }

  function updatePreview() {
    if (!latestRawReply) return;
    docSheet.innerHTML = getPreviewContent().html;
    if (!previewPane.classList.contains("open")) previewPill.classList.add("visible");
  }

  function togglePreview(open) {
    if (open) { updatePreview(); previewPane.classList.add("open"); aiDrawer.classList.add("preview-expanded"); previewPill.classList.remove("visible"); }
    else { previewPane.classList.remove("open"); aiDrawer.classList.remove("preview-expanded"); if (latestRawReply) previewPill.classList.add("visible"); }
  }

  function setPreviewMode(mode) {
    previewMode = mode;
    tabLatest.classList.toggle("active", mode === "latest");
    tabFull.classList.toggle("active", mode === "full");
    updatePreview();
  }

  function triggerDownload(filename, content, mimeType) {
    const blob = new Blob([content], {type: mimeType});
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click(); a.remove();
    URL.revokeObjectURL(url);
  }

  function downloadDoc() {
    const c = getPreviewContent();
    const docHtml = `<html><head><meta charset="utf-8"><style>body{font-family:Arial,sans-serif;line-height:1.55;color:#111;}h3{color:#2d1e2f;border-bottom:1px solid #ccc;padding-bottom:6px;}.doc-meta{font-size:11px;color:#666;margin-bottom:12px;}</style></head><body>${c.html}</body></html>`;
    triggerDownload(c.filenameBase + ".doc", docHtml, "application/msword;charset=utf-8");
  }

  function downloadTxt() {
    const c = getPreviewContent();
    triggerDownload(c.filenameBase + ".txt", c.plain, "text/plain;charset=utf-8");
  }

  async function copyReport() {
    await navigator.clipboard.writeText(getPreviewContent().plain);
    copyBtn.textContent = "Copied!";
    setTimeout(() => { copyBtn.textContent = "Copy"; }, 1400);
  }

  function addUserMessage(text) {
    transcript.push({role: "Manager", raw: text});
    const div = document.createElement("div");
    div.className = "msg user"; div.textContent = text;
    messages.appendChild(div); messages.scrollTop = messages.scrollHeight;
  }

  function addBotMessage(text, isThinking = false) {
    const div = document.createElement("div");
    div.className = "msg bot" + (isThinking ? " thinking" : "");
    if (isThinking) { div.textContent = text; }
    else {
      latestRawReply = text;
      transcript.push({role: "Assistant", raw: text});
      div.innerHTML = renderCleanHtml(text);
      updatePreview();
    }
    messages.appendChild(div); messages.scrollTop = messages.scrollHeight;
    return div;
  }

  async function submitText(text) {
    if (sendBtn.disabled) return;
    addUserMessage(text);
    input.value = ""; sendBtn.disabled = true;
    let secs = 0;
    const waitBubble = addBotMessage("Analyzing store data... (0s)", true);
    const timer = setInterval(() => { secs += 1; waitBubble.textContent = `Analyzing store data... (${secs}s)`; }, 1000);
    try {
      const res = await fetch("/chat", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({message: text}) });
      const data = await res.json();
      clearInterval(timer); waitBubble.remove();
      addBotMessage(data.reply || ("Error: " + data.error));
    } catch (err) {
      clearInterval(timer); waitBubble.remove();
      addBotMessage("Connection error: " + err);
    } finally { sendBtn.disabled = false; input.focus(); }
  }

  async function resetChat() {
    await fetch("/reset", {method: "POST"});
    transcript.length = 0; latestRawReply = "";
    togglePreview(false); previewPill.classList.remove("visible");
    messages.innerHTML = '<div class="msg bot"><p>Hi again! Fresh session started — what store insights or promo ideas should we explore?</p></div>';
  }

  form.addEventListener("submit", (e) => { e.preventDefault(); if (input.value.trim()) submitText(input.value.trim()); });
  renderPortal();
</script>
</body>
</html>"""

PORTAL_HTML = HTML_PAGE.replace("__PORTAL_JSON__", json.dumps(get_portal_data()))

class GlowStyleHandler(BaseHTTPRequestHandler):
    """Serve the GlowStyle Management Portal and integrated AI Assistant API."""

    def do_GET(self):
        if self.path not in ("/", "/index.html"):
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
    print(f"GlowStyle Beauty Commerce Portal running at http://{HOST}:{PORT}", flush=True)
    server.serve_forever()
