/**
 * VerdantQuant TypeScript / Node.js 20+ Starter Client (Zero External Dependencies)
 * Store & Docs: https://apify.com/shehan_hemsith/verdant-quant
 *
 * Run:
 *   export APIFY_TOKEN="apify_api_YOUR_TOKEN"
 *   npx tsx typescript/quant_regime_client.ts
 */

const STANDBY_URL = "https://shehan-hemsith--verdant-quant.apify.actor";

export interface OHLCVBar {
  timestamp: number | string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
}

async function runQuickstart() {
  const token = process.env.APIFY_TOKEN?.trim();
  if (!token) {
    console.error("Set APIFY_TOKEN first -> https://apify.com/shehan_hemsith/verdant-quant");
    process.exit(1);
  }

  const headers = {
    Authorization: `Bearer ${token}`,
    "Content-Type": "application/json",
  };

  const sampleRes = await fetch(`${STANDBY_URL}/v1/sample-candles?bars=120`, { headers });
  const { candles } = (await sampleRes.json()) as { candles: OHLCVBar[] };

  const regRes = await fetch(`${STANDBY_URL}/v1/regime-diagnose`, {
    method: "POST",
    headers,
    body: JSON.stringify({ symbol: "BTCUSD", interval: "1h", candles }),
  });
  const regime = await regRes.json();
  console.log("Regime Diagnosis:", regime.regime, "|", regime.summary);
}

runQuickstart();
