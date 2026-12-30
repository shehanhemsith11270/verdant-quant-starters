# VerdantQuant Starter Kits: Python, TypeScript, n8n & MCP AI-Agent Templates

[![Apify Store](https://img.shields.io/badge/Apify_Store-VerdantQuant_API_%2B_MCP-059669?style=for-the-badge)](https://apify.com/shehan_hemsith/verdant-quant)
[![Protocol](https://img.shields.io/badge/MCP-Streamable_HTTP-0F172A?style=for-the-badge)](https://apify.com/shehan_hemsith/verdant-quant)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](./LICENSE)
[![shehanhemsith11270/verdant-quant-starters MCP server](https://glama.ai/mcp/servers/shehanhemsith11270/verdant-quant-starters/badges/score.svg)](https://glama.ai/mcp/servers/shehanhemsith11270/verdant-quant-starters)

Official open-source starter templates for **[VerdantQuant: Market Regime & ATR Risk API + MCP](https://apify.com/shehan_hemsith/verdant-quant)** — a stateless, asset-agnostic quantitative market intelligence engine for **Crypto, Stocks, Forex, Gold (`XAUUSD`), and Indices**.

> **Try it live on Apify Store:** [https://apify.com/shehan_hemsith/verdant-quant](https://apify.com/shehan_hemsith/verdant-quant)

---

## What Problems Do These Starters Solve?

1. **Trend Bots Bleeding in Choppy Markets:** Filter out sideways `CHOP` and violent `HIGH_STRESS` volatility regimes before placing automated entries (`POST /v1/regime-diagnose`).
2. **Look-Ahead Leakage in ML Trading Models:** Transform raw OHLCV bars into **32 strictly causal, scale-free stationary features** ready for LightGBM, XGBoost, or PyTorch (`POST /v1/features-stationarize`).
3. **Over-Leveraging on Tight Stops:** Compute deterministic Wilder ATR-14 Stop-Loss & Take-Profit brackets capped simultaneously by **1% equity risk** and **portfolio slot leverage caps** (`POST /v1/risk-bracket`).
4. **Getting Whipsawed by CPI & FOMC Releases:** Automatically pause entries inside `±30 minute` US BLS CPI and Federal Reserve FOMC shock windows (`GET /v1/macro-blackout`).
5. **AI Agents Hallucinating Math:** Give Claude, Cursor, Windsurf, or LangGraph exact quantitative tools via **Model Context Protocol (`/mcp`)**.

---

## Included Starter Templates

| Folder | Stack | What It Does |
|---|---|---|
| [`python/`](./python/regime_and_atr_risk_bot_filter.py) | Python 3.10+ (`httpx`) | Pre-trade CPI/FOMC blackout check, market regime filter, 32-feature ML extraction, and ATR Stop-Loss / Take-Profit position sizer. |
| [`typescript/`](./typescript/quant_regime_client.ts) | Node.js 20+ / TypeScript (zero deps) | Strongly-typed `fetch` client for fintech web apps, TradingView webhook receivers, and Next.js dashboards. |
| [`n8n/`](./n8n/verdant_quant_hourly_regime_workflow.json) | n8n Workflow JSON | Importable hourly automation: Checks CPI/FOMC blackout → Diagnoses market regime → Routes high-conviction trend alerts to Telegram/Slack. |
| [`mcp/`](./mcp/claude_cursor_mcp_config.json) | Claude Desktop / Cursor / Windsurf | 10-second remote HTTP MCP server config giving your AI assistant 5 deterministic quant & risk tools. |

---

## 60-Second Setup

1. Open **[VerdantQuant on Apify Store](https://apify.com/shehan_hemsith/verdant-quant)** and copy your Apify API Token from [Apify Settings → Integrations](https://console.apify.com/settings/integrations).
2. Set your environment variable:
   ```bash
   export APIFY_TOKEN="apify_api_YOUR_TOKEN"
   ```
   *(Windows PowerShell: `$env:APIFY_TOKEN="apify_api_YOUR_TOKEN"`)*
3. Run the Python starter:
   ```bash
   pip install httpx
   python python/regime_and_atr_risk_bot_filter.py
   ```
   Or run the TypeScript / Node.js starter:
   ```bash
   npx tsx typescript/quant_regime_client.ts
   ```

---

## License & Disclaimer

Released under the [MIT License](./LICENSE). These templates provide mathematical time-series and risk-sizing software integration examples and do not constitute financial or investment advice.
