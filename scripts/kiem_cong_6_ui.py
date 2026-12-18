#!/usr/bin/env python3
"""Gate 6 UI & Documentation Hygiene Validator for MONDAY Web Legal Doctor.

Zero third-party dependencies (Python 3 standard library only).
Extracts user-facing strings from rulepack, legal rule cards, Side Panel HTML/JS,
engine modules, and deliverable Markdown files, then enforces Gate 6 hygiene rules.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Iterable, List, Tuple


RULEPACK_TOP_TEXT_KEYS = (
    "title",
    "description",
    "groups",
    "siteTypes",
    "modules",
    "watchList",
    "conflictResolution",
)

RULE_TEXT_KEYS = (
    "title",
    "description",
    "risk",
    "legalProcedure",
    "technicalFix",
    "watchList",
    "branchOverrides",
)

LEGAL_BASIS_TEXT_KEYS = ("note", "docCode", "citation")

# Regex checks for Gate 6
RE_EM_DASH = re.compile(r"\u2014")
RE_SPACED_EN_DASH = re.compile(r"[ \t]\u2013[ \t]")
RE_EMOJI = re.compile(
    r"[\U0001F300-\U0001FAFF\U0001F1E6-\U0001F1FF\u2600-\u27BF\uFE0F]"
)
RE_ACCUSATORY = re.compile(
    r"logo\s+giả|giả\s+mạo|lừa\s+đảo|gian\s+lận",
    re.IGNORECASE,
)
RE_DOC_META_ACCUSATORY_PROHIBITION = re.compile(
    r"(?:xóa|loại\s+bỏ|cấm|không\s+dùng|không\s+sử\s+dụng|tránh)[^.\n]{0,80}"
    r"(?:quy\s+chụp|từ\s+ngữ|cụm\s+từ)[^.\n]{0,50}"
    r"(?:logo\s+giả|giả\s+mạo|lừa\s+đảo|gian\s+lận)",
    re.IGNORECASE,
)
RE_DISSOLVED_AGENCY = re.compile(
    r"Bộ\s+TT&TT|Sở\s+TT&TT|"
    r"Bộ\s+Thông\s+tin\s+và\s+Truyền\s+thông|"
    r"Sở\s+Thông\s+tin\s+và\s+Truyền\s+thông|"
    r"Bộ\s+TTTT|Sở\s+TTTT",
    re.IGNORECASE,
)
RE_HISTORICAL_BTTTT_CODE = re.compile(r"\b\d+/(?:VBHN|TT|QĐ|NĐ)-BTTTT\b", re.IGNORECASE)
RE_AI_UTM = re.compile(
    r"utm_source=chatgpt|utm_medium=chatgpt|chatgpt\.com/share",
    re.IGNORECASE,
)
RE_LOCAL_PATH = re.compile(
    r"/home/antigravity|/shared/user|C:\\Users\\",
    re.IGNORECASE,
)
RE_PLACEHOLDER = re.compile(
    r"\[TODO\]|\[TBD\]|\[ĐIỀN\b|\bTBD\b|\bFIXME\b",
    re.IGNORECASE,
)

# Heuristic to identify human-readable UI strings when exporting JS literals
RE_VIETNAMESE_OR_TEXT = re.compile(
    r"[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ"
    r"ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ]"
)
RE_TECHNICAL_TOKEN = re.compile(
    r"^(?:[a-zA-Z0-9_./:@#?=&+*^$%!-]+)$"
)
RE_HTML_TAG = re.compile(r"<[^>]+>")


@dataclass
class ExtractedString:
    file: str
    location: str
    text: str
    kind: str  # "rulepack" | "cards" | "html" | "js" | "markdown"
    export_to_txt: bool = True


@dataclass
class Violation:
    rule: str
    file: str
    location: str
    match: str
    snippet: str


class SidepanelHTMLParser(HTMLParser):
    """Extract visible text nodes and user-facing attributes from HTML."""

    ATTRS = ("placeholder", "title", "aria-label", "alt")

    def __init__(self, rel_path: str) -> None:
        super().__init__(convert_charrefs=True)
        self.rel_path = rel_path
        self.items: List[ExtractedString] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        if tag_l in ("script", "style"):
            self._skip_depth += 1
            return
        line, _ = self.getpos()
        for attr_name, attr_val in attrs:
            if attr_name.lower() in self.ATTRS and attr_val:
                cleaned = " ".join(attr_val.split()).strip()
                if cleaned:
                    self.items.append(
                        ExtractedString(
                            file=self.rel_path,
                            location=f"L{line}@{tag_l}.{attr_name}",
                            text=cleaned,
                            kind="html",
                        )
                    )

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in ("script", "style") and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        cleaned = " ".join(data.split()).strip()
        if cleaned:
            line, _ = self.getpos()
            self.items.append(
                ExtractedString(
                    file=self.rel_path,
                    location=f"L{line}:text",
                    text=cleaned,
                    kind="html",
                )
            )


def walk_json_strings(
    obj: Any,
    rel_path: str,
    prefix: str,
    kind: str,
    skip_keys: Tuple[str, ...] = (),
) -> Iterable[ExtractedString]:
    """Recursively yield all non-empty string values from a JSON structure."""
    if isinstance(obj, str):
        val = obj.strip()
        if val:
            yield ExtractedString(file=rel_path, location=prefix, text=val, kind=kind)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            yield from walk_json_strings(
                item, rel_path, f"{prefix}[{idx}]", kind, skip_keys=skip_keys
            )
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in skip_keys:
                continue
            child = f"{prefix}.{k}" if prefix else k
            yield from walk_json_strings(v, rel_path, child, kind, skip_keys=skip_keys)


def extract_rulepack(root: Path) -> Tuple[List[ExtractedString], List[str]]:
    rel = "rulepacks/vn-2026/rulepack.json"
    path = root / rel
    if not path.is_file():
        return [], []
    data = json.loads(path.read_text(encoding="utf-8"))
    out: List[ExtractedString] = []
    for key in RULEPACK_TOP_TEXT_KEYS:
        if key in data:
            out.extend(walk_json_strings(data[key], rel, key, "rulepack"))
    for idx, rule in enumerate(data.get("rules", [])):
        rule_id = rule.get("id", f"rules[{idx}]")
        for key in RULE_TEXT_KEYS:
            if key in rule:
                out.extend(
                    walk_json_strings(rule[key], rel, f"{rule_id}.{key}", "rulepack")
                )
        for lb_idx, lb in enumerate(rule.get("legalBasis", [])):
            if not isinstance(lb, dict):
                continue
            for key in LEGAL_BASIS_TEXT_KEYS:
                if key in lb and lb[key]:
                    out.extend(
                        walk_json_strings(
                            lb[key],
                            rel,
                            f"{rule_id}.legalBasis[{lb_idx}].{key}",
                            "rulepack",
                        )
                    )
    return out, [rel]


def extract_legal_rule_cards(root: Path) -> Tuple[List[ExtractedString], List[str]]:
    rel = "rulepacks/vn-2026/legal_rule_cards_v2.json"
    path = root / rel
    if not path.is_file():
        return [], []
    data = json.loads(path.read_text(encoding="utf-8"))
    # Skip verbatim legal quotes to match Gate 6 legal citation policy
    skip_keys = ("quote", "verbatimQuote", "verbatimText", "sourceQuote", "rawQuote")
    out = list(walk_json_strings(data, rel, "cards", "cards", skip_keys=skip_keys))
    return out, [rel]


def extract_html(root: Path) -> Tuple[List[ExtractedString], List[str]]:
    rel = "sidepanel/index.html"
    path = root / rel
    if not path.is_file():
        return [], []
    parser = SidepanelHTMLParser(rel)
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.items, [rel]


def _decode_js_escapes(raw: str) -> str:
    """Decode common JS string escape sequences safely."""
    def _repl(match: re.Match[str]) -> str:
        seq = match.group(0)
        if seq == r"\n":
            return "\n"
        if seq == r"\r":
            return "\r"
        if seq == r"\t":
            return "\t"
        if seq == r"\\":
            return "\\"
        if seq in (r"\'", r'\"', r"\`"):
            return seq[1]
        if seq.startswith(r"\u{") and seq.endswith("}"):
            try:
                return chr(int(seq[3:-1], 16))
            except ValueError:
                return seq
        if seq.startswith(r"\u") and len(seq) == 6:
            try:
                return chr(int(seq[2:], 16))
            except ValueError:
                return seq
        return seq

    return re.sub(
        r"\\(?:u\{[0-9a-fA-F]+\}|u[0-9a-fA-F]{4}|[nrt\\'\"`])",
        _repl,
        raw,
    )


def _strip_template_expressions(text: str) -> str:
    """Replace JS template literal ${...} interpolations with a neutral space."""
    out: List[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "$" and i + 1 < n and text[i + 1] == "{":
            depth = 1
            i += 2
            while i < n and depth > 0:
                ch = text[i]
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                elif ch in ("'", '"', "`"):
                    q = ch
                    i += 1
                    while i < n and text[i] != q:
                        if text[i] == "\\":
                            i += 1
                        i += 1
                i += 1
            out.append(" ")
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def _is_human_ui_text(text: str) -> bool:
    """Determine if a JS literal looks like user-facing prose for --export-txt."""
    stripped = RE_HTML_TAG.sub(" ", text)
    stripped = " ".join(stripped.split()).strip()
    if len(stripped) < 4:
        return False
    if RE_VIETNAMESE_OR_TEXT.search(stripped):
        return True
    if " " in stripped and not RE_TECHNICAL_TOKEN.match(stripped):
        # Skip CSS style blocks or pure code fragments
        if "{" in stripped and "}" in stripped and ":" in stripped and ";" in stripped:
            return False
        if stripped.startswith(("<!DOCTYPE", "<html", "<!--")):
            return False
        return True
    return False


def extract_js_literals(root: Path, rel: str) -> Tuple[List[ExtractedString], List[str]]:
    path = root / rel
    if not path.is_file():
        return [], []
    src = path.read_text(encoding="utf-8")
    out: List[ExtractedString] = []
    n = len(src)
    i = 0
    line = 1
    prev_non_ws = ""

    while i < n:
        ch = src[i]
        if ch == "\n":
            line += 1
            i += 1
            continue

        # Single-line comment
        if ch == "/" and i + 1 < n and src[i + 1] == "/":
            end = src.find("\n", i + 2)
            if end == -1:
                break
            i = end
            continue

        # Multi-line comment
        if ch == "/" and i + 1 < n and src[i + 1] == "*":
            end = src.find("*/", i + 2)
            if end == -1:
                break
            line += src.count("\n", i, end + 2)
            i = end + 2
            continue

        # Regex literal heuristic (avoid swallowing quotes inside regexes)
        if ch == "/" and prev_non_ws in ("", "(", "=", ",", ":", "[", "!", "&", "|", "?", "{", ";", "\n", "return"):
            j = i + 1
            in_class = False
            closed = False
            while j < n and src[j] != "\n":
                c = src[j]
                if c == "\\":
                    j += 2
                    continue
                if c == "[":
                    in_class = True
                elif c == "]":
                    in_class = False
                elif c == "/" and not in_class:
                    closed = True
                    j += 1
                    while j < n and src[j].isalpha():
                        j += 1
                    break
                j += 1
            if closed:
                i = j
                prev_non_ws = "/"
                continue

        # String or template literal
        if ch in ("'", '"', "`"):
            quote = ch
            start_line = line
            i += 1
            buf: List[str] = []
            while i < n:
                c = src[i]
                if c == "\\":
                    if i + 1 < n:
                        buf.append(c)
                        buf.append(src[i + 1])
                        if src[i + 1] == "\n":
                            line += 1
                        i += 2
                        continue
                if quote == "`" and c == "$" and i + 1 < n and src[i + 1] == "{":
                    # Capture balanced interpolation so outer template stays intact
                    depth = 1
                    buf.append("${")
                    i += 2
                    while i < n and depth > 0:
                        cc = src[i]
                        if cc == "\n":
                            line += 1
                        elif cc == "{":
                            depth += 1
                        elif cc == "}":
                            depth -= 1
                        elif cc in ("'", '"', "`"):
                            iq = cc
                            buf.append(cc)
                            i += 1
                            while i < n and src[i] != iq:
                                if src[i] == "\\":
                                    buf.append(src[i])
                                    if i + 1 < n:
                                        buf.append(src[i + 1])
                                        if src[i + 1] == "\n":
                                            line += 1
                                        i += 2
                                        continue
                                if src[i] == "\n":
                                    line += 1
                                buf.append(src[i])
                                i += 1
                            if i < n:
                                buf.append(src[i])
                            i += 1
                            continue
                        buf.append(cc)
                        i += 1
                    continue
                if c == quote:
                    i += 1
                    break
                if c == "\n":
                    line += 1
                buf.append(c)
                i += 1

            raw_val = "".join(buf)
            decoded = _decode_js_escapes(raw_val)
            if quote == "`":
                decoded = _strip_template_expressions(decoded)
            cleaned = decoded.strip()
            if cleaned:
                export_ok = _is_human_ui_text(cleaned)
                # For codefix-generator code/config templates, still check Gate 6 strictly,
                # and export only clean plain-text UI labels (not raw HTML/CSS/Nginx snippets).
                if rel == "engine/codefix-generator.js" and (
                    ("<" in cleaned and ">" in cleaned)
                    or cleaned.startswith("# ")
                    or "server {" in cleaned
                ):
                    export_ok = False
                if rel == "engine/report-exporter.js" and (
                    "<!DOCTYPE" in cleaned or "<style>" in cleaned or "<html" in cleaned
                ):
                    export_ok = False
                out.append(
                    ExtractedString(
                        file=rel,
                        location=f"L{start_line}",
                        text=cleaned,
                        kind="js",
                        export_to_txt=export_ok,
                    )
                )
            prev_non_ws = quote
            continue

        if not ch.isspace():
            prev_non_ws = ch
        i += 1

    return out, [rel]


def extract_markdown_files(root: Path) -> Tuple[List[ExtractedString], List[str]]:
    md_paths: List[Path] = []
    for name in ("README.md", "PRIVACY.md"):
        p = root / name
        if p.is_file():
            md_paths.append(p)
    docs_dir = root / "docs"
    if docs_dir.is_dir():
        for p in sorted(docs_dir.glob("*.md")):
            if p.is_file():
                md_paths.append(p)

    out: List[ExtractedString] = []
    scanned: List[str] = []
    for p in md_paths:
        rel = p.relative_to(root).as_posix()
        scanned.append(rel)
        for idx, raw_line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            stripped = raw_line.strip()
            if not stripped:
                continue
            out.append(
                ExtractedString(
                    file=rel,
                    location=f"L{idx}",
                    text=stripped,
                    kind="markdown",
                    # Markdown deliverables are scanned directly by Gate 6 rules and
                    # audited natively as .md files; omit raw MD syntax from plain UI .txt export.
                    export_to_txt=False,
                )
            )
    return out, scanned


def _make_snippet(text: str, start: int, end: int, radius: int = 35) -> str:
    s = max(0, start - radius)
    e = min(len(text), end + radius)
    return " ".join(text[s:e].split())


def check_item(item: ExtractedString) -> List[Violation]:
    violations: List[Violation] = []
    text = item.text

    # 1. Em dash & spaced en dash
    for m in RE_EM_DASH.finditer(text):
        violations.append(
            Violation(
                rule="G6_EM_DASH",
                file=item.file,
                location=item.location,
                match="\\u2014",
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )
    for m in RE_SPACED_EN_DASH.finditer(text):
        violations.append(
            Violation(
                rule="G6_SPACED_EN_DASH",
                file=item.file,
                location=item.location,
                match=" \\u2013 ",
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )

    # 2. Unicode Emojis
    for m in RE_EMOJI.finditer(text):
        violations.append(
            Violation(
                rule="G6_EMOJI",
                file=item.file,
                location=item.location,
                match=repr(m.group(0)),
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )

    # 3. Accusatory wording
    for m in RE_ACCUSATORY.finditer(text):
        # Allow explicit changelog/meta-rule sentences in docs/*.md describing
        # the removal of accusatory wording itself.
        if item.kind == "markdown" and item.file.startswith("docs/"):
            if RE_DOC_META_ACCUSATORY_PROHIBITION.search(text):
                continue
        violations.append(
            Violation(
                rule="G6_ACCUSATORY_WORDING",
                file=item.file,
                location=item.location,
                match=m.group(0),
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )

    # 4. Dissolved agencies (excluding historical legal document codes like VBHN-BTTTT)
    scrubbed_doc_codes = RE_HISTORICAL_BTTTT_CODE.sub(" ", text)
    for m in RE_DISSOLVED_AGENCY.finditer(scrubbed_doc_codes):
        violations.append(
            Violation(
                rule="G6_DISSOLVED_AGENCY",
                file=item.file,
                location=item.location,
                match=m.group(0),
                snippet=_make_snippet(scrubbed_doc_codes, m.start(), m.end()),
            )
        )

    # 5. AI UTM / ChatGPT share URLs
    for m in RE_AI_UTM.finditer(text):
        violations.append(
            Violation(
                rule="G6_AI_UTM_OR_URL",
                file=item.file,
                location=item.location,
                match=m.group(0),
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )

    # 6. Local filesystem paths
    for m in RE_LOCAL_PATH.finditer(text):
        violations.append(
            Violation(
                rule="G6_LOCAL_SYSTEM_PATH",
                file=item.file,
                location=item.location,
                match=m.group(0),
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )

    # 7. Unfilled placeholders
    for m in RE_PLACEHOLDER.finditer(text):
        violations.append(
            Violation(
                rule="G6_UNFILLED_PLACEHOLDER",
                file=item.file,
                location=item.location,
                match=m.group(0),
                snippet=_make_snippet(text, m.start(), m.end()),
            )
        )

    return violations


def collect_all(root: Path) -> Tuple[List[ExtractedString], List[str]]:
    items: List[ExtractedString] = []
    scanned: List[str] = []

    for fn in (extract_rulepack, extract_legal_rule_cards, extract_html):
        part, files = fn(root)
        items.extend(part)
        scanned.extend(files)

    js_targets = (
        "sidepanel/app.js",
        "engine/evaluator.js",
        "engine/report-exporter.js",
        "engine/codefix-generator.js",
    )
    for rel in js_targets:
        part, files = extract_js_literals(root, rel)
        items.extend(part)
        scanned.extend(files)

    md_items, md_files = extract_markdown_files(root)
    items.extend(md_items)
    scanned.extend(md_files)

    return items, scanned


def export_strings_txt(items: List[ExtractedString], out_path: Path) -> int:
    seen = set()
    lines: List[str] = []
    for item in items:
        if not item.export_to_txt:
            continue
        cleaned = RE_HTML_TAG.sub(" ", item.text) if item.kind == "js" else item.text
        one_line = " ".join(cleaned.split()).strip()
        if not one_line or one_line in seen:
            continue
        seen.add(one_line)
        lines.append(one_line)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return len(lines)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Gate 6 UI & Documentation Hygiene Validator."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Repository root directory (default: current directory).",
    )
    parser.add_argument(
        "--export-txt",
        default=None,
        help="Optional output path to export extracted user-facing strings (1 per line).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON report.",
    )
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"ERROR: Root directory not found: {root}", file=sys.stderr)
        return 2

    items, scanned = collect_all(root)
    violations: List[Violation] = []
    for item in items:
        violations.extend(check_item(item))

    exported_count = 0
    if args.export_txt:
        exported_count = export_strings_txt(items, Path(args.export_txt))

    status = "PASS" if not violations else "FAIL"
    report = {
        "status": status,
        "root": str(root),
        "filesScanned": scanned,
        "stringsExtracted": len(items),
        "exportedLines": exported_count if args.export_txt else None,
        "violationCount": len(violations),
        "violations": [asdict(v) for v in violations],
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"[GATE-6-UI] {status}: scanned {len(scanned)} files, "
            f"{len(items)} strings, {len(violations)} violations."
        )
        if args.export_txt:
            print(f"[GATE-6-UI] Exported {exported_count} unique strings to {args.export_txt}")
        for v in violations:
            print(
                f"  FAIL [{v.rule}] {v.file} ({v.location}) "
                f"match={v.match} | {v.snippet}"
            )

    return 0 if not violations else 1


if __name__ == "__main__":
    sys.exit(main())
