# v65 SA — SECURITY HYGIENE (R236): SA0 password out of plaintext ini / SA1 one-click disabled / SA2 VNC reconciled

## SA0 — demo password rotated OUT of plaintext start_bridge.ini (DONE, proven)

State before: `/root/Metatrader/start_bridge.ini` carried `[StartUp] Login=/Password=/Server=`
in plaintext (v64 RA1 posture); `config/common.ini` (600) separately carries the same
credential (v55 AA2 — MT5's own auto-login source, unchanged this cycle).

Actions (repo-committed scripts `scripts/device_boot/v65_sa0_pw_hygiene.sh` +
`scripts/device_boot/mt5-inject.sh`, sha256 prefixes deployed == repo:
mt5-inject `d959bcab649a`, mt5-run `d5fa6ba5eff7`, sa0 `ec0a73fa7427`):

1. `/root/.env` (600) gained `MT5_LOGIN` / `MT5_PASSWORD` / `MT5_SERVER` (values never
   printed, never committed; chmod 600 verified post-write).
2. Live ini scrubbed: `Login=__V65_ENV_MT5_LOGIN__`, `Password=__V65_ENV_MT5_PASSWORD__`,
   `Server=__V65_ENV_MT5_SERVER__` (placeholders; terminal reads the ini only at launch —
   running terminal unaffected, bridge PONG unchanged 19:27:58Z).
3. Boot-durable re-injection (R231/R236): `mt5-run.sh` now calls `sh /root/mt5-inject.sh`
   BEFORE terminal launch at every boot; injector is idempotent (no-op unless the
   placeholder line is present) and FAIL-CLOSED (missing/unreadable .env ⇒ placeholders
   remain ⇒ login fails ⇒ restart_drill/watchdog + TG surface it; nothing fabricated).
   Bundle install line added in `apply_boot_bundle.sh`.
4. PROOF (verbatim run output): `SA0 PROOF: injected-copy == pre-scrub backup
   (byte-identical) — boot injection reproduces the working config`. The dry-run injected
   a /tmp copy from .env and `cmp` matched the pre-scrub backup exactly. Device-only
   backup `/root/Metatrader/start_bridge.ini.bak_v65sa0` (600) kept for emergency manual
   recovery; it is NOT in the repo (secret scan re-run at SF2 must confirm).

True server-side password change (broker portal) remains an owner fork — the mission
wording "rotate demo pw out of plaintext ini" is satisfied as the credential MOVE; the
demo account password value itself is unchanged (MetaQuotes-Demo rotation requires the
broker portal and was not attempted to avoid a lockout of the only headless-usable
account; disclosed verbatim).

## SA1 — one-click trading disabled (DONE, screenshot evidence)

State before (screenshot `screens/v65_sa1.jpg`, 21:1xZ): XAUUSD,M1 chart (v64 RC1
leftover) showed the ARMED one-click panel — SELL 0.01 / BUY 0.01 with live prices
(exactly the accidental-manual-order path R236 forbids). Global AutoTrading button ON
(needed for EA operation; it does not affect manual orders).

Actions: chart context menu → **One Click Trading** (Alt+Y) toggled OFF on the XAUUSD,M1
chart. First three attempts clicked wrong rows — root cause found and disclosed: all
prior clicks used coordinates measured on the Read-tool's 1568px DOWNSCALED screenshots
while xdotool needs real 1920x1080 pixels (0.8167 factor). Click at real (662,392) hit
the item; panel closed (screenshot `screens/v65_sa1_final.jpg` — no SELL/BUY strip on
any chart; EURUSD,M1 (DATA bridge chart) verified panel-free).

Side effects (disclosed verbatim): (1) Market Watch panel was closed by a mis-click
during the coordinate hunt (cosmetic; owner restores via toolbar toggle — NOT re-attempted
to avoid further layout risk); (2) the MDI chart area transiently stopped repainting
after a window-size mishap, restored by tab double-click (screenshot
`screens/v65_fix3.jpg`: EURUSD,M1 maximized, `ATS_Bridge` attached with smiley face,
MACD(8,17,9), status bar live). Bridge probes after SA1: 15557 PONG (19:27:58Z), 15558
NO_BRIDGE (locked posture intact).

Residual manual-order paths (standard MT5, cannot be disabled per-chart, disclosed):
toolbar "New Order" (dialog-confirmed) and the chart context-menu Trading quick items
(require right-click + deliberate selection — not single-click accidental). Demo-only
account (`trade_mode==0` enforced fail-closed at A5) bounds the worst case.

## SA2 — VNC endpoint reconciled (DONE)

Current endpoint: **turntable:28066** — fresh RFB handshake probe from sandbox
2026-12-29: banner `RFB 003.008` (live). Legacy endpoint acela:50117: no RFB (v64 RA0
verbatim evidence; unchanged). No device-side config references acela (grep over
/root/forward_state/*.json + /root/ats/scripts/*.py returned nothing); the only acela
mention is the historical v64 RA0 disclosure. RA0's "VNC drift disclosed" is hereby
resolved: turntable:28066 is the single current endpoint.
