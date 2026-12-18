#!/usr/bin/env python3
"""Tách và đối chiếu Phụ lục địa bàn lương tối thiểu từ văn bản gốc (.docx).

Chỉ dùng thư viện chuẩn Python 3.
Đọc trực tiếp tệp .docx gốc của Nghị định 293/2025/NĐ-CP và Nghị định 399/2026/NĐ-CP,
trích xuất bảng mức lương tối thiểu (tháng, giờ), danh mục 34 tỉnh/thành phố và toàn bộ
đơn vị hành chính cấp xã (phường, xã, đặc khu) theo từng vùng, đối chiếu tổng số đơn vị
và xuất tệp JSON có phiên bản cùng báo cáo so sánh thay đổi giữa hai kỳ.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

RE_PROVINCE = re.compile(r"^(\d+)\.\s+(.+?)\s*$")
RE_BULLET = re.compile(r"^[-–•]\s*Vùng\s+(I|II|III|IV)\s*,\s*gồm\s+(.+?)\.?\s*$")
RE_REMAINDER = re.compile(r"^các\s+xã\s*,\s*phường(?:\s+và\s+đặc\s+khu|\s*,\s*đặc\s+khu)?\s+còn\s+lại$", re.I)

# Tách theo các cụm chuyển loại đơn vị hành chính: "các phường", "phường", "các xã", "xã", "các đặc khu", "đặc khu"
RE_TYPE_HEADER = re.compile(
    r"(?:^|[;,]\s*|\s+và\s+)(?:các\s+)?(phường|xã|đặc\s+khu)\s+",
    re.I,
)
RE_VND_INT = re.compile(r"[^\d]")


def nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def normalize_spaces(text: str) -> str:
    return re.sub(r"\s+", " ", nfc(text)).strip()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_vnd(raw: str) -> int:
    digits = RE_VND_INT.sub("", raw)
    if not digits:
        raise ValueError(f"Không trích được số tiền từ: {raw!r}")
    return int(digits)


def extract_docx_structure(path: Path) -> Tuple[List[List[str]], List[str]]:
    with zipfile.ZipFile(path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    body = root.find("w:body", NS)
    if body is None:
        raise ValueError(f"Tệp {path} không có w:body")

    tables = body.findall("w:tbl", NS)
    if len(tables) < 2:
        raise ValueError(f"Tệp {path} không đủ bảng mức lương tối thiểu (tìm thấy {len(tables)} bảng)")

    wage_rows: List[List[str]] = []
    for tr in tables[1].findall(".//w:tr", NS):
        cells = [
            normalize_spaces("".join(t.text or "" for t in tc.findall(".//w:t", NS)))
            for tc in tr.findall("./w:tc", NS)
        ]
        wage_rows.append(cells)

    paras: List[str] = []
    for p in body.findall("w:p", NS):
        txt = normalize_spaces("".join(t.text or "" for t in p.findall(".//w:t", NS)))
        if txt:
            paras.append(txt)

    return wage_rows, paras


def parse_wage_table(rows: List[List[str]]) -> Dict[str, Dict[str, int]]:
    wages: Dict[str, Dict[str, int]] = {}
    for row in rows[1:]:
        if len(row) < 3:
            continue
        m = re.match(r"^Vùng\s+(I|II|III|IV)$", row[0])
        if not m:
            continue
        region = m.group(1)
        wages[region] = {
            "monthlyVnd": parse_vnd(row[1]),
            "hourlyVnd": parse_vnd(row[2]),
        }
    if set(wages.keys()) != {"I", "II", "III", "IV"}:
        raise ValueError(f"Bảng lương tối thiểu không đủ 4 vùng: {list(wages.keys())}")
    return wages


# Hiệu đính minh bạch lỗi đánh máy rõ ràng trong tệp .docx gốc (giữ nguyên rawClause gốc, ghi log vào reconciliation)
SOURCE_ERRATA: Dict[str, Dict[str, List[str]]] = {
    "ND-293-2025": {
        "Tân Nhựt Bình Chánh": ["Tân Nhựt", "Bình Chánh"],
    },
    "ND-399-2026": {
        "Bìn h Tuyền": ["Bình Tuyền"],
        "Hạc T hành": ["Hạc Thành"],
        "Thới Hưn g": ["Thới Hưng"],
    },
}


def parse_unit_list(
    body_text: str,
    decree_code: str = "",
    errata_log: Optional[List[Dict[str, Any]]] = None,
) -> Tuple[bool, List[Dict[str, str]]]:
    """Phân tách phần mô tả sau 'gồm' thành cờ isRemainder và danh sách đơn vị hành chính."""
    cleaned = normalize_spaces(body_text).rstrip(".")
    if RE_REMAINDER.match(cleaned):
        return True, []

    matches = list(RE_TYPE_HEADER.finditer(cleaned))
    if not matches:
        raise ValueError(f"Không nhận diện được loại đơn vị hành chính (phường/xã/đặc khu) trong: {body_text!r}")

    errata_map = SOURCE_ERRATA.get(decree_code, {})
    units: List[Dict[str, str]] = []
    for idx, m in enumerate(matches):
        raw_type = normalize_spaces(m.group(1)).lower()
        unit_type = "dac_khu" if "đặc" in raw_type else ("phuong" if "phường" in raw_type else "xa")
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(cleaned)
        segment = cleaned[start:end].strip(" ,;.")
        if not segment:
            raise ValueError(f"Đoạn danh sách rỗng sau '{raw_type}' trong: {body_text!r}")

        # Tách theo dấu phẩy, dấu chấm phẩy, hoặc từ nối độc lập " và " (giữ nguyên tên như "Văn Miếu - Quốc Tử Giám")
        raw_items = re.split(r"\s*[,;]\s*|\s+và\s+", segment)
        for item in raw_items:
            name = normalize_spaces(item).strip(" ,;.")
            if not name:
                continue
            # Kiểm tra phòng thủ: không còn sót tiền tố "phường/xã/đặc khu" hoặc "và" đứng đầu
            if re.match(r"^(?:các\s+)?(?:phường|xã|đặc\s+khu)\b", name, re.I):
                raise ValueError(f"Tách sót tiền tố loại đơn vị tại {name!r} trong: {body_text!r}")
            if name in errata_map:
                fixed_names = errata_map[name]
                if errata_log is not None:
                    errata_log.append({"type": unit_type, "raw": name, "normalizedTo": fixed_names})
                for fn in fixed_names:
                    units.append({"type": unit_type, "name": fn})
            else:
                units.append({"type": unit_type, "name": name})

    if not units:
        raise ValueError(f"Không tách được đơn vị hành chính nào từ: {body_text!r}")
    return False, units


def parse_decree(
    docx_path: Path,
    decree_code: str,
    decree_number: str,
    effective_from: str,
    effective_to: Optional[str],
    special_zone_clause: str,
) -> Dict[str, Any]:
    wage_rows, paras = extract_docx_structure(docx_path)
    wages = parse_wage_table(wage_rows)

    try:
        appendix_idx = next(i for i, p in enumerate(paras) if p.upper() == "PHỤ LỤC")
    except StopIteration as exc:
        raise ValueError(f"Không tìm thấy tiêu đề PHỤ LỤC trong {docx_path}") from exc

    appendix_title = paras[appendix_idx + 1] if appendix_idx + 1 < len(paras) else ""
    body_lines = paras[appendix_idx + 2 :]

    provinces: List[Dict[str, Any]] = []
    current_province: Optional[Dict[str, Any]] = None
    unmatched_lines: List[str] = []
    applied_errata: List[Dict[str, Any]] = []

    for line in body_lines:
        m_prov = RE_PROVINCE.match(line)
        if m_prov:
            if current_province is not None:
                provinces.append(current_province)
            current_province = {
                "order": int(m_prov.group(1)),
                "name": m_prov.group(2),
                "defaultRegion": None,
                "defaultRegionRaw": None,
                "regions": [],
            }
            continue

        m_bullet = RE_BULLET.match(line)
        if m_bullet:
            if current_province is None:
                raise ValueError(f"Gặp dòng vùng trước khi có tỉnh/thành phố: {line!r}")
            region = m_bullet.group(1)
            desc = m_bullet.group(2)
            is_remainder, units = parse_unit_list(desc, decree_code=decree_code, errata_log=applied_errata)
            if is_remainder:
                if current_province["defaultRegion"] is not None:
                    raise ValueError(
                        f"Tỉnh {current_province['name']} có nhiều hơn một vùng 'còn lại': {line!r}"
                    )
                current_province["defaultRegion"] = region
                current_province["defaultRegionRaw"] = line
            else:
                current_province["regions"].append(
                    {
                        "region": region,
                        "unitCount": len(units),
                        "units": units,
                        "rawClause": line,
                    }
                )
            continue

        unmatched_lines.append(line)

    if current_province is not None:
        provinces.append(current_province)

    if unmatched_lines:
        raise ValueError(f"Có {len(unmatched_lines)} dòng không khớp mẫu trong Phụ lục: {unmatched_lines[:3]}")

    # Kiểm tra đối chiếu tính toàn vẹn
    expected_orders = list(range(1, len(provinces) + 1))
    actual_orders = [p["order"] for p in provinces]
    if actual_orders != expected_orders:
        raise ValueError(f"Số thứ tự tỉnh/thành phố không liên tục: {actual_orders}")

    total_explicit_units = 0
    counts_by_region = {"I": 0, "II": 0, "III": 0, "IV": 0}
    counts_by_type = {"phuong": 0, "xa": 0, "dac_khu": 0}
    duplicate_warnings: List[str] = []

    for prov in provinces:
        seen_in_prov: Dict[Tuple[str, str], str] = {}
        for r_block in prov["regions"]:
            reg = r_block["region"]
            counts_by_region[reg] += r_block["unitCount"]
            total_explicit_units += r_block["unitCount"]
            for u in r_block["units"]:
                counts_by_type[u["type"]] += 1
                key = (u["type"], u["name"].lower())
                if key in seen_in_prov:
                    duplicate_warnings.append(
                        f"{prov['name']}: trùng ({u['type']}, {u['name']}) giữa Vùng {seen_in_prov[key]} và Vùng {reg}"
                    )
                seen_in_prov[key] = reg

    return {
        "schemaVersion": "1.0.0",
        "decreeCode": decree_code,
        "decreeNumber": decree_number,
        "effectiveFrom": effective_from,
        "effectiveTo": effective_to,
        "sourceFile": docx_path.name,
        "sourceSha256": sha256_file(docx_path),
        "appendixTitle": appendix_title,
        "specialZoneHighestRegionClause": special_zone_clause,
        "minimumWages": wages,
        "reconciliation": {
            "provinceCount": len(provinces),
            "regionBulletCount": sum(
                len(p["regions"]) + (1 if p["defaultRegion"] else 0) for p in provinces
            ),
            "provincesWithDefaultRegion": sum(1 for p in provinces if p["defaultRegion"]),
            "totalExplicitUnits": total_explicit_units,
            "explicitUnitsByRegion": counts_by_region,
            "explicitUnitsByType": counts_by_type,
            "unmatchedLines": len(unmatched_lines),
            "duplicateWarnings": duplicate_warnings,
            "appliedSourceErrata": applied_errata,
        },
        "provinces": provinces,
    }


def strip_province_prefix(name: str) -> str:
    return re.sub(r"^(?:Thành phố|Tỉnh)\s+", "", normalize_spaces(name), flags=re.I)


def norm_vi_key(text: str) -> str:
    """Chuẩn hóa nhẹ vị trí dấu thanh kiểu cũ/mới (oà/òa, uỷ/ủy...) chỉ để so khớp diff."""
    s = normalize_spaces(text).lower()
    replacements = [
        ("oà", "òa"), ("oá", "óa"), ("oả", "ỏa"), ("oã", "õa"), ("oạ", "ọa"),
        ("oè", "òe"), ("oé", "óe"), ("oẻ", "ỏe"), ("oẽ", "õe"), ("oẹ", "ọe"),
        ("uỳ", "ùy"), ("uý", "úy"), ("uỷ", "ủy"), ("uỹ", "ũy"), ("uỵ", "ụy"),
    ]
    for old, new in replacements:
        s = s.replace(old, new)
    return s


def fmt_vnd(amount: int) -> str:
    return f"{amount:,}".replace(",", ".")


def index_province_units(data: Dict[str, Any]) -> Dict[str, Dict[Tuple[str, str], Tuple[str, str]]]:
    """Trả về map coreProvinceName -> {(type, normName): (displayName, region)}."""
    out: Dict[str, Dict[Tuple[str, str], Tuple[str, str]]] = {}
    for p in data["provinces"]:
        pmap: Dict[Tuple[str, str], Tuple[str, str]] = {}
        for rb in p["regions"]:
            for u in rb["units"]:
                pmap[(u["type"], norm_vi_key(u["name"]))] = (u["name"], rb["region"])
        out[strip_province_prefix(p["name"])] = pmap
    return out


def build_diff_report(d293: Dict[str, Any], d399: Dict[str, Any]) -> str:
    r293 = d293["reconciliation"]
    r399 = d399["reconciliation"]
    p293 = {strip_province_prefix(p["name"]): p for p in d293["provinces"]}
    p399 = {strip_province_prefix(p["name"]): p for p in d399["provinces"]}

    idx293 = index_province_units(d293)
    idx399 = index_province_units(d399)

    renamed_provinces: List[str] = []
    changed_provinces: List[str] = []
    lines: List[str] = [
        "# Đối chiếu Phụ lục địa bàn lương tối thiểu: NĐ 293/2025/NĐ-CP và NĐ 399/2026/NĐ-CP",
        "",
        "Báo cáo tự động sinh từ `scripts/tach_dia_ban_luong_toi_thieu.py` trên bản `.docx` gốc trong kho Drive `Văn bản pháp luật/16_Lao động và việc làm`.",
        "",
        "## 1. Bảng mức lương tối thiểu và đối chiếu tổng số đơn vị",
        "",
        "| Chỉ tiêu | NĐ 293/2025/NĐ-CP (01/01/2026 đến 31/12/2026) | NĐ 399/2026/NĐ-CP (từ 01/01/2027) |",
        "|---|---|---|",
        f"| Vùng I (tháng / giờ) | {fmt_vnd(d293['minimumWages']['I']['monthlyVnd'])} / {fmt_vnd(d293['minimumWages']['I']['hourlyVnd'])} đồng | {fmt_vnd(d399['minimumWages']['I']['monthlyVnd'])} / {fmt_vnd(d399['minimumWages']['I']['hourlyVnd'])} đồng |",
        f"| Vùng II (tháng / giờ) | {fmt_vnd(d293['minimumWages']['II']['monthlyVnd'])} / {fmt_vnd(d293['minimumWages']['II']['hourlyVnd'])} đồng | {fmt_vnd(d399['minimumWages']['II']['monthlyVnd'])} / {fmt_vnd(d399['minimumWages']['II']['hourlyVnd'])} đồng |",
        f"| Vùng III (tháng / giờ) | {fmt_vnd(d293['minimumWages']['III']['monthlyVnd'])} / {fmt_vnd(d293['minimumWages']['III']['hourlyVnd'])} đồng | {fmt_vnd(d399['minimumWages']['III']['monthlyVnd'])} / {fmt_vnd(d399['minimumWages']['III']['hourlyVnd'])} đồng |",
        f"| Vùng IV (tháng / giờ) | {fmt_vnd(d293['minimumWages']['IV']['monthlyVnd'])} / {fmt_vnd(d293['minimumWages']['IV']['hourlyVnd'])} đồng | {fmt_vnd(d399['minimumWages']['IV']['monthlyVnd'])} / {fmt_vnd(d399['minimumWages']['IV']['hourlyVnd'])} đồng |",
        f"| Số tỉnh, thành phố trực thuộc Trung ương | {r293['provinceCount']} | {r399['provinceCount']} |",
        f"| Tổng số dòng phân vùng trong Phụ lục | {r293['regionBulletCount']} | {r399['regionBulletCount']} |",
        f"| Số tỉnh có vùng mặc định ('còn lại') | {r293['provincesWithDefaultRegion']} | {r399['provincesWithDefaultRegion']} |",
        f"| Tổng đơn vị hành chính liệt kê tường minh | {r293['totalExplicitUnits']} | {r399['totalExplicitUnits']} |",
        f"| Theo loại (phường / xã / đặc khu) | {r293['explicitUnitsByType']['phuong']} / {r293['explicitUnitsByType']['xa']} / {r293['explicitUnitsByType']['dac_khu']} | {r399['explicitUnitsByType']['phuong']} / {r399['explicitUnitsByType']['xa']} / {r399['explicitUnitsByType']['dac_khu']} |",
        f"| Theo vùng tường minh (I / II / III / IV) | {r293['explicitUnitsByRegion']['I']} / {r293['explicitUnitsByRegion']['II']} / {r293['explicitUnitsByRegion']['III']} / {r293['explicitUnitsByRegion']['IV']} | {r399['explicitUnitsByRegion']['I']} / {r399['explicitUnitsByRegion']['II']} / {r399['explicitUnitsByRegion']['III']} / {r399['explicitUnitsByRegion']['IV']} |",
        f"| Số dòng không khớp mẫu phân tách | {r293['unmatchedLines']} | {r399['unmatchedLines']} |",
        f"| Cảnh báo trùng đơn vị trong cùng tỉnh | {len(r293['duplicateWarnings'])} | {len(r399['duplicateWarnings'])} |",
        "",
        "## 2. Thay đổi tên gọi đơn vị hành chính cấp tỉnh và phân vùng từ 01/01/2027",
        "",
    ]

    detail_lines: List[str] = []
    for core_name, prov399 in p399.items():
        prov293 = p293.get(core_name)
        if prov293 and prov293["name"] != prov399["name"]:
            renamed_provinces.append(f"{prov293['name']} -> {prov399['name']}")

        u293 = idx293.get(core_name, {})
        u399 = idx399.get(core_name, {})
        def293 = prov293["defaultRegion"] if prov293 else None
        def399 = prov399["defaultRegion"]

        diffs: List[str] = []
        if def293 != def399:
            diffs.append(f"Vùng mặc định ('còn lại'): Vùng {def293} -> Vùng {def399}")

        all_keys = sorted(set(u293.keys()) | set(u399.keys()))
        for k in all_keys:
            name_old, reg_old = u293.get(k, (None, def293))
            name_new, reg_new = u399.get(k, (None, def399))
            if reg_old != reg_new:
                disp = name_new or name_old or k[1]
                label = {"phuong": "Phường", "xa": "Xã", "dac_khu": "Đặc khu"}[k[0]]
                diffs.append(f"{label} {disp}: Vùng {reg_old} -> Vùng {reg_new}")

        if diffs:
            changed_provinces.append(prov399["name"])
            detail_lines.append(f"### {prov399['name']} ({len(diffs)} thay đổi phân vùng)")
            detail_lines.append("")
            for d in diffs:
                detail_lines.append(f"- {d}")
            detail_lines.append("")

    if renamed_provinces:
        lines.append(f"- **Thay đổi tên gọi cấp tỉnh ({len(renamed_provinces)}):** {', '.join(renamed_provinces)}.")
    lines.append(
        f"- **Số tỉnh/thành phố có thay đổi phân vùng lương tối thiểu:** **{len(changed_provinces)}/{r399['provinceCount']}**"
        + (f" ({', '.join(changed_provinces)})." if changed_provinces else ".")
    )
    lines.append("")
    lines.extend(detail_lines)

    lines.append("## 3. Hiệu đính minh bạch lỗi kỹ thuật của tệp `.docx` gốc")
    lines.append("")
    lines.append("Các trường hợp dưới đây là lỗi tách khoảng trắng hoặc thiếu dấu phẩy trong tệp `.docx` gốc (vẫn giữ nguyên nguyên văn ở trường `rawClause` của tệp JSON để kiểm toán):")
    lines.append("")
    for label, rec in [("NĐ 293/2025/NĐ-CP", r293), ("NĐ 399/2026/NĐ-CP", r399)]:
        for e in rec.get("appliedSourceErrata", []):
            lines.append(f"- **{label}**: `{e['raw']}` -> `{', '.join(e['normalizedTo'])}` (loại `{e['type']}`)")
    lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def verify_json_file(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    rec = data["reconciliation"]
    assert rec["provinceCount"] == len(data["provinces"]) == 34, f"Số tỉnh sai ở {path}: {rec['provinceCount']}"
    assert rec["unmatchedLines"] == 0, f"Có dòng lỗi ở {path}"
    assert set(data["minimumWages"].keys()) == {"I", "II", "III", "IV"}, f"Thiếu vùng lương ở {path}"
    actual_units = sum(rb["unitCount"] for p in data["provinces"] for rb in p["regions"])
    assert actual_units == rec["totalExplicitUnits"], f"Lệch tổng đơn vị ở {path}"
    assert len(rec["duplicateWarnings"]) == 0, f"Có trùng đơn vị ở {path}: {rec['duplicateWarnings']}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Tách và kiểm định Phụ lục địa bàn lương tối thiểu.")
    parser.add_argument("--nd293", type=Path, help="Đường dẫn tệp .docx NĐ 293/2025/NĐ-CP")
    parser.add_argument("--nd399", type=Path, help="Đường dẫn tệp .docx NĐ 399/2026/NĐ-CP")
    parser.add_argument("--out-dir", type=Path, default=Path("rulepacks/vn-2026/data"))
    parser.add_argument("--diff-report", type=Path, default=Path("docs/Doi_chieu_Phu_luc_dia_ban_ND293_va_ND399.md"))
    parser.add_argument("--verify-only", action="store_true", help="Chỉ kiểm định 02 tệp JSON đã xuất")
    args = parser.parse_args()

    out_293 = args.out_dir / "regions_nd_293_2025.json"
    out_399 = args.out_dir / "regions_nd_399_2026.json"

    if args.verify_only:
        verify_json_file(out_293)
        verify_json_file(out_399)
        print(f"OK: Đã kiểm định {out_293} và {out_399} (34 tỉnh/TP, 0 dòng sót, 0 trùng lặp).")
        return 0

    if not args.nd293 or not args.nd399:
        parser.error("Cần truyền --nd293 và --nd399 khi không dùng --verify-only")

    d293 = parse_decree(
        args.nd293,
        decree_code="ND-293-2025",
        decree_number="293/2025/NĐ-CP",
        effective_from="2026-01-01",
        effective_to="2026-12-31",
        special_zone_clause="khu công nghiệp, khu chế xuất, khu công nghệ cao, khu công nghệ số tập trung",
    )
    d399 = parse_decree(
        args.nd399,
        decree_code="ND-399-2026",
        decree_number="399/2026/NĐ-CP",
        effective_from="2027-01-01",
        effective_to=None,
        special_zone_clause="khu công nghiệp, khu chế xuất, khu công nghệ cao, khu công nghệ số tập trung, khu kinh tế đặc biệt, khu thương mại tự do, khu nông nghiệp ứng dụng công nghệ cao",
    )

    args.out_dir.mkdir(parents=True, exist_ok=True)
    args.diff_report.parent.mkdir(parents=True, exist_ok=True)

    out_293.write_text(json.dumps(d293, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    out_399.write_text(json.dumps(d399, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.diff_report.write_text(build_diff_report(d293, d399), encoding="utf-8")

    verify_json_file(out_293)
    verify_json_file(out_399)
    print(json.dumps({"nd293": d293["reconciliation"], "nd399": d399["reconciliation"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
