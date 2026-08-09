#!/usr/bin/env python3
"""
mapping_vault.py — MappingVault (SudarshanTechLabs)

Archives R8/ProGuard mapping.txt per app+version so Play crash stack traces stay
de-obfuscatable long after the build dir is gone. Stdlib only.

Vault: ~/Documents/MappingVault/<app>/<version>/mapping.txt

Usage:
  python3 mapping_vault.py archive <mapping.txt> --app AppName --version 1.4.0 [--code 42]
  python3 mapping_vault.py list [--app AppName]
  python3 mapping_vault.py --about
"""
import sys
import json
import shutil
import argparse
from pathlib import Path
from datetime import datetime, timezone

VAULT = Path.home() / "Documents" / "MappingVault"
INDEX = VAULT / "index.json"
W, B, DIM, G, Y, R = "\033[0m", "\033[1m", "\033[90m", "\033[32m", "\033[33m", "\033[31m"
ABOUT = ("\n  MappingVault v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def load_index():
    try:
        return json.loads(INDEX.read_text())
    except (OSError, json.JSONDecodeError):
        return []


def save_index(idx):
    VAULT.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(json.dumps(idx, indent=2))


def archive(a):
    src = Path(a.mapping)
    if not src.is_file():
        print(f"{R}mapping file not found: {src}{W}"); sys.exit(1)
    dest_dir = VAULT / a.app / a.version
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "mapping.txt"
    if dest.exists():
        dest = dest_dir / f"mapping-{datetime.now().strftime('%Y%m%d-%H%M%S')}.txt"
    shutil.copy2(src, dest)
    idx = load_index()
    idx.append({
        "app": a.app, "version": a.version, "code": a.code,
        "file": str(dest), "size": dest.stat().st_size,
        "archived": datetime.now(timezone.utc).isoformat(),
        "source": str(src),
    })
    save_index(idx)
    print(f"  {G}✓ archived{W} {a.app} {a.version}"
          + (f" (code {a.code})" if a.code else "") + f" → {dest}")


def cmd_list(a):
    idx = load_index()
    if a.app:
        idx = [e for e in idx if e["app"] == a.app]
    if not idx:
        print("  (no mappings archived)"); return
    print(f"\n{B}  MappingVault — {len(idx)} archived{W}")
    for e in sorted(idx, key=lambda x: (x["app"], x["version"])):
        kb = e["size"] // 1024
        print(f"  {e['app']:<20} {e['version']:<10} {DIM}{kb}KB · {e['archived'][:10]}{W}")
    print()


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="MappingVault — archive R8/ProGuard mappings")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pa = sub.add_parser("archive")
    pa.add_argument("mapping")
    pa.add_argument("--app", required=True)
    pa.add_argument("--version", required=True)
    pa.add_argument("--code", default="")
    pl = sub.add_parser("list")
    pl.add_argument("--app", default="")
    a = ap.parse_args()
    if a.cmd == "archive":
        archive(a)
    else:
        cmd_list(a)


if __name__ == "__main__":
    main()
