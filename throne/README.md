# Throne routing profile — China Blocked

A routing profile for [Throne](https://github.com/throneproj/Throne) (1.4.x+).

**The idea:** everything goes **Proxy** by default (**black-list mode**); only black-listed destinations — mainland China (geo rule sets), UU Remote, RustDesk, Cloudflare, and your own custom direct list — bypass to **Direct**. Evolved from the official [Proxy China Blocked](https://github.com/throneproj/routeprofiles) profile (white-list base: everything Direct, only the mainland-China block lists proxied), with the base flipped to black-list.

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
| 8 | Ads block | ad domains (`geosite-category-ads-all`) | Blocked |
| 9 | China-blocked sites | `geosite-gfw`, `geosite-greatfire` | Proxy |
| 10 | Cloudflare | Cloudflare IPs + domains | Direct |
| 11 | China direct | `geoip-cn`, `geosite-cn`, `geosite-geolocation-cn` | Direct |
| — | Everything else | — | **Proxy** |

## Import

**Remote (recommended — auto-updates from this repo):**
`Settings` → `Routing Settings` → `Routing` → `New` → `Remote profile`, then:

```text
https://raw.githubusercontent.com/VvenZhou/path/main/throne/china-blocked.json
```

Turn on `Routing Settings` → `Updates` → `Routing profiles auto update` to keep it fresh.

**One-click:** copy the line below, press `Ctrl+V` in Throne's main window, then pick the profile under `Routing`:

```text
throne://route/eyJraW5kIjoidGhyb25lLXJvdXRlLXByb2ZpbGUiLCJ2IjoxLCJuYW1lIjoiQ2hpbmEgQmxvY2tlZCIsImRlZmF1bHRfb3V0Ym91bmQiOiJwcm94eSIsInJ1bGVzIjpbeyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoiaGlqYWNrLWRucyIsIm5hbWUiOiJSb3V0ZSBETlMiLCJwcm90b2NvbCI6ImRucyJ9LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IlVVIFJlbW90ZSBkb21haW5zIGRpcmVjdCIsIm91dGJvdW5kIjoiZGlyZWN0IiwiZG9tYWluX3N1ZmZpeCI6WyJ1dXljLjE2My5jb20iLCJuaWUuMTYzLmNvbSIsInV1eWMucmVzLm5ldGVhc2UuY29tIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IlVVIFJlbW90ZSBhcHBzIGRpcmVjdCIsIm91dGJvdW5kIjoiZGlyZWN0IiwicHJvY2Vzc19uYW1lIjpbInV1eWMiLCJ1dXljX3NlcnZlciJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJSdXN0RGVzayBkb21haW5zIGRpcmVjdCIsIm91dGJvdW5kIjoiZGlyZWN0IiwiZG9tYWluX3N1ZmZpeCI6WyJydXN0ZGVzay5jb20iXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiUnVzdERlc2sgYXBwcyBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsInByb2Nlc3NfbmFtZSI6WyJydXN0ZGVzayJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyb3V0ZSIsIm5hbWUiOiJDdXN0b20gZGlyZWN0Iiwib3V0Ym91bmQiOiJkaXJlY3QiLCJkb21haW5fc3VmZml4IjpbImFzdXNnby5jb20iXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ3VzdG9tIHByb3h5Iiwib3V0Ym91bmQiOiJwcm94eSIsImRvbWFpbiI6WyJ5YWNkLmhhaXNoYW4ubWUiLCJ5YWNkLm1ldGFjdWJleC5vbmUiLCJkLm1ldGFjdWJleC5vbmUiLCJtZXRhY3ViZXguZ2l0aHViLmlvIiwibWV0YWN1YmV4ZC5wYWdlcy5kZXYiLCJib2FyZC56YXNoLnJ1bi5wbGFjZSIsImlwdjQucGluZzAuY2MiLCJpcHY2LnBpbmcwLmNjIiwiaXAtc2Nhbi5hZHNwb3dlci5uZXQiXSwiZG9tYWluX3N1ZmZpeCI6WyJzdXBlcnRvcC5jbyIsImhrLmNoaW5hbW9iaWxlLmNvbSIsIm1ldGF0cmFkZXI0LmNvbSIsIm1ldGF0cmFkZXI1LmNvbSIsImR1YW5na3MuY29tIiwiZHVhbmd2cHMuY29tIiwidGVhLmNvZGVzIiwidGlnZXJzZWN1cml0aWVzLmNvbSIsIml0aWdlci5jb20iLCJpdGlnZXJncm93dGguY29tIiwiaXRpZ2VyZ3Jvd3RoYS5jb20iLCJpdGlnZXJ1cC5jb20iLCJ0aW5hbWluZC5jb20iLCJjb2RlaXVtLmNvbSIsImltbWVyc2l2ZXRyYW5zbGF0ZS5jb20iLCJicm93c2Vyc2Nhbi5uZXQiLCJlZG5zLmlwLWFwaS5jb20iLCJkbnNsZWFrdGVzdC5jb20iLCJkbnNsZWFrLmNvbSIsImRuc2NoZWNrLnRvb2xzIiwiYWRkci50b29scyIsImV4cHJlc3N2cG4uY29tIiwibm9yZHZwbi5jb20iLCJzdXJmc2hhcmsuY29tIiwic3VyZnNoYXJrZG5zLmNvbSIsImlwbGVhay5uZXQiLCJpcGNoZWNrLmluZyIsInBlcmZlY3QtcHJpdmFjeS5jb20iLCJicm93c2VybGVha3MuY29tIiwiYnJvd3NlcmxlYWtzLm9yZyIsImJyb3dzZXJsZWFrcy5uZXQiLCJ2cG51bmxpbWl0ZWQuY29tIiwid2hvZXIubmV0Iiwid2hycS5uZXQiLCJhc3RyaWxsLmNvbSIsImFzdHJpbGwub3JnIiwiZG5zbGVhay5hc24yNDcubmV0IiwicGl4ZWxzY2FuLm5ldCIsImlwYXBpLmNvIiwidnZlbi51cy5jaSIsInZ2ZW4uNDIxMDI0Ny54eXoiLCJmc2Nsb3VkLmFwcCJdfSx7InR5cGUiOiJjdXN0b20iLCJhY3Rpb24iOiJyZWplY3QiLCJuYW1lIjoiQWRzIGJsb2NrIiwibm9fZHJvcCI6dHJ1ZSwicnVsZV9zZXQiOlsiZ2Vvc2l0ZS1jYXRlZ29yeS1hZHMtYWxsIl19LHsidHlwZSI6ImN1c3RvbSIsImFjdGlvbiI6InJvdXRlIiwibmFtZSI6IkNoaW5hLWJsb2NrZWQgc2l0ZXMgdmlhIHByb3h5Iiwib3V0Ym91bmQiOiJwcm94eSIsInJ1bGVfc2V0IjpbImdlb3NpdGUtZ2Z3IiwiZ2Vvc2l0ZS1ncmVhdGZpcmUiXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ2xvdWRmbGFyZSBkaXJlY3QiLCJvdXRib3VuZCI6ImRpcmVjdCIsInJ1bGVfc2V0IjpbImdlb2lwLWNsb3VkZmxhcmUiLCJnZW9zaXRlLWNsb3VkZmxhcmUiXX0seyJ0eXBlIjoiY3VzdG9tIiwiYWN0aW9uIjoicm91dGUiLCJuYW1lIjoiQ2hpbmEgZGlyZWN0Iiwib3V0Ym91bmQiOiJkaXJlY3QiLCJydWxlX3NldCI6WyJnZW9pcC1jbiIsImdlb3NpdGUtY24iLCJnZW9zaXRlLWdlb2xvY2F0aW9uLWNuIl19XX0
```

**Manual:** paste the contents of `china-blocked.json` into `Routing` → `Import`.

## Verify

`Routing` → `Route lookup` (works without a connection):

| Domain | Expected |
|--------|----------|
| `youtube.com` | Proxy |
| `baidu.com` | Direct (rule 11 — `geosite-cn`) |
| `doubleclick.net` | Blocked (ads) |
| `asusgo.com` | Direct (custom) |
| `supertop.co` | Proxy (custom) |
| `rustdesk.com` | Direct |

## Notes

**Routing basics**
- First match wins; anything unmatched goes Proxy (black-list base — `default_outbound` is `proxy`).
- The Direct rules (2–6, 10, 11) form the black-list. Rule 11 keeps mainland China — domains **and** IP space, via `geoip-cn` / `geosite-cn` / `geosite-geolocation-cn`, the same sets the official *Bypass China* profile uses — Direct; anything else that isn't listed goes through the proxy. It sits last so the GFW rule (9) still wins on any CN∩blocked overlap — blocked sites must go Proxy.
- Domain rules work in every mode. The two *app* rules (3 and 5) only apply in **TUN mode** — the only mode where Throne can see the process.

**Your custom lists**
- `custom/direct.list` → rule 6 (Direct); `custom/proxy.list` → rule 7 (Proxy).
- Throne can't read `.list` files directly, so `sync-custom-rules.py` copies them into the profile. The script re-inserts both rules just before "Cloudflare direct"; "China direct" stays the last rule, so custom entries keep precedence and the order is stable across syncs.
- After editing a list on GitHub: run `python3 throne/sync-custom-rules.py`, commit, push, then refresh the profile in Throne.

**Process names** (case-sensitive)
- Linux: `uuyc` / `uuyc_server` (UU Remote) and `rustdesk` (RustDesk) — taken from this machine's connection stats.
- Windows uses different names (`GameViewer.exe`, `RustDesk.exe`); add them if you reuse the profile there.

**Cloudflare** (rule 10)
- Kept Direct so tools like cfnb-next measure the real direct path. With the black-list base the rule is what actually keeps Cloudflare off the proxy default — it also keeps working if you switch profiles.
- It sits *below* the China-blocked rule (9) on purpose: Cloudflare-CDN sites that are also GFW-listed (X/Twitter and similar) must go **Proxy**, because a direct connection to Cloudflare's IPs is throttled in mainland China and broke them in TUN mode while system-proxy mode (domain-based) worked. cfnb-next's bare-IP probes carry no domain, so they still match `geoip-cloudflare` here and stay Direct.

**Ads block** (rule 8)
- Rejects ad domains via the built-in `geosite-category-ads-all` rule-set (MetaCubeX's ad category), which downloads through your configured Remote Rule-set Mirror like the other rule-sets. It sits above the China-blocked rule (9), so ads are rejected whether or not they are also CN/GFW-listed. `no_drop` stops ad-heavy pages from stalling on SYN retries.
- Note: Throne's internal `throne-adblocksingbox` tag (used by the built-in *Adblock* toggle) is rejected by the remote-profile import on 1.4.6 — only built-in names or `.srs`/`.json` URLs are accepted — hence this list. The *Adblock* menu toggle still works independently if you prefer its list.

**Good to know**
- UU Remote & RustDesk stream peer-to-peer, so the media is Direct anyway; the domain rules only cover login/signaling.
- Self-hosted RustDesk? Add your server's domain or IP to rule 4.
- Throne may fetch profiles and rule-sets through a mirror (jsDelivr by default), so fresh edits can lag. If GitHub is slow or blocked, change `Routing Settings` → `Updates` → `Remote Rule-set Mirror`.
- UU domains come from the open-source `uulink` project.