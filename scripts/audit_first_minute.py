#!/usr/bin/env python3
"""Static first-minute scanner for Roblox projects (stdlib only).

Leads, not verdicts: finds evidence lines for pop-ups, shop/daily/group
prompts, tutorial text, cutscene/skip, arrows, rewards/costs, waits,
re-equip, PvP/bots, asset weight. Verify every hit in context.
Usage: audit_first_minute.py <project-dir> [--json out.json]
"""
import argparse, json, os, re, sys
from collections import defaultdict

EXTS = {".lua", ".luau", ".json", ".rbxlx", ".txt", ".md"}
SKIP = {"node_modules", ".git", "Packages", "ServerPackages"}
PATTERNS = {
 "popup_or_prompt": r"(daily|starter\s*pack|join.*group|like.*game|popup|pop-up|prompt.*show|ShowPrompt)",
 "shop_or_monetization": r"(shop|store|robux|gamepass|devproduct|purchase|buy\s*now|2x\s*money)",
 "tutorial_text": r"(tutorial|quest|objective|hint|guide)",
 "cutscene": r"(cutscene|intro|cinematic)",
 "skip_button": r"(skip)",
 "arrow_guidance": r"(arrow|beam|highlight|waypoint|guide.*part|billboard)",
 "reward": r"(reward|gift|spin|boost|claim|free\s)",
 "cost_or_price": r"(cost|price)\s*[:=]?\s*(\d[\d,_]*)",
 "wait_or_loading": r"(task\.wait|wait\(|loading|preload|ContentProvider)",
 "equip": r"(equip|unequip|backpack|tool)",
 "pvp_bots": r"(bot|matchmaking|newplayer|spawn.*protect|pvp)",
 "analytics_funnel": r"(analytics|funnel|logevent|custom.*event)",
 "camera_lock": r"(camera.*(lock|fixed|scriptable)|MouseBehavior)",
}
LONG_STRING = re.compile(r'"([^"\\\n]{60,})"|\[\[(.{60,}?)\]\]', re.S)

def scan(root):
    hits = defaultdict(list); files = 0; long_strings = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP]
        for fn in fns:
            if os.path.splitext(fn)[1].lower() not in EXTS: continue
            path = os.path.join(dp, fn); files += 1
            try: text = open(path, encoding="utf-8", errors="ignore").read()
            except OSError: continue
            rel = os.path.relpath(path, root)
            for i, line in enumerate(text.splitlines(), 1):
                for name, pat in PATTERNS.items():
                    if re.search(pat, line, re.I) and len(hits[name]) < 40:
                        hits[name].append({"file": rel, "line": i, "text": line.strip()[:160]})
            for m in LONG_STRING.finditer(text):
                s = (m.group(1) or m.group(2) or "").strip()
                if len(s.split()) >= 12 and len(long_strings) < 30:
                    long_strings.append({"file": rel, "words": len(s.split()), "text": s[:160]})
    return files, hits, long_strings

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("root"); ap.add_argument("--json")
    a = ap.parse_args()
    if not os.path.isdir(a.root): sys.exit(f"not a directory: {a.root}")
    files, hits, long_strings = scan(a.root)
    counts = {k: len(v) for k, v in sorted(hits.items())}
    flags = []
    if counts.get("popup_or_prompt", 0) >= 3: flags.append("Multiple pop-up/prompt systems: verify join stack (0 ideal, 1 max).")
    if counts.get("shop_or_monetization", 0) and not counts.get("reward", 0): flags.append("Shop signals but no gift/reward signals: gift before ask?")
    if counts.get("cutscene", 0) and not counts.get("skip_button", 0): flags.append("Cutscene/intro with no skip signal: unskippable intro risk.")
    if not counts.get("arrow_guidance", 0): flags.append("No arrow/guidance signals: how does Jimmy find the goal?")
    if long_strings: flags.append(f"{len(long_strings)} long player-facing strings: text-wall risk, kids don't read.")
    if not counts.get("analytics_funnel", 0): flags.append("No funnel/analytics signals: instrument tiny steps.")
    out = {"root": a.root, "files_scanned": files, "counts": counts,
           "flags": flags, "long_strings": long_strings, "hits": dict(hits),
           "note": "Leads, not verdicts. Verify in context; time beats in playtest/video."}
    if a.json: open(a.json, "w").write(json.dumps(out, indent=2))
    print(f"# First-minute scan: {files} files\n")
    for k, v in counts.items(): print(f"- {k}: {v}")
    print("\n## Flags"); [print(f"- {f}") for f in flags] or print("- none")
    for name, hs in hits.items():
        print(f"\n## {name}")
        for h in hs[:12]: print(f"- {h['file']}:{h['line']} {h['text']}")
    if long_strings:
        print("\n## Long strings")
        for s in long_strings[:12]: print(f"- {s['file']} ({s['words']}w) {s['text']}")

if __name__ == "__main__": main()
