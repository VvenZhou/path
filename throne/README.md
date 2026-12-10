# Throne routing profile — China Blocked

A routing profile for [Throne](https://github.com/throneproj/Throne) (1.4.x+), based on the
official **Proxy China Blocked** ready-made profile from
[throneproj/routeprofiles](https://github.com/throneproj/routeprofiles) (branch `profile`),
plus pinned direct bypasses for **NetEase UU Remote** and **RustDesk**.

`Everything else goes to` = **Direct**. Rules are checked top to bottom, first match wins:

| # | Rule | Matches | Outbound |
|---|------|---------|----------|
| 1 | Route DNS | DNS queries | Throne DNS (hijack; kept from the official profile) |
| 2 | UU Remote domains | `uuyc.163.com`, `nie.163.com` (API `api.nrd.nie.163.com`, signaling `sig-*.nie.163.com`), `uuyc.res.netease.com` | Direct |
| 3 | UU Remote apps | `uuyc`, `uuyc_server` (Linux) | Direct (TUN mode) |
| 4 | RustDesk domains | `rustdesk.com` + subdomains (rendezvous, `api.rustdesk.com`, downloads) | Direct |
| 5 | RustDesk apps | `rustdesk` | Direct (TUN mode) |
| 6 | China-blocked sites | `geosite-gfw`, `geosite-greatfire` (mainland-China block lists) | Proxy |
| — | Everything else | — | Direct |

## Import

**Remote profile (recommended — auto-updates from this repo):**
`Settings` → `Routing Settings` → `Routing` → `New` → `Remote profile`, URL:

```text
https://raw.githubusercontent.com/VvenZhou/path/main/throne/china-blocked.json
```

Enable scheduled refresh in `Routing Settings` → `Updates` → `Routing profiles auto update`.
Note: Throne downloads `raw.githubusercontent.com` URLs through its `Remote Rule-set Mirror`
(default jsDelivr), so edits pushed here can take a little while to show up in the client.

**One-click link** — copy the line below and press `Ctrl+V` in Throne's main window
(or click it where `throne://` is registered), then pick the profile in the `Routing` menu:

```text
throne://route/eyJraW5kIjoidGhyb25lLXJvdXRlLXByb2ZpbGUiLCJ2IjoxLCJuYW1lIjoiQ2hpbmEgQmxvY2tlZCIsImRlZmF1bHRfb3V0Ym91bmQiOiJkaXJlY3QiLCJydWxlcyI6W3sidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6ImhpamFjay1kbnMiLCJuYW1lIjoiUm91dGUgRE5TIiwicHJvdG9jb2wiOiJkbnMifSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJVVSBSZW1vdGUgZG9tYWlucyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsImRvbWFpbl9zdWZmaXgiOlsidXV5Yy4xNjMuY29tIiwibmllLjE2My5jb20iLCJ1dXljLnJlcy5uZXRlYXNlLmNvbSJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJVVSBSZW1vdGUgYXBwcyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsInByb2Nlc3NfbmFtZSI6WyJ1dXljIiwidXV5Y19zZXJ2ZXIiXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiUnVzdERlc2sgZG9tYWlucyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsImRvbWFpbl9zdWZmaXgiOlsicnVzdGRlc2suY29tIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IlJ1c3REZXNrIGFwcHMgZGlyZWN0Iiwib3V0Ym91bmQiOiJkaXJlY3QiLCJwcm9jZXNzX25hbWUiOlsicnVzdGRlc2siXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ2hpbmEtYmxvY2tlZCBzaXRlcyB2aWEgcHJveHkiLCJvdXRib3VuZCI6InByb3h5IiwicnVsZV9zZXQiOlsiZ2Vvc2l0ZS1nZnciLCJnZW9zaXRlLWdyZWF0ZmlyZSJdfV19
```

**Manual:** paste the content of `china-blocked.json` into `Routing` → `Import` (`Ctrl+V` on
the `Routing` tab of `Routing Settings`).

## Verify

`Routing` → `Route lookup` (no connection needed):
`uuyc.163.com` → direct, `rustdesk.com` → direct, `youtube.com` → proxy, `baidu.com` → direct.

## Notes

- Process rules (3, 5) only match traffic that reaches Throne, i.e. **TUN mode**; domain rules
  (2, 4) work in both modes. Process names match case-sensitively and were taken from this
  machine's Throne connection stats: UU Remote runs as `uuyc` / `uuyc_server` (the `uuyc`
  package, supervised by `uuyc.service`), RustDesk as `rustdesk`. On Windows the names differ
  (UU Remote: `GameViewer.exe` etc.; RustDesk: `RustDesk.exe`) — add those if you reuse this
  profile there.
- **Cloudflare**: routed direct via `geoip-cloudflare` + `geosite-cloudflare`, so cfnb-next's
  Cloudflare IP tests (and any other Cloudflare traffic) bypass the proxy — including the `curl`
  subprocess it spawns for bandwidth tests. In the China Blocked profile Cloudflare IPs are
  already direct by default; this rule makes it explicit and keeps it working under other profiles.
- **Custom lists** (`custom/direct.list`, `custom/proxy.list`): inlined into rules 6–7
  ("Custom direct" / "Custom proxy") by `throne/sync-custom-rules.py`. Throne can't reference the
  `.list` files directly — sing-box remote rule-sets need `.srs`/`.json`, not Clash classical text —
  so the domains are copied into the profile. To update: edit the `.list` files on GitHub, run
  `python3 throne/sync-custom-rules.py`, commit, push, then refresh the profile in Throne. The
  custom rules sit above Cloudflare (mirroring Mihomo's L2 > L3), so your custom domains win.
- UU Remote and RustDesk are P2P-first: after NAT traversal the media stream goes peer-to-peer,
  which is **direct by default** in this profile anyway; the domain rules cover the
  signaling/relay phase. RustDesk ports, if you ever want port-based rules: TCP 21115–21119,
  UDP 21116.
- Self-hosted RustDesk? Add your server's IP or domain to rule 4 — public domains don't cover it.
- `geosite-gfw` / `geosite-greatfire` download when the profile starts; if GitHub is slow or
  blocked, change `Routing Settings` → `Updates` → `Remote Rule-set Mirror`.
- UU domains come from the open-source `uulink` project (reverse-engineered official client);
  on Linux the client is the `uuyc` package (processes `uuyc`, `uuyc_server`).