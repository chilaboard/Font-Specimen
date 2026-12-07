#!/usr/bin/env python3
import json
import sys
from pathlib import Path

VALID_LICENSES = {"free", "commercial", "personal", "unknown"}
VALID_PROVIDERS = {"google", "fontsource", "jsdelivr", None}
VALID_ADDED_FROM = {"pdf", "research"}

def validate_file(filepath: Path) -> list[str]:
    errors = []
    if not filepath.exists():
        return [f"File not found: {filepath}"]

    try:
        data = json.loads(filepath.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"Invalid JSON in {filepath}: {e}"]

    # 1. Top-level keys
    for key in ("meta", "categories", "fonts"):
        if key not in data:
            errors.append(f"[{filepath.name}] Missing top-level key: '{key}'")
    if errors:
        return errors

    # 2. Meta validation
    meta = data["meta"]
    if meta.get("lang") not in ("fa", "en"):
        errors.append(f"[{filepath.name}] Invalid meta.lang: {meta.get('lang')}")
    if not isinstance(meta.get("version"), int):
        errors.append(f"[{filepath.name}] meta.version must be an integer")

    # 3. Categories & Subs map
    cat_map = {}
    for cat in data["categories"]:
        cid = cat.get("id")
        if not cid or not isinstance(cid, str):
            errors.append(f"[{filepath.name}] Category missing valid 'id'")
            continue
        if cid in cat_map:
            errors.append(f"[{filepath.name}] Duplicate category id: '{cid}'")
        subs = set()
        for sub in cat.get("subs", []):
            sid = sub.get("id")
            if not sid:
                errors.append(f"[{filepath.name}] Subcategory in '{cid}' missing 'id'")
            elif sid in subs:
                errors.append(f"[{filepath.name}] Duplicate sub id '{sid}' in '{cid}'")
            else:
                subs.add(sid)
        cat_map[cid] = subs

    # 4. Fonts validation
    seen_font_ids = set()
    for idx, font in enumerate(data["fonts"]):
        fid = font.get("id")
        prefix = f"[{filepath.name}] Font #{idx} ({fid or 'NO_ID'})"

        if not fid or not isinstance(fid, str) or not fid.isascii():
            errors.append(f"{prefix}: 'id' must be a non-empty ASCII string")
        elif fid in seen_font_ids:
            errors.append(f"{prefix}: Duplicate font id '{fid}'")
        else:
            seen_font_ids.add(fid)

        # Category & Sub reference check
        cat_id = font.get("category")
        sub_id = font.get("sub")
        if cat_id not in cat_map:
            errors.append(f"{prefix}: Unknown category '{cat_id}'")
        elif sub_id is not None and sub_id not in cat_map[cat_id]:
            errors.append(f"{prefix}: Unknown sub '{sub_id}' for category '{cat_id}'")

        # Types check
        if not isinstance(font.get("equivalents"), list):
            errors.append(f"{prefix}: 'equivalents' must be a list")
        if font.get("extra") is not None and not isinstance(font.get("extra"), str):
            errors.append(f"{prefix}: 'extra' must be string or null")

        # Styles check
        styles = font.get("styles")
        if not isinstance(styles, list) or len(styles) == 0:
            errors.append(f"{prefix}: 'styles' must be a non-empty list")
        else:
            for s_idx, style in enumerate(styles):
                if not isinstance(style.get("weight"), int):
                    errors.append(f"{prefix} style[{s_idx}]: 'weight' must be numeric CSS int")
                if not isinstance(style.get("italic"), bool):
                    errors.append(f"{prefix} style[{s_idx}]: 'italic' must be boolean")
                if not style.get("css_family") or not style.get("label"):
                    errors.append(f"{prefix} style[{s_idx}]: missing 'label' or 'css_family'")

        # License & link rules
        lic = font.get("license")
        needs_review = font.get("needs_review")
        if lic not in VALID_LICENSES:
            errors.append(f"{prefix}: Invalid license '{lic}'")
        if not isinstance(needs_review, bool):
            errors.append(f"{prefix}: 'needs_review' must be boolean")

        web = font.get("web")
        if not isinstance(web, dict) or web.get("provider") not in VALID_PROVIDERS:
            errors.append(f"{prefix}: Invalid 'web' object or provider")

        buy_url = font.get("buy_url")
        download_url = font.get("download_url")
        web_url = web.get("url") if isinstance(web, dict) else None

        if lic == "commercial" and not buy_url and not needs_review:
            errors.append(f"{prefix}: Commercial font without 'buy_url' must have needs_review=true")
        if lic == "free" and not (download_url or web_url) and not needs_review:
            errors.append(f"{prefix}: Free font without 'download_url' or 'web.url' must have needs_review=true")

        if font.get("added_from") not in VALID_ADDED_FROM:
            errors.append(f"{prefix}: Invalid 'added_from' value: {font.get('added_from')}")

    return errors

def main() -> int:
    root = Path(__file__).resolve().parent.parent
    files = [
        root / "data" / "fonts_fa.json",
        root / "data" / "fonts_en.json",
    ]
    all_errors = []
    for f in files:
        all_errors.extend(validate_file(f))

    if all_errors:
        print(f"Validation FAILED with {len(all_errors)} error(s):", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Validation PASSED: Both JSON files are valid and conform to schema.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
