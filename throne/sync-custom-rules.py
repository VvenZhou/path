#!/usr/bin/env python3
"""
sync-custom-rules.py — Parse custom/*.list files and update the Throne profile with inline rules.

This script:
1. Reads custom/direct.list and custom/proxy.list (Clash classical format)
2. Parses DOMAIN-SUFFIX, DOMAIN, DOMAIN-KEYWORD, IP-CIDR entries
3. Generates two profile rules:
   - "Custom direct" (from direct.list) → outbound: direct
   - "Custom proxy" (from proxy.list) → outbound: proxy
4. Updates path/throne/china-blocked.json, inserting these rules before the Cloudflare rule

Usage:
    python3 sync-custom-rules.py [--profile path/to/profile.json]
    
The script is idempotent: running it multiple times won't duplicate rules.
"""

import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Set


def parse_clash_list(filepath: Path) -> Dict[str, List[str]]:
    """Parse a Clash classical-format .list file.
    
    Format: one entry per line, either:
      DOMAIN-SUFFIX,example.com
      DOMAIN,exact.example.com
      DOMAIN-KEYWORD,keyword
      IP-CIDR,1.2.3.0/24
    
    Returns dict with keys: domain_suffix, domain, domain_keyword, ip_cidr
    """
    result = {
        "domain_suffix": [],
        "domain": [],
        "domain_keyword": [],
        "ip_cidr": [],
    }
    
    if not filepath.exists():
        print(f"Warning: {filepath} does not exist, skipping", file=sys.stderr)
        return result
    
    with filepath.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            # Skip comments and empty lines
            if not line or line.startswith("#"):
                continue
            
            # Parse DOMAIN-SUFFIX,example.com
            if line.startswith("DOMAIN-SUFFIX,"):
                domain = line.split(",", 1)[1].strip()
                if domain:
                    result["domain_suffix"].append(domain)
            
            # Parse DOMAIN,example.com (exact match)
            elif line.startswith("DOMAIN,"):
                domain = line.split(",", 1)[1].strip()
                if domain:
                    result["domain"].append(domain)
            
            # Parse DOMAIN-KEYWORD,keyword
            elif line.startswith("DOMAIN-KEYWORD,"):
                keyword = line.split(",", 1)[1].strip()
                if keyword:
                    result["domain_keyword"].append(keyword)
            
            # Parse IP-CIDR,1.2.3.0/24
            elif line.startswith("IP-CIDR,"):
                cidr = line.split(",", 1)[1].strip()
                if cidr:
                    result["ip_cidr"].append(cidr)
            
            # Skip other types (DOMAIN-REGEX, etc.) with a warning
            else:
                print(f"Warning: unsupported entry type in {filepath}: {line[:50]}", file=sys.stderr)
    
    # Deduplicate while preserving order
    for key in result:
        seen: Set[str] = set()
        result[key] = [x for x in result[key] if not (x in seen or seen.add(x))]
    
    return result


def build_custom_rule(name: str, domains: Dict[str, List[str]], outbound: str) -> dict:
    """Build a Throne profile rule from parsed domain lists."""
    rule = {
        "type": "custom",
        "action": "route",
        "name": name,
        "outbound": outbound,
    }
    
    # Add each field if non-empty
    if domains["domain"]:
        rule["domain"] = domains["domain"]
    if domains["domain_suffix"]:
        rule["domain_suffix"] = domains["domain_suffix"]
    if domains["domain_keyword"]:
        rule["domain_keyword"] = domains["domain_keyword"]
    if domains["ip_cidr"]:
        rule["ip_cidr"] = domains["ip_cidr"]
    
    return rule


def update_profile(profile_path: Path, custom_direct: dict, custom_proxy: dict) -> None:
    """Update the Throne profile JSON, replacing/inserting the custom rules."""
    with profile_path.open("r", encoding="utf-8") as f:
        profile = json.load(f)
    
    rules = profile.get("rules", [])
    
    # Remove existing "Custom direct" and "Custom proxy" rules (if any)
    rules = [r for r in rules if r.get("name") not in ("Custom direct", "Custom proxy")]
    
    # Find insertion point: before "Cloudflare direct" rule, or before the last rule
    insert_index = len(rules)
    for i, rule in enumerate(rules):
        if rule.get("name") == "Cloudflare direct":
            insert_index = i
            break
    
    # Insert the custom rules at the found position
    # Order: Custom direct first (so it can bypass), then Custom proxy
    if custom_direct:
        rules.insert(insert_index, custom_direct)
        insert_index += 1
    if custom_proxy:
        rules.insert(insert_index, custom_proxy)
    
    profile["rules"] = rules
    
    # Write back with compact formatting (matching existing style)
    with profile_path.open("w", encoding="utf-8") as f:
        json.dump(profile, f, indent=2, ensure_ascii=False)
        f.write("\n")
    
    print(f"Updated {profile_path}")
    print(f"  - Custom direct: {sum(len(v) for v in custom_direct.values() if isinstance(v, list))} entries")
    print(f"  - Custom proxy: {sum(len(v) for v in custom_proxy.values() if isinstance(v, list))} entries")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Sync custom/*.list files into Throne profile")
    parser.add_argument(
        "--profile",
        type=Path,
        default=Path(__file__).parent / "china-blocked.json",
        help="Path to the Throne profile JSON (default: china-blocked.json in same dir)",
    )
    parser.add_argument(
        "--custom-dir",
        type=Path,
        default=Path(__file__).parent.parent / "custom",
        help="Directory containing direct.list and proxy.list (default: ../custom)",
    )
    
    args = parser.parse_args()
    
    # Parse the custom lists
    custom_dir = args.custom_dir
    direct_domains = parse_clash_list(custom_dir / "direct.list")
    proxy_domains = parse_clash_list(custom_dir / "proxy.list")
    
    # Build the rules
    custom_direct_rule = build_custom_rule("Custom direct", direct_domains, "direct")
    custom_proxy_rule = build_custom_rule("Custom proxy", proxy_domains, "proxy")
    
    # Check if rules have any content
    has_direct = any(len(v) > 0 for v in direct_domains.values() if isinstance(v, list))
    has_proxy = any(len(v) > 0 for v in proxy_domains.values() if isinstance(v, list))
    
    if not has_direct and not has_proxy:
        print("No custom domains found in direct.list or proxy.list, skipping update")
        return
    
    # Update the profile
    update_profile(args.profile, custom_direct_rule if has_direct else {}, custom_proxy_rule if has_proxy else {})
    
    print("\nDone. Remember to:")
    print("  1. Commit and push the updated profile to GitHub")
    print("  2. Refresh/re-import the profile in Throne")


if __name__ == "__main__":
    main()