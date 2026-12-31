#!/usr/bin/env python3
"""Deterministic static auditor for Apple-craft-ui standalone HTML files.

Checks inline JS syntax (via node --check when available), duplicate IDs,
CSS hex palette count, multi-hue SaaS accent drift, native range/scrollbar
patterns, transition: all, outline suppression, input appearance resets,
stacked flex: 1 column risks, prefers-reduced-motion, and iframe.srcdoc.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

SAAS_RAINBOW_HEXES = {"#5856d6", "#30b0c7", "#fc5fa3", "#9b2393", "#1c00cf", "#67b7a4", "#d0bf69"}


def strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def extract_blocks(html: str, tag: str) -> list[tuple[int, str]]:
    pattern = re.compile(rf"<{tag}\b[^>]*>(.*?)</{tag}>", flags=re.I | re.S)
    results: list[tuple[int, str]] = []
    for match in pattern.finditer(html):
        line_no = html.count("\n", 0, match.start()) + 1
        results.append((line_no, match.group(1)))
    return results


def audit_file(path: Path, allow_xcode_palette: bool = False) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    info: list[str] = []

    def add_error(code: str, message: str, line: int | None = None) -> None:
        errors.append({"code": code, "message": message, "line": line})

    def add_warn(code: str, message: str, line: int | None = None) -> None:
        warnings.append({"code": code, "message": message, "line": line})

    body_only = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", text, flags=re.I | re.S)
    ids: dict[str, list[int]] = {}
    for m in re.finditer(r'\bid\s*=\s*"([^"]+)"', body_only):
        val = m.group(1)
        line = body_only.count("\n", 0, m.start()) + 1
        ids.setdefault(val, []).append(line)
    for id_val, lines in ids.items():
        if len(lines) > 1:
            add_error("duplicate-id", f'Duplicate id="{id_val}" at lines {lines}', lines[1])

    for m in re.finditer(r'<input\b[^>]*type\s*=\s*["\']?range["\']?[^>]*>', body_only, flags=re.I):
        line = body_only.count("\n", 0, m.start()) + 1
        add_error("native-range", 'Found <input type="range">; use a custom pointer-driven DOM slider.', line)

    for m in re.finditer(r"<iframe\b[^>]*srcdoc\s*=", body_only, flags=re.I):
        line = body_only.count("\n", 0, m.start()) + 1
        add_warn("iframe-srcdoc", "Found iframe[srcdoc]; test interactive behavior on standalone HTML directly.", line)

    style_blocks = extract_blocks(text, "style")
    all_css = "\n".join(strip_css_comments(block) for _, block in style_blocks)
    hexes = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", all_css)}
    short_hexes = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{3}\b", all_css)}
    info.append(f"CSS hex colors: {len(hexes)} (6-digit), {len(short_hexes)} (3-digit)")

    if not allow_xcode_palette:
        found_rainbow = sorted(hexes & SAAS_RAINBOW_HEXES)
        if len(found_rainbow) >= 2:
            add_warn(
                "multi-hue-palette",
                f"Found multiple SaaS/Xcode hues ({', '.join(found_rainbow)}). Pass --allow-xcode-palette only for IDE/dev docs.",
            )

    if len(hexes) > 32:
        add_warn("palette-sprawl", f"CSS uses {len(hexes)} distinct 6-digit hex colors; consider tightening to neutral steps + 1 accent.")

    if re.search(r"scrollbar-width\s*:\s*thin", all_css, flags=re.I):
        add_error("scrollbar-thin", "Found `scrollbar-width: thin`; use `scrollbar-width: none` + custom overlay NSScroller.")

    if re.search(r"::-webkit-scrollbar-thumb", all_css, flags=re.I):
        add_error("webkit-scrollbar-thumb", "Found `::-webkit-scrollbar-thumb`; use custom overlay DOM thumb instead.")

    if re.search(r"transition\s*:\s*all\b", all_css, flags=re.I):
        add_error("transition-all", "Found `transition: all`; specify explicit compositor properties (`opacity`, `transform`, `scale`).")

    if re.search(r"outline\s*:\s*(none|0)\b", all_css, flags=re.I) and ":focus-visible" not in all_css:
        add_error("outline-without-focus-visible", "Found `outline: none/0` without a `:focus-visible` replacement rule.")

    if re.search(r"@media\s*\([^)]*prefers-color-scheme\s*:\s*dark[^)]*\)[^{]*\{[^}]*!important", all_css, flags=re.I | re.S):
        add_warn("prefers-color-scheme-important", "Found `!important` inside `@media (prefers-color-scheme: dark)`; verify it does not override `[data-theme]`.")

    has_motion = bool(re.search(r"\b(transition|animation|@keyframes)\b", all_css, flags=re.I))
    if has_motion and "prefers-reduced-motion" not in all_css:
        add_warn("missing-reduced-motion", "CSS defines transitions/animations without `@media (prefers-reduced-motion: reduce)`.")

    has_text_input = bool(re.search(r'<input\b[^>]*type\s*=\s*["\']?(text|email|search|url|tel|password)["\']?', body_only, flags=re.I))
    if has_text_input and not re.search(r"appearance\s*:\s*none", all_css, flags=re.I):
        add_warn("missing-appearance-none", "Found styled text/email/search input without `appearance: none` (`-webkit-appearance: none`).")

    if re.search(r"flex-direction\s*:\s*column", all_css, flags=re.I) and re.search(r"\binput\b[^{]*\{[^}]*\bflex\s*:\s*1\b(?!\s+1\s+auto)", all_css, flags=re.I | re.S):
        add_warn("flex-1-column-risk", "Found `flex: 1` on an input selector in a stylesheet using `flex-direction: column`; verify mobile stacked height is `flex: none; min-height: 44-48px;`.")

    script_blocks = extract_blocks(text, "script")
    node_bin = shutil.which("node")
    if node_bin and script_blocks:
        for idx, (line_no, js_code) in enumerate(script_blocks, start=1):
            if not js_code.strip():
                continue
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=True) as tmp:
                tmp.write(js_code)
                tmp.flush()
                proc = subprocess.run([node_bin, "--check", tmp.name], capture_output=True, text=True)
                if proc.returncode != 0:
                    stderr = proc.stderr.strip().splitlines()[:3]
                    add_error("js-syntax", f"Inline <script> #{idx} (line {line_no}) syntax error: {' | '.join(stderr)}", line_no)
    elif not node_bin and script_blocks:
        info.append("Skipped `node --check` (node not found on PATH)")

    return {
        "file": str(path),
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "info": info,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit standalone HTML files for apple-craft-ui standards.")
    parser.add_argument("files", nargs="+", type=Path, help="HTML file(s) to audit")
    parser.add_argument("--allow-xcode-palette", action="store_true", help="Allow Xcode syntax hues for IDE/developer docs")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    results = []
    any_error = False
    for f in args.files:
        if not f.exists():
            results.append({"file": str(f), "ok": False, "errors": [{"code": "missing-file", "message": "File not found", "line": None}], "warnings": [], "info": []})
            any_error = True
            continue
        res = audit_file(f, allow_xcode_palette=args.allow_xcode_palette)
        results.append(res)
        if not res["ok"]:
            any_error = True

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for res in results:
            status = "PASS" if res["ok"] else "FAIL"
            print(f"[{status}] {res['file']}")
            for msg in res["info"]:
                print(f"  [INFO]  {msg}")
            for err in res["errors"]:
                loc = f":{err['line']}" if err["line"] else ""
                print(f"  [ERROR] {err['code']}{loc} - {err['message']}")
            for warn in res["warnings"]:
                loc = f":{warn['line']}" if warn["line"] else ""
                print(f"  [WARN]  {warn['code']}{loc} - {warn['message']}")

    return 1 if any_error else 0


if __name__ == "__main__":
    sys.exit(main())
