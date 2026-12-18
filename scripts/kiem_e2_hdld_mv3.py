#!/usr/bin/env python3
"""Kiểm tra kỹ thuật MV3 đặc thù cho MONDAY Labor Contract Doctor (Checklist E2).

Không dùng thư viện bên thứ ba (chỉ dùng thư viện chuẩn Python 3).
Các chốt kiểm tra bắt buộc:
  - E2.1: manifest.json là MV3, permissions == [], không có host_permissions / optional_host_permissions.
  - E2.2: CSP chặt (default-src 'self', script-src 'self', connect-src 'none', object-src 'none'),
          cấm tuyệt đối 'unsafe-eval', 'unsafe-inline' và nguồn mạng ngoài https://.
  - E2.3: Cấm mọi API gọi mạng (fetch, XMLHttpRequest, WebSocket, EventSource, sendBeacon)
          trong core/, app/, background/.
  - E2.4: Tách lõi khỏi API Chrome: cấm mọi lời gọi chrome.* trong core/ và app/
          (chỉ cho phép ở background/service-worker.js).
  - E2.5: pdf.js phải cấu hình isEvalSupported: false, workerSrc nội bộ và cMapUrl nội bộ.
  - E2.6: An toàn xử lý tiếng Việt: cấm \\b cạnh ký tự có dấu; bắt buộc có chuẩn hóa NFC.
  - E2.7: Đồng bộ 100% DOM IDs giữa app/index.html và app/app.js.
  - E2.8: PRIVACY.md khớp với tuyên bố permissions: [] và connect-src 'none'.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Set


VI_CHARS = (
    "àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩị"
    "òóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ"
    "ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊ"
    "ÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ"
)

RE_VN_ASCII_BOUNDARY = re.compile(rf"\\b[{VI_CHARS}]|[{VI_CHARS}]\\b")
RE_NETWORK_API = re.compile(
    r"\b(?:fetch\s*\(|XMLHttpRequest\b|WebSocket\b|EventSource\b|sendBeacon\s*\(|importScripts\s*\(\s*['\"]https?://)"
)
RE_CHROME_API = re.compile(r"\bchrome\s*\.")
RE_EXTERNAL_URL_IN_CODE = re.compile(r"['\"]https?://(?!monday\.vn)", re.I)
RE_HTML_ID = re.compile(r"""\bid\s*=\s*["']([^"']+)["']""")
RE_JS_GET_BY_ID = re.compile(r"""getElementById\s*\(\s*["']([^"']+)["']\s*\)""")


def strip_js_comments(src: str) -> str:
    src = re.sub(r"/\*[\s\S]*?\*/", " ", src)
    src = re.sub(r"(?m)//.*$", " ", src)
    return src


def collect_js_files(root: Path, subdirs: List[str]) -> List[Path]:
    out: List[Path] = []
    for sd in subdirs:
        d = root / sd
        if d.is_dir():
            out.extend(sorted(p for p in d.rglob("*.js") if p.is_file()))
            out.extend(sorted(p for p in d.rglob("*.mjs") if p.is_file()))
    return out


def run_checks(root: Path) -> Dict[str, object]:
    errors: List[str] = []
    passed_checks: List[str] = []

    # E2.1 & E2.2: manifest.json
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        errors.append("E2.1: Thiếu tệp manifest.json.")
        manifest = {}
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("manifest_version") != 3:
            errors.append(f"E2.1: manifest_version phải bằng 3, hiện là {manifest.get('manifest_version')!r}.")
        if manifest.get("permissions") != []:
            errors.append(f"E2.1: permissions phải là mảng rỗng [], hiện là {manifest.get('permissions')!r}.")
        if manifest.get("host_permissions"):
            errors.append(f"E2.1: Cấm khai báo host_permissions, hiện là {manifest.get('host_permissions')!r}.")
        if manifest.get("optional_host_permissions"):
            errors.append("E2.1: Cấm khai báo optional_host_permissions.")
        if not any(e.startswith("E2.1:") for e in errors):
            passed_checks.append("E2.1")

        csp = str((manifest.get("content_security_policy") or {}).get("extension_pages", ""))
        for required_directive in ("default-src 'self'", "script-src 'self'", "worker-src 'self'", "object-src 'none'"):
            if required_directive not in csp:
                errors.append(f"E2.2: CSP thiếu chỉ thị bắt buộc {required_directive!r}.")
        if "connect-src 'self'" not in csp and "connect-src 'none'" not in csp:
            errors.append("E2.2: CSP phải khóa connect-src ở mức 'self' hoặc 'none'.")
        for forbidden_token in ("unsafe-eval", "unsafe-inline", "http://", "https://", "ws://", "wss://", "*", "wasm-unsafe-eval"):
            if forbidden_token in csp.lower():
                errors.append(f"E2.2: CSP chứa từ khóa cấm {forbidden_token!r}.")
        if not any(e.startswith("E2.2:") for e in errors):
            passed_checks.append("E2.2")

    # E2.3: Zero network APIs across runtime JS
    runtime_js = collect_js_files(root, ["core", "app", "background"])
    if not runtime_js:
        errors.append("E2.3: Không tìm thấy tệp JavaScript nào trong core/, app/, background/.")
    for js_file in runtime_js:
        rel = js_file.relative_to(root).as_posix()
        code = strip_js_comments(js_file.read_text(encoding="utf-8"))
        if RE_NETWORK_API.search(code):
            errors.append(f"E2.3: Phát hiện API mạng bị cấm trong {rel}.")
        if RE_EXTERNAL_URL_IN_CODE.search(code):
            errors.append(f"E2.3: Phát hiện URL mạng ngoài trong {rel}.")
    if not any(e.startswith("E2.3:") for e in errors):
        passed_checks.append("E2.3")

    # E2.4: Core & App decoupled from chrome.*
    decoupled_js = collect_js_files(root, ["core", "app"])
    for js_file in decoupled_js:
        rel = js_file.relative_to(root).as_posix()
        code = strip_js_comments(js_file.read_text(encoding="utf-8"))
        if RE_CHROME_API.search(code):
            errors.append(f"E2.4: Phát hiện lời gọi chrome.* trong {rel} (vi phạm nguyên tắc tách lõi).")
    if not any(e.startswith("E2.4:") for e in errors):
        passed_checks.append("E2.4")

    # E2.5: pdf.js offline & isEvalSupported: false
    pdf_parser = root / "core" / "pdf-parser.js"
    if not pdf_parser.is_file():
        errors.append("E2.5: Thiếu core/pdf-parser.js.")
    else:
        pdf_code = pdf_parser.read_text(encoding="utf-8")
        if not re.search(r"isEvalSupported\s*:\s*false", pdf_code):
            errors.append("E2.5: core/pdf-parser.js thiếu cấu hình bắt buộc isEvalSupported: false.")
        if "workerSrc" not in pdf_code or "pdf.worker.min.mjs" not in pdf_code:
            errors.append("E2.5: core/pdf-parser.js phải trỏ workerSrc vào gói nội bộ vendor/pdfjs/pdf.worker.min.mjs.")
        if "cMapUrl" not in pdf_code or "cMapPacked" not in pdf_code:
            errors.append("E2.5: core/pdf-parser.js phải trỏ cMapUrl vào gói cmaps nội bộ.")
        for vendor_req in (
            "vendor/pdfjs/pdf.min.mjs",
            "vendor/pdfjs/pdf.worker.min.mjs",
            "vendor/pdfjs/cmaps",
            "vendor/pdfjs/standard_fonts",
        ):
            if not (root / vendor_req).exists():
                errors.append(f"E2.5: Thiếu tài nguyên pdf.js đóng gói sẵn: {vendor_req}.")
    if not any(e.startswith("E2.5:") for e in errors):
        passed_checks.append("E2.5")

    # E2.6: Vietnamese Unicode safety & NFC normalization
    has_nfc = False
    for js_file in decoupled_js:
        rel = js_file.relative_to(root).as_posix()
        raw = js_file.read_text(encoding="utf-8")
        if "normalize('NFC')" in raw or 'normalize("NFC")' in raw:
            has_nfc = True
        if RE_VN_ASCII_BOUNDARY.search(raw):
            errors.append(f"E2.6: Phát hiện \\b đứng cạnh ký tự tiếng Việt có dấu trong {rel}.")
    if not has_nfc:
        errors.append("E2.6: Không tìm thấy chuẩn hóa .normalize('NFC') trong core/ hoặc app/.")
    if not any(e.startswith("E2.6:") for e in errors):
        passed_checks.append("E2.6")

    # E2.7: DOM ID sync between app/index.html and app/app.js
    html_path = root / "app" / "index.html"
    app_js_path = root / "app" / "app.js"
    if not html_path.is_file() or not app_js_path.is_file():
        errors.append("E2.7: Thiếu app/index.html hoặc app/app.js.")
    else:
        html_text = html_path.read_text(encoding="utf-8")
        js_text = app_js_path.read_text(encoding="utf-8")
        html_ids: Set[str] = set(RE_HTML_ID.findall(html_text))
        js_ids: Set[str] = set(RE_JS_GET_BY_ID.findall(js_text))
        missing = sorted(js_ids - html_ids)
        if not js_ids:
            errors.append("E2.7: app/app.js không tham chiếu DOM ID nào.")
        if missing:
            errors.append(f"E2.7: app/app.js tham chiếu DOM ID không có trong app/index.html: {missing}")
        if "connect-src 'self'" not in html_text and "connect-src 'none'" not in html_text:
            errors.append("E2.7: app/index.html thiếu thẻ meta CSP khóa connect-src.")
    if not any(e.startswith("E2.7:") for e in errors):
        passed_checks.append("E2.7")

    # E2.8: PRIVACY.md alignment
    privacy_path = root / "PRIVACY.md"
    if not privacy_path.is_file():
        errors.append("E2.8: Thiếu tệp PRIVACY.md.")
    else:
        priv = privacy_path.read_text(encoding="utf-8")
        if '"permissions": []' not in priv:
            errors.append('E2.8: PRIVACY.md thiếu cam kết `"permissions": []`.')
        if "connect-src 'self'" not in priv and "connect-src 'none'" not in priv:
            errors.append("E2.8: PRIVACY.md thiếu cam kết khóa `connect-src`.")
    if not any(e.startswith("E2.8:") for e in errors):
        passed_checks.append("E2.8")

    return {
        "status": "PASS" if not errors else "FAIL",
        "passedChecks": passed_checks,
        "errorCount": len(errors),
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra Checklist kỹ thuật E2 cho MONDAY Labor Contract Doctor MV3.")
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    res = run_checks(args.root.resolve())
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"[E2-HDLD-MV3] {res['status']}: passed={len(res['passedChecks'])}/8, errors={res['errorCount']}")
        for e in res["errors"]:
            print(f"  FAIL: {e}")
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
