#!/usr/bin/env python3
"""
Font Specimen build script.

Usage:  python build_fonts.py [repo_root]

Reads   data/fonts_fa.json, data/fonts_en.json, config_fonts.json
Writes  dist/fonts_bundle.json   compact bundle for the app (always)
        dist/build_report.txt    detailed category/license/link stats (always)
        dist/link_issues.txt     links that look like generic homepages (only if issues > 0)
        dist/index.html          only if template_fonts.html exists; the bundle
                                 replaces the text  /*__FONT_BUNDLE__*/null

Source JSON files are never modified.
"""
import json
import os
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

# فعال‌سازی پشتیبانی از رنگ‌های ANSI در CMD ویندوز
if os.name == "nt":
    os.system("")

GREEN = "\033[92m"
ORANGE = "\033[38;5;208m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

LANGS = ("fa", "en")
WEB_PROVIDERS = {"google", "fontsource", "jsdelivr"}
PLACEHOLDER = "/*__FONT_BUNDLE__*/null"


def load(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def split_url(u):
    """Return (clean_url, generic_original). A bare homepage is not a real font link."""
    if not u or not isinstance(u, str):
        return None, None
    u = u.strip()
    p = urlparse(u)
    if p.scheme not in ("http", "https") or not p.netloc:
        return None, None
    if p.path in ("", "/") and not p.query and not p.fragment:
        return None, u
    return u, None


def build_font(f, lang, issues):
    web = f.get("web") or {}
    wu, g1 = split_url(web.get("url"))
    dl, g2 = split_url(f.get("download_url"))
    buy, g3 = split_url(f.get("buy_url"))
    for orig, field in ((g1, "web.url"), (g2, "download_url"), (g3, "buy_url")):
        if orig:
            issues.append(f"{lang}\t{f['id']}\t{field}\t{orig}")

    mode = "web" if web.get("provider") in WEB_PROVIDERS and web.get("family") else "local"
    styles = [
        {
            "l": s.get("label"),
            "f": s.get("css_family") or f["name"],
            "w": s.get("weight", 400),
            "i": 1 if s.get("italic") else 0,
        }
        for s in f.get("styles", [])
    ]
    eq = f.get("equivalents") or []
    out = {
        "id": f["id"],
        "n": f["name"],
        "c": f.get("category"),
        "s": f.get("sub"),
        "eq": eq,
        "x": f.get("extra"),
        "st": styles,
        "lic": f.get("license", "unknown"),
        "note": f.get("license_note"),
        "m": mode,
        "wp": web.get("provider") if mode == "web" else None,
        "wf": web.get("family") if mode == "web" else None,
        "wu": wu,
        "dl": dl,
        "buy": buy,
        "by": f.get("foundry"),
        "add": 1 if f.get("added_from") == "research" else None,
        "rv": 1 if f.get("needs_review") else None,
        "q": " ".join([f["name"], *eq, f.get("foundry") or ""]).lower().strip(),
    }
    return {k: v for k, v in out.items() if v not in (None, "", [])}


def build_lang(lang, data, issues):
    cats = data.get("categories", [])
    cat_ids = {c["id"] for c in cats}
    fonts, seen = [], set()
    for f in data.get("fonts", []):
        if f["id"] in seen:
            print(f"{ORANGE}  [WARN] {lang}: duplicate id '{f['id']}'{RESET}")
        seen.add(f["id"])
        if f.get("category") not in cat_ids:
            print(f"{ORANGE}  [WARN] {lang}: '{f['id']}' has unknown category '{f.get('category')}'{RESET}")
        fonts.append(build_font(f, lang, issues))
    return {"categories": cats, "fonts": fonts}


def format_stats(lang, bundle):
    fonts = bundle["fonts"]
    cat_count = Counter(f.get("c") for f in fonts)
    lic = Counter(f.get("lic") for f in fonts)
    mode = Counter(f.get("m") for f in fonts)
    no_buy = sum(1 for f in fonts if f.get("lic") == "commercial" and not f.get("buy"))
    no_get = sum(1 for f in fonts if f.get("lic") == "free" and not (f.get("dl") or f.get("wu")))
    return "\n".join([
        f"[{lang}] {len(fonts)} fonts",
        f"  categories: {dict(cat_count)}",
        f"  license: {dict(lic)} | load mode: {dict(mode)}",
        f"  needs_review: {sum(1 for f in fonts if f.get('rv'))}"
        f" | commercial w/o buy link: {no_buy} | free w/o download/web link: {no_get}",
    ])


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    data_dir, dist = root / "data", root / "dist"
    config = load(root / "config_fonts.json")
    issues = []
    report_lines = []

    langs = {}
    for lang in LANGS:
        langs[lang] = build_lang(lang, load(data_dir / f"fonts_{lang}.json"), issues)
        report_lines.append(format_stats(lang, langs[lang]))

    bundle = {
        "app_id": config.get("app_id", "font_specimen"),
        "app": config.get("app", {}),
        "links": config.get("links", []),
        "samples": config.get("samples", {}),
        "langs": langs,
    }
    payload = json.dumps(bundle, ensure_ascii=False, separators=(",", ":"))

    dist.mkdir(exist_ok=True)
    (dist / "fonts_bundle.json").write_text(payload, encoding="utf-8")
    (dist / "build_report.txt").write_text("\n\n".join(report_lines) + "\n", encoding="utf-8")

    summary = ", ".join(f"{lang}: {len(langs[lang]['fonts'])}" for lang in LANGS)
    print(f"{GREEN}[+] dist/fonts_bundle.json ({len(payload) // 1024} KB | {summary}){RESET}")
    print(f"{GREEN}[+] dist/build_report.txt{RESET}")

    issues_file = dist / "link_issues.txt"
    if issues:
        issues_file.write_text(
            "lang\tid\tfield\tgeneric_homepage\n" + "\n".join(issues) + "\n", encoding="utf-8"
        )
        print(f"{ORANGE}[!] dist/link_issues.txt ({len(issues)} generic-homepage issues){RESET}")
    else:
        if issues_file.exists():
            issues_file.unlink()
        print(f"{GREEN}[+] No link issues found!{RESET}")

    template = root / "template_fonts.html"
    if template.exists():
        html = template.read_text(encoding="utf-8")
        if PLACEHOLDER not in html:
            sys.exit(f"{RED}[!] placeholder {PLACEHOLDER} not found in template_fonts.html{RESET}")
        safe = payload.replace("</", "<\\/")
        (dist / "index.html").write_text(html.replace(PLACEHOLDER, safe, 1), encoding="utf-8")
        print(f"{GREEN}[+] dist/index.html{RESET}")
    else:
        print(f"{CYAN}[i] template_fonts.html not found yet; bundle only.{RESET}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        sys.exit(f"{RED}[!] Build failed: {exc}{RESET}")
