# Track Q — UPX-inverse filter — RESEARCH-ONLY (v39.1 AE4), NOT enqueued

Status: **RESEARCH-ONLY / WAITING_FOR_DATA.** No counted cell, no executor scenario, no accrual.

- Survivor family: F3 (UPX h1 k=24 return inverse filter on V10-017853); best survivor record
  `F3-V10-017853-k24` (filt n=103, PF 3.6768 vs base 1.454; all frozen gate legs passed; BH
  rejected within the 48 declared tests) — see `data/battery/v39_ae4_mine.json`.
- NOT enqueued because the forward FEATURE is unavailable: UPX is built from EURUSD, GBPUSD,
  USDCAD, USDCHF h1 (+ USDJPY) and the device collector does not fetch EURUSD/GBPUSD/USDCAD/USDCHF
  (universe: metals + 5 crosses + 18 cryptos). Enqueuing would create a permanently-starved cell.
- Path to enqueue (owner-visible proposal, NO action taken): extend the collector universe with the
  4 majors (Yahoo h1 daily chunks), backfill warmup context, re-verify feature coverage, THEN a
  pre-reg + enqueue patch. Requires an owner word (AUTHORIZE NEW HYPOTHESIS or equivalent).
- UPX proxy disclosure carries over verbatim from the prereg: synthetic USD-strength proxy
  (DXY weights renormalized, SEK dropped), NOT the official ICE index (Yahoo 400-blocks DX-Y.NYB
  from this host; Stooq JS-walled — both observed verbatim 2026-12-18).
