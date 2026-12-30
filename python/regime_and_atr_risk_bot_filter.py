"""VerdantQuant Python Starter: Pre-Trade Macro Blackout, Regime & ATR Risk Filter.

API Docs & Store Page: https://apify.com/shehan_hemsith/verdant-quant
Works with OHLCV candles from ANY exchange or broker (Crypto, Stocks, Forex, Gold, Indices).

Usage:
    pip install httpx
    export APIFY_TOKEN="apify_api_YOUR_TOKEN"
    python python/regime_and_atr_risk_bot_filter.py
"""

from __future__ import annotations

import os
import sys

import httpx

STANDBY_BASE_URL = "https://shehan-hemsith--verdant-quant.apify.actor"


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN first. Get a free token at: https://apify.com/shehan_hemsith/verdant-quant")
        sys.exit(1)

    headers = {"Authorization": f"Bearer {token}"}

    with httpx.Client(base_url=STANDBY_BASE_URL, headers=headers, timeout=20.0) as client:
        # 1. Check US CPI / Federal Reserve FOMC ±30m shock blackout
        macro = client.get("/v1/macro-blackout").raise_for_status().json()
        print(f"[1/4] Macro Check  : {macro['recommended_action']}")
        if macro["in_blackout_window"]:
            print("      -> Inside CPI/FOMC volatility blackout; skipping new entries.")
            return

        # 2. Load your own OHLCV candles (using /v1/sample-candles here for a zero-setup demo)
        candles = client.get("/v1/sample-candles?bars=150").raise_for_status().json()["candles"]

        # 3. Diagnose Market Regime (TRENDING vs CHOP vs HIGH_STRESS)
        regime = (
            client.post(
                "/v1/regime-diagnose",
                json={"symbol": "XAUUSD", "interval": "1h", "candles": candles},
            )
            .raise_for_status()
            .json()
        )
        print(f"[2/4] Regime       : {regime['regime']} ({regime['trend_direction']})")
        print(f"      Summary      : {regime['summary']}")
        print(f"      Playbook     : {regime['recommended_playbook']}")

        # 4. Compute 32 zero-leakage stationary features for ML / rules
        feats = (
            client.post(
                "/v1/features-stationarize",
                json={"symbol": "XAUUSD", "interval": "1h", "candles": candles},
            )
            .raise_for_status()
            .json()
        )
        print(f"[3/4] ML Features  : Extracted {feats['feature_count']} causal stationary features.")

        # 5. Calculate deterministic 1% risk / 0.5x slot-capped ATR Stop-Loss & Take-Profit
        size_mult = 0.5 if regime["regime"] == "HIGH_STRESS" else 1.0
        side = "SHORT" if regime["trend_direction"] == "BEARISH" else "LONG"
        bracket = (
            client.post(
                "/v1/risk-bracket",
                json={
                    "symbol": "XAUUSD",
                    "side": side,
                    "account_equity": 5000.0,
                    "candles": candles,
                    "risk_per_trade_pct": 1.0,
                    "size_multiplier": size_mult,
                },
            )
            .raise_for_status()
            .json()
        )
        print(
            f"[4/4] Risk Bracket : {bracket['side']} qty={bracket['position_qty']} @ {bracket['entry_price']} | "
            f"SL={bracket['sl_price']} | TP={bracket['tp_price']} | "
            f"Max Loss=${bracket['max_loss_quote']} ({bracket['capped_by']})"
        )


if __name__ == "__main__":
    main()
