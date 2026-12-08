#!/usr/bin/env python3
"""
Make SVG outline samples for fonts that cannot be loaded from the web.

Put this file in  tools/  of the repo and run from the repo root:
    pip install fonttools uharfbuzz
    python tools/make_font_svgs.py
Options:
    --folders A B C   font folders (searched recursively); default = your 3 folders
    --redo            regenerate everything (default: only fonts still missing)
    --text-fa/--text-en   sample text drawn into the SVG

Reads   data/fonts_fa.json, data/fonts_en.json, optional tools/svg_aliases.json
Writes  data/font_svgs.json   {lang: {font_id: {"w":..,"h":..,"d":"<path>"}}}  (em = 400 units)
        tools/svg_report.md   short report (counts + unmatched ids)

tools/svg_aliases.json (optional) maps "lang:id" to extra family / full names to try, e.g.
    {"fa:b-nazanin": ["Nazanin", "BNazanin"], "en:abadi": ["Abadi MT Condensed"]}
Fonts whose web provider is Google Fonts are skipped (they load live).
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    import uharfbuzz as hb
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTCollection, TTFont
except ImportError:
    sys.exit("Install first:  pip install fonttools uharfbuzz")

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

DEFAULT_FOLDERS = [
    r"C:\Windows\Fonts",
    r"C:\Users\BEHIN\AppData\Local\Microsoft\FontCache\4\CloudFonts",
    r"D:\_1necessaryTools\Font",
]
TEXT = {"fa": "ژاله صبح زود با ذوق ۱۴۰۵", "en": "Sphinx of black quartz 0123"}
EM = 400
EXT = {".ttf", ".otf", ".ttc", ".otc"}


def key(s):
    return re.sub(r"[^0-9a-z]", "", str(s).lower())


# ---------------------------------------------------------------- scanning
def font_keys(f):
    keys = set()
    for rec in f["name"].names:
        if rec.nameID in (1, 4, 6, 16):
            try:
                k = key(rec.toUnicode())
            except Exception:
                continue
            if k:
                keys.add(k)
    return keys


def scan(folders):
    idx, seen = {}, 0
    for folder in folders:
        root = Path(folder)
        if not root.exists():
            print("  [!] folder not found:", folder)
            continue
        for p in root.rglob("*"):
            if not p.is_file():
                continue
            ext = p.suffix.lower()
            if ext not in EXT and not (ext == "" and p.stat().st_size > 2048):
                continue
            is_coll = ext in (".ttc", ".otc")
            holder = None
            try:
                holder = TTCollection(str(p), lazy=True) if is_coll else TTFont(str(p), lazy=True)
                fonts = holder.fonts if is_coll else [holder]
                for i, f in enumerate(fonts):
                    try:
                        os2 = f["OS/2"] if "OS/2" in f else None
                        ent = {
                            "path": str(p),
                            "index": i,
                            "weight": int(getattr(os2, "usWeightClass", 400) or 400),
                            "italic": bool(os2 is not None and os2.fsSelection & 1),
                            "fstype": int(getattr(os2, "fsType", 0) or 0),
                        }
                        for k in font_keys(f):
                            idx.setdefault(k, []).append(ent)
                    except Exception:
                        continue
                seen += 1
            except Exception:
                pass
            finally:
                try:
                    if holder is not None:
                        holder.close()
                except Exception:
                    pass
    return idx, seen


def find(names, idx):
    cands = {}
    for n in names:
        for e in idx.get(key(n), []):
            cands[(e["path"], e["index"])] = e
        if cands:
            break  # first name that matches wins (names are in priority order)
    return list(cands.values())


def pick(cands, weight=400, italic=False):
    return min(cands, key=lambda e: abs(e["weight"] - weight) + (0 if e["italic"] == italic else 1000))


# ---------------------------------------------------------------- drawing
DIGITS = "0-9\u06f0-\u06f9\u0660-\u0669"
FEATURES = {"kern": True, "liga": True, "calt": True, "mark": True, "mkmk": True}


def shape(font, text):
    """Shape text; for right-to-left text, digit runs are kept left-to-right (simple bidi)."""
    probe = hb.Buffer()
    probe.add_str(text)
    probe.guess_segment_properties()
    rtl = probe.direction == "rtl"
    runs = re.findall(f"[{DIGITS}]+|[^{DIGITS}]+", text) if rtl else [text]
    if rtl:
        runs.reverse()  # visual order, left to right
    infos, poss = [], []
    for r in runs:
        b = hb.Buffer()
        b.add_str(r)
        b.guess_segment_properties()
        if rtl and re.fullmatch(f"[{DIGITS}]+", r):
            b.direction = "ltr"
        hb.shape(font, b, FEATURES)
        infos += list(b.glyph_infos)
        poss += list(b.glyph_positions)
    return infos, poss


def make_svg(entry, text):
    blob = hb.Blob.from_file_path(entry["path"])
    face = hb.Face(blob, entry["index"])
    font = hb.Font(face)
    infos, poss = shape(font, text)
    if not infos:
        return None, "empty shaping result"
    if any(i.codepoint == 0 for i in infos):
        return None, "font lacks some glyphs"
    tt = TTFont(entry["path"], fontNumber=entry["index"], lazy=True)
    try:
        gs, order = tt.getGlyphSet(), tt.getGlyphOrder()
        asc = tt["hhea"].ascent
        desc = tt["hhea"].descent
        if not (asc - desc):
            asc, desc = tt["OS/2"].sTypoAscender, tt["OS/2"].sTypoDescender
        s = EM / face.upem
        pen = SVGPathPen(gs, ntos=lambda v: str(round(v)))
        x = 0
        for info, pos in zip(infos, poss):
            gs[order[info.codepoint]].draw(
                TransformPen(pen, (s, 0, 0, -s, (x + pos.x_offset) * s, (asc - pos.y_offset) * s)))
            x += pos.x_advance
        d = pen.getCommands()
        if not d:
            return None, "no outlines (color/bitmap font?)"
        return {"w": round(x * s), "h": round((asc - desc) * s), "d": d}, None
    finally:
        tt.close()


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folders", nargs="*", default=DEFAULT_FOLDERS)
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--text-fa", default=TEXT["fa"])
    ap.add_argument("--text-en", default=TEXT["en"])
    a = ap.parse_args()
    texts = {"fa": a.text_fa, "en": a.text_en}

    root = Path(__file__).resolve().parent
    out_path = root / "data" / "font_svgs.json"
    alias_path = root / "tools" / "svg_aliases.json"
    aliases = json.loads(alias_path.read_text(encoding="utf-8")) if alias_path.exists() else {}
    result = {"fa": {}, "en": {}}
    if out_path.exists() and not a.redo:
        old = json.loads(out_path.read_text(encoding="utf-8"))
        result = {l: old.get(l, {}) for l in ("fa", "en")}

    print("Scanning font folders ...")
    idx, seen = scan(a.folders)
    print(f"  {seen} font files indexed")

    stats = {"done": 0, "skipped_google": 0, "kept": 0}
    unmatched, failed, restricted = [], [], []
    for lang in ("fa", "en"):
        data = json.loads((root / "data" / f"fonts_{lang}.json").read_text(encoding="utf-8"))
        for n, f in enumerate(data["fonts"], 1):
            fid, web = f["id"], f.get("web") or {}
            if web.get("provider") == "google" and web.get("family"):
                stats["skipped_google"] += 1
                continue
            if fid in result[lang]:
                stats["kept"] += 1
                continue
            styles = f.get("styles") or []
            st = next((s for s in styles if s.get("weight", 400) == 400 and not s.get("italic")),
                      styles[0] if styles else {})
            names = [st.get("css_family"), f["name"], *(f.get("equivalents") or []), *aliases.get(f"{lang}:{fid}", [])]
            names = [x for x in names if x]
            cands = find(aliases.get(f"{lang}:{fid}", []) + names, idx)
            if not cands:
                unmatched.append(f"{lang}:{fid}")
                continue
            entry = pick(cands, st.get("weight", 400), bool(st.get("italic")))
            try:
                svg, why = make_svg(entry, texts[lang])
            except Exception as e:  # keep going on any broken font
                svg, why = None, f"error: {type(e).__name__}"
            if svg is None:
                failed.append(f"{lang}:{fid} ({why})")
                continue
            result[lang][fid] = svg
            stats["done"] += 1
            if entry["fstype"] & 2:
                restricted.append(f"{lang}:{fid}")
            if stats["done"] % 50 == 0:
                print(f"  {stats['done']} SVGs ...")

    out_path.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    size = out_path.stat().st_size // 1024
    total = sum(len(v) for v in result.values())
    rep = [
        "# SVG report",
        f"- font files indexed: {seen}",
        f"- new SVGs this run: {stats['done']} | already had: {stats['kept']} | skipped (Google Fonts): {stats['skipped_google']}",
        f"- total SVGs in data/font_svgs.json: {total} ({size} KB)",
        f"- NOT FOUND on this PC ({len(unmatched)}): " + ", ".join(unmatched),
        f"- FAILED ({len(failed)}): " + "; ".join(failed),
        f"- license flag 'restricted embedding' ({len(restricted)}): " + ", ".join(restricted),
    ]
    (root / "tools" / "svg_report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep[1:4]))
    print(f"  not found: {len(unmatched)} | failed: {len(failed)} | restricted-flag: {len(restricted)}")
    print("Full lists: tools/svg_report.md")


if __name__ == "__main__":
    main()
