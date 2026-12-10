# Throne routing profile — China Blocked

A routing profile for [Throne](https://github.com/throneproj/Throne) (1.4.x+).

**The idea:** everything goes **Direct** by default; only sites on the mainland-China block lists go through the **proxy**. Built on the official [Proxy China Blocked](https://github.com/throneproj/routeprofiles) profile, with direct bypasses added for UU Remote, RustDesk, Cloudflare, and your own custom lists.

Rules are checked **top to bottom, first match wins**:

| # | Rule | Matches | Goes to |
|---|------|---------|---------|
| 1 | Route DNS | DNS queries | Throne DNS |
| 2 | UU Remote domains | `uuyc.163.com`, `nie.163.com`, `uuyc.res.netease.com` | Direct |
| 3 | UU Remote apps | `uuyc`, `uuyc_server` | Direct (TUN only) |
| 4 | RustDesk domains | `rustdesk.com` + subdomains | Direct |
| 5 | RustDesk apps | `rustdesk` | Direct (TUN only) |
| 6 | Custom direct | your `custom/direct.list` | Direct |
| 7 | Custom proxy | your `custom/proxy.list` | Proxy |
| 8 | Cloudflare | Cloudflare IPs + domains | Direct |
| 9 | China-blocked sites | `geosite-gfw`, `geosite-greatfire` | Proxy |
| — | Everything else | — | **Direct** |

## Import

**Remote (recommended — auto-updates from this repo):**
`Settings` → `Routing Settings` → `Routing` → `New` → `Remote profile`, then:

```text
https://raw.githubusercontent.com/VvenZhou/path/main/throne/china-blocked.json
```

Turn on `Routing Settings` → `Updates` → `Routing profiles auto update` to keep it fresh.

**One-click:** copy the line below, press `Ctrl+V` in Throne's main window, then pick the profile under `Routing`:

```text
throne://route/eyJraW5kIjoidGhyb25lLXJvdXRlLXByb2ZpbGUiLCJ2IjoxLCJuYW1lIjoiQ2hpbmEgQmxvY2tlZCIsImRlZmF1bHRfb3V0Ym91bmQiOiJkaXJlY3QiLCJydWxlcyI6W3sidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6ImhpamFjay1kbnMiLCJuYW1lIjoiUm91dGUgRE5TIiwicHJvdG9jb2wiOiJkbnMifSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJVVSBSZW1vdGUgZG9tYWlucyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsImRvbWFpbl9zdWZmaXgiOlsidXV5Yy4xNjMuY29tIiwibmllLjE2My5jb20iLCJ1dXljLnJlcy5uZXRlYXNlLmNvbSJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJVVSBSZW1vdGUgYXBwcyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsInByb2Nlc3NfbmFtZSI6WyJ1dXljIiwidXV5Y19zZXJ2ZXIiXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiUnVzdERlc2sgZG9tYWlucyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsImRvbWFpbl9zdWZmaXgiOlsicnVzdGRlc2suY29tIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IlJ1c3REZXNrIGFwcHMgZGlyZWN0Iiwib3V0Ym91bmQiOiJkaXJlY3QiLCJwcm9jZXNzX25hbWUiOlsicnVzdGRlc2siXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ3VzdG9tIGRpcmVjdCIsIm91dGJvdW5kIjoiZGlyZWN0IiwiZG9tYWluX3N1ZmZpeCI6WyJhc3VzZ28uY29tIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IkN1c3RvbSBwcm94eSIsIm91dGJvdW5kIjoicHJveHkiLCJkb21haW4iOlsieWFjZC5oYWlzaGFuLm1lIiwieWFjZC5tZXRhY3ViZXgub25lIiwiZC5tZXRhY3ViZXgub25lIiwibWV0YWN1YmV4LmdpdGh1Yi5pbyIsIm1ldGFjdWJleGQucGFnZXMuZGV2IiwiYm9hcmQuemFzaC5ydW4ucGxhY2UiLCJpcHY0LnBpbmcwLmNjIiwiaXB2Ni5waW5nMC5jYyIsImlwLXNjYW4uYWRzcG93ZXIubmV0Il0sImRvbWFpbl9zdWZmaXgiOlsic3VwZXJ0b3AuY28iLCJoay5jaGluYW1vYmlsZS5jb20iLCJtZXRhdHJhZGVyNC5jb20iLCJtZXRhdHJhZGVyNS5jb20iLCJkdWFuZ2tzLmNvbSIsImR1YW5ndnBzLmNvbSIsInRlYS5jb2RlcyIsInRpZ2Vyc2VjdXJpdGllcy5jb20iLCJpdGlnZXIuY29tIiwiaXRpZ2VyZ3Jvd3RoLmNvbSIsIml0aWdlcmdyb3d0aGEuY29tIiwiaXRpZ2VydXAuY29tIiwidGluYW1pbmQuY29tIiwiY29kZWl1bS5jb20iLCJpbW1lcnNpdmV0cmFuc2xhdGUuY29tIiwiYnJvd3NlcnNjYW4ubmV0IiwiZWRucy5pcC1hcGkuY29tIiwiZG5zbGVha3Rlc3QuY29tIiwiZG5zbGVhay5jb20iLCJkbnNjaGVjay50b29scyIsImFkZHIudG9vbHMiLCJleHByZXNzdnBuLmNvbSIsIm5vcmR2cG4uY29tIiwic3VyZnNoYXJrLmNvbSIsInN1cmZzaGFya2Rucy5jb20iLCJpcGxlYWsubmV0IiwiaXBjaGVjay5pbmciLCJwZXJmZWN0LXByaXZhY3kuY29tIiwiYnJvd3NlcmxlYWtzLmNvbSIsImJyb3dzZXJsZWFrcy5vcmciLCJicm93c2VybGVha3MubmV0IiwidnBudW5saW1pdGVkLmNvbSIsIndob2VyLm5ldCIsIndocnEubmV0IiwiYXN0cmlsbC5jb20iLCJhc3RyaWxsLm9yZyIsImRuc2xlYWsuYXNuMjQ3Lm5ldCIsInBpeGVsc2Nhbi5uZXQiLCJpcGFwaS5jbyIsInZ2ZW4udXMuY2kiLCJ2dmVuLjQyMTAyNDcueHl6IiwiZnNjbG91ZC5hcHAiXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ2xvdWRmbGFyZSBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsInJ1bGVfc2V0IjpbImdlb2lwLWNsb3VkZmxhcmUiLCJnZW9zaXRlLWNsb3VkZmxhcmUiXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ2hpbmEtYmxvY2tlZCBzaXRlcyB2aWEgcHJveHkiLCJvdXRib3VuZCI6InByb3h5IiwicnVsZV9zZXQiOlsiZ2Vvc2l0ZS1nZnciLCJnZW9zaXRlLWdyZWF0ZmlyZSJdfV19
```

**Manual:** paste the contents of `china-blocked.json` into `Routing` → `Import`.

## Verify

`Routing` → `Route lookup` (works without a connection):

| Domain | Expected |
|--------|----------|
| `youtube.com` | Proxy |
| `baidu.com` | Direct |
| `asusgo.com` | Direct (custom) |
| `supertop.co` | Proxy (custom) |
| `rustdesk.com` | Direct |

## Notes

**Routing basics**
- First match wins; anything unmatched goes Direct.
- Domain rules work in every mode. The two *app* rules (3 and 5) only apply in **TUN mode** — the only mode where Throne can see the process.

**Your custom lists**
- `custom/direct.list` → rule 6 (Direct); `custom/proxy.list` → rule 7 (Proxy).
- Throne can't read `.list` files directly, so `sync-custom-rules.py` copies them into the profile.
- After editing a list on GitHub: run `python3 throne/sync-custom-rules.py`, commit, push, then refresh the profile in Throne.

**Process names** (case-sensitive)
- Linux: `uuyc` / `uuyc_server` (UU Remote) and `rustdesk` (RustDesk) — taken from this machine's connection stats.
- Windows uses different names (`GameViewer.exe`, `RustDesk.exe`); add them if you reuse the profile there.

**Cloudflare** (rule 8)
- Kept Direct so tools like cfnb-next measure the real direct path. Cloudflare is already Direct in this profile — the rule just makes it explicit and keeps it working if you switch profiles.

**Good to know**
- UU Remote & RustDesk stream peer-to-peer, so the media is Direct anyway; the domain rules only cover login/signaling.
- Self-hosted RustDesk? Add your server's domain or IP to rule 4.
- Throne may fetch profiles and rule-sets through a mirror (jsDelivr by default), so fresh edits can lag. If GitHub is slow or blocked, change `Routing Settings` → `Updates` → `Remote Rule-set Mirror`.
- UU domains come from the open-source `uulink` project.