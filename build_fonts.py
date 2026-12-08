import base64
#!/usr/bin/env python3
"""
Font Specimen build script.

Usage:  python build_fonts.py [repo_root]

Reads   data/fonts_fa.json, data/fonts_en.json, config_fonts.json
Writes  dist/fonts_bundle.json   compact bundle for the app (always)
        dist/build_report.txt    detailed category/license/link stats (always)
        dist/link_issues.txt     links that look like generic homepages (only if issues > 0)
        dist/index.html          only if template_fonts.html exists
        index.html               root copy for GitHub Pages (only if template_fonts.html exists)

Source JSON files are never modified.
"""
import json
import os
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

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



FONT_EXTS = (".woff2", ".woff", ".ttf", ".otf")

def find_repo_font(root: Path, lang: str, fid: str):
    folder = root / "fonts" / lang
    if not folder.exists():
        return None
    for ext in FONT_EXTS:
        cand = folder / f"{fid}{ext}"
        if cand.exists():
            return f"fonts/{lang}/{cand.name}"
    fid_low = fid.lower()
    for p in sorted(folder.iterdir()):
        if p.is_file() and p.suffix.lower() in FONT_EXTS:
            stem = p.stem.lower()
            if stem == fid_low or stem.startswith(fid_low + "-") or stem.startswith(fid_low + "_"):
                return f"fonts/{lang}/{p.name}"
    return None


PREVIEW_EXTS = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}

def find_repo_preview(root: Path, lang: str, fid: str):
    folder = root / "data" / "previews" / lang
    if not folder.exists():
        return None
    for ext, mime in PREVIEW_EXTS.items():
        cand = folder / f"{fid}{ext}"
        if cand.exists():
            b64 = base64.b64encode(cand.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{b64}"
    return None


PREVIEW_EXTS = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}

def load_previews_map(data_dir: Path, lang: str):
    folder = data_dir / "previews" / lang
    res = {}
    if not folder.exists():
        return res
    for p in folder.iterdir():
        if p.is_file() and p.suffix.lower() in PREVIEW_EXTS:
            mime = PREVIEW_EXTS[p.suffix.lower()]
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            res[p.stem.lower()] = f"data:{mime};base64,{b64}"
    return res

def build_font(f, lang, issues, svgs=None, root=None, previews=None):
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
        "furl": find_repo_font(root, lang, f["id"]) if root else None,
        "img": find_repo_preview(root, lang, f["id"]) if root else None,
        "dl": dl or (find_repo_font(root, lang, f["id"]) if root else None),
        "buy": buy,
        "by": f.get("foundry"),
        "add": 1 if f.get("added_from") == "research" else None,
        "rv": 1 if f.get("needs_review") else None,
        "svg": [svgs[f["id"]]["w"], svgs[f["id"]]["h"], svgs[f["id"]]["d"]] if (web.get("provider") != "google" and svgs and f["id"] in svgs) else None,
        "q": " ".join([f["name"], *eq, f.get("foundry") or ""]).lower().strip(),
    }
    return {k: v for k, v in out.items() if v not in (None, "", [])}


def build_lang(lang, data, issues, svgs=None, root=None, previews=None):
    cats = data.get("categories", [])
    cat_ids = {c["id"] for c in cats}
    fonts, seen = [], set()
    for f in data.get("fonts", []):
        if f["id"] in seen:
            print(f"{ORANGE}  [WARN] {lang}: duplicate id '{f['id']}'{RESET}")
        seen.add(f["id"])
        if f.get("category") not in cat_ids:
            print(f"{ORANGE}  [WARN] {lang}: '{f['id']}' has unknown category '{f.get('category')}'{RESET}")
        fonts.append(build_font(f, lang, issues, svgs, root, previews))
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
    svgs_path = data_dir / "font_svgs.json"
    all_svgs = load(svgs_path) if svgs_path.exists() else {}
    issues = []
    report_lines = []

    langs = {}
    for lang in LANGS:
        prev_map = load_previews_map(data_dir, lang)
        langs[lang] = build_lang(lang, load(data_dir / f"fonts_{lang}.json"), issues, all_svgs.get(lang), root, prev_map)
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
        final_html = html.replace(PLACEHOLDER, safe, 1)
        (dist / "index.html").write_text(final_html, encoding="utf-8")
        (root / "index.html").write_text(final_html, encoding="utf-8")
        print(f"{GREEN}[+] dist/index.html & index.html (root){RESET}")
    else:
        print(f"{CYAN}[i] template_fonts.html not found yet; bundle only.{RESET}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        sys.exit(f"{RED}[!] Build failed: {exc}{RESET}")
