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
| 3 | UU Remote apps | `GameViewer.exe`, `GameViewerServer.exe`, `GameViewerHealthd.exe` | Direct (TUN mode) |
| 4 | RustDesk domains | `rustdesk.com` + subdomains (rendezvous, `api.rustdesk.com`, downloads) | Direct |
| 5 | RustDesk apps | `rustdesk` (Linux) / `RustDesk.exe` (Windows) | Direct (TUN mode) |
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
throne://route/eyJraW5kIjoidGhyb25lLXJvdXRlLXByb2ZpbGUiLCJ2IjoxLCJuYW1lIjoiQ2hpbmEgQmxvY2tlZCIsImRlZmF1bHRfb3V0Ym91bmQiOiJkaXJlY3QiLCJydWxlcyI6W3sidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6ImhpamFjay1kbnMiLCJuYW1lIjoiUm91dGUgRE5TIiwicHJvdG9jb2wiOiJkbnMifSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJVVSBSZW1vdGUgZG9tYWlucyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsImRvbWFpbl9zdWZmaXgiOlsidXV5Yy4xNjMuY29tIiwibmllLjE2My5jb20iLCJ1dXljLnJlcy5uZXRlYXNlLmNvbSJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJVVSBSZW1vdGUgYXBwcyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsInByb2Nlc3NfbmFtZSI6WyJHYW1lVmlld2VyLmV4ZSIsIkdhbWVWaWV3ZXJTZXJ2ZXIuZXhlIiwiR2FtZVZpZXdlckhlYWx0aGQuZXhlIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IlJ1c3REZXNrIGRvbWFpbnMgZGlyZWN0Iiwib3V0Ym91bmQiOiJkaXJlY3QiLCJkb21haW5fc3VmZml4IjpbInJ1c3RkZXNrLmNvbSJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJSdXN0RGVzayBhcHBzIGRpcmVjdCIsIm91dGJvdW5kIjoiZGlyZWN0IiwicHJvY2Vzc19uYW1lIjpbInJ1c3RkZXNrIiwiUnVzdERlc2suZXhlIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IkNoaW5hLWJsb2NrZWQgc2l0ZXMgdmlhIHByb3h5Iiwib3V0Ym91bmQiOiJwcm94eSIsInJ1bGVfc2V0IjpbImdlb3NpdGUtZ2Z3IiwiZ2Vvc2l0ZS1ncmVhdGZpcmUiXX1dfQ
```

**Manual:** paste the content of `china-blocked.json` into `Routing` → `Import` (`Ctrl+V` on
the `Routing` tab of `Routing Settings`).

## Verify

`Routing` → `Route lookup` (no connection needed):
`uuyc.163.com` → direct, `rustdesk.com` → direct, `youtube.com` → proxy, `baidu.com` → direct.

## Notes

- Process rules (3, 5) only match traffic that reaches Throne, i.e. **TUN mode**; domain rules
  (2, 4) work in both modes. Process names match case-sensitively: the RustDesk client reports as
  `rustdesk` on Linux and `RustDesk.exe` on Windows — Throne's validator flags wrong-case entries,
  so this profile lists the correct spellings.
- UU Remote and RustDesk are P2P-first: after NAT traversal the media stream goes peer-to-peer,
  which is **direct by default** in this profile anyway; the domain rules cover the
  signaling/relay phase. RustDesk ports, if you ever want port-based rules: TCP 21115–21119,
  UDP 21116.
- Self-hosted RustDesk? Add your server's IP or domain to rule 4 — public domains don't cover it.
- `geosite-gfw` / `geosite-greatfire` download when the profile starts; if GitHub is slow or
  blocked, change `Routing Settings` → `Updates` → `Remote Rule-set Mirror`.
- UU domains come from the open-source `uulink` project (reverse-engineered official client);
  Windows processes still carry the legacy GameViewer names.