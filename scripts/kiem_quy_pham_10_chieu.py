#!/usr/bin/env python3
"""Bộ kiểm định tất định Phiếu quy phạm 10 chiều (kiem_quy_pham_10_chieu.py).

Không phụ thuộc thư viện ngoài (chỉ dùng thư viện chuẩn Python 3).
Thực hiện kiểm định toàn diện cho MONDAY Labor Contract Doctor:
  1. Kiểm lược đồ 10 chiều (T1 / T2), cấm trường lạ (additionalProperties = false), kiểm ngày ISO.
  2. Kiểm khóa trích dẫn đầy đủ số hiệu văn bản DOC_CODE:CITATION (cấm trích dẫn trần thiếu mã văn bản).
  3. Đối chiếu 100% đoạn trích nguyên văn (verbatimQuotes & penaltyBehaviorExact) theo đúng Điều nguồn
     trên kho trích xuất có khóa SHA-256 (legal_source_articles_core12.json) và trực tiếp trên tệp .docx gốc
     khi truyền --docx-dir.
  4. Kiểm trạng thái chế tài 5 giá trị (penaltyStatus), chủ thể mức phạt gốc (amountSubject),
     quy tắc nhân đôi mức phạt tổ chức theo khoản 1 Điều 7 NĐ 283/2026/NĐ-CP, các bậc số lượng NLĐ
     (headcountBands) và đối chiếu con số tiền phạt với nguyên văn điều khoản xử phạt.
  5. Kiểm bắt buộc definitionRef (>= 1 mục cho mọi Phiếu T2) và tối thiểu 03 phản ví dụ hợp pháp/Phiếu T2.
  6. Cấm cơ quan đã giải thể (Bộ/Sở/Phòng LĐ-TB&XH, Thanh tra Sở/Bộ LĐ-TB&XH, UBND cấp huyện...).
  7. Kiểm vệ sinh Cổng 6 (cấm gạch ngang dài U+2014, gạch nối cách hai bên, utm_source, đường dẫn máy cục bộ).
  8. Chế độ --self-test tự động cài 20 lỗi giả lập độc lập để kiểm chứng tỷ lệ bắt lỗi 20/20 (100%).
"""

from __future__ import annotations

import argparse
import copy
import datetime
import hashlib
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

ISO_DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
RULE_ID_RE = re.compile(r"^[A-ZĐ]+-[0-9]{2}[A-Z]?$")
CITATION_KEY_RE = re.compile(
    r"^([A-Z0-9-]+):(D[0-9]+[a-z]?)(?:\.K([0-9]+)(?:\.([A-Za-z0-9_-]+))?)?$"
)

VALID_GROUPS = {"A", "B", "C", "A/C", "D"}
VALID_TIERS = {"T1", "T2"}
VALID_LEVELS = {"RED", "YELLOW", "GRAY"}
VALID_PENALTY_STATUS = {
    "verified",
    "legacy-pending-replacement",
    "source-not-loaded",
    "no-provision-found",
    "no-penalty-decree",
}
ACTIVE_PENALTY_STATUSES = {"verified", "legacy-pending-replacement"}
NULL_PENALTY_STATUSES = {"source-not-loaded", "no-provision-found", "no-penalty-decree"}
VALID_AMOUNT_SUBJECT = {"individual", "org", "none"}
VALID_PENALTY_TIMING = {
    "khi_giao_ket",
    "khi_thuc_hien",
    "khi_giao_ket_hoac_thuc_hien",
    "khong_ap_dung",
}
VALID_CONDUCT_TIMING = {"ongoing", "completed", "mixed"}
VALID_REVIEW_ROLES = {"author", "blind_reviewer", "verifier"}
VALID_REVIEW_OUTCOMES = {"drafted", "approved", "changes_requested"}
VALID_COUNTER_OUTCOMES = {"no_alert", "downgrade_to_gray", "downgrade_to_yellow"}

VALID_PROFILE_INPUTS = {
    "documentType",
    "employerRegion",
    "jobQualification",
    "contractSequence",
    "employeeStatus",
    "employerType",
    "payForm",
    "workScheduleBasis",
    "socialInsuranceContext",
    "effectiveDate",
    "reviewDate",
    "signedDate",
    "affectedHeadcount",
}

# Theo khoản 1 Điều 7 Nghị định số 283/2026/NĐ-CP: mặc định toàn bộ Chương II, III, IV là mức phạt cá nhân,
# trừ các điều/khoản liệt kê dưới đây quy định trực tiếp mức phạt đối với tổ chức.
ND283_ORG_LEVEL_PREFIXES = (
    "ND-283-2026:D8",
    "ND-283-2026:D9",
    "ND-283-2026:D10.K3",
    "ND-283-2026:D19.K3",
    "ND-283-2026:D19.K4",
    "ND-283-2026:D19.K5",
    "ND-283-2026:D19.K6",
    "ND-283-2026:D36.K2",
    "ND-283-2026:D36.K4",
    "ND-283-2026:D37.K1",
    "ND-283-2026:D38.K1",
    "ND-283-2026:D38.K5",
    "ND-283-2026:D38.K6",
    "ND-283-2026:D38.K7",
    "ND-283-2026:D38.K8",
    "ND-283-2026:D42.K3",
    "ND-283-2026:D48.K6",
    "ND-283-2026:D48.K11",
    "ND-283-2026:D49",
    "ND-283-2026:D50.K1",
    "ND-283-2026:D50.K2",
    "ND-283-2026:D50.K3",
    "ND-283-2026:D50.K4",
    "ND-283-2026:D50.K5",
    "ND-283-2026:D50.K6",
    "ND-283-2026:D50.K7",
    "ND-283-2026:D50.K8",
    "ND-283-2026:D52.K1",
    "ND-283-2026:D52.K2",
    "ND-283-2026:D52.K3",
    "ND-283-2026:D52.K4",
    "ND-283-2026:D52.K5",
    "ND-283-2026:D52.K6",
    "ND-283-2026:D53.K4",
)

# Danh mục văn bản và điều khoản chuẩn trích xuất cho 12 quy tắc lõi Mốc 0.3
CORPUS_EXPORT_SPECS: Dict[str, Tuple[str, List[str]]] = {
    "BLLD-45-2019": (
        "01-BỘ LUẬT_45-2019-QH14_2019-11-20_Lao động_333670.docx",
        [
            "D2", "D3", "D13", "D14", "D15", "D16", "D17", "D18", "D20", "D21",
            "D22", "D24", "D25", "D26", "D27", "D33", "D49", "D50", "D51", "D90",
            "D91", "D93", "D95", "D96", "D97", "D102", "D104", "D115", "D117",
            "D124", "D127", "D129", "D148", "D149", "D151", "D177", "D212",
            "D213", "D214", "D220",
        ],
    ),
    "LUAT-52-2026": (
        "01-LUẬT_52-2026-QH16_2026-11-21_Sửa đổi Bộ luật Lao động, Luật Việc làm (hiệu lực từ 2027-03-01)_736662.docx",
        ["D1", "D6"],
    ),
    "LUAT-DN-67-VBHN-2025": (
        "01-LUẬT_67-VBHN-VPQH_2025-08-15_Doanh nghiệp (hợp nhất)_671127.docx",
        ["D4"],
    ),
    "TT-10-2020": (
        "03-TT_10-2020-TT-BLĐTBXH_2020-11-12_Hướng dẫn Bộ luật Lao động về nội dung hợp đồng lao động_454406.docx",
        ["D1", "D2", "D3", "D4", "D5", "D12"],
    ),
    "ND-145-2020": (
        "02-NĐ_145-2020-NĐ-CP_2020-12-14_Hướng dẫn Bộ luật Lao động về điều kiện và quan hệ lao động_459400.docx",
        ["D1", "D2", "D5", "D6", "D114"],
    ),
    "ND-129-2025": (
        "02-NĐ_129-2025-NĐ-CP_2025-06-11_Phân định thẩm quyền 2 cấp Bộ Nội vụ (hết hiệu lực từ 2027-03-01)_660603.docx",
        ["D1", "D2", "D80"],
    ),
    "ND-283-2026": (
        "02-NĐ_283-2026-NĐ-CP_2026-07-15_Xử phạt VPHC về lao động, BHXH, người lao động làm việc ở nước ngoài_642116.docx",
        [
            "D1", "D2", "D3", "D5", "D6", "D7", "D15", "D16", "D18", "D23",
            "D25", "D54", "D55", "D59", "D61", "D63", "D66", "D67",
        ],
    ),
    "ND-293-2025": (
        "02-NĐ_293-2025-NĐ-CP_2025-11-10_Mức lương tối thiểu người lao động (hết hiệu lực từ 2027-01-01)_665866.docx",
        ["D1", "D2", "D3", "D4", "D5"],
    ),
    "ND-399-2026": (
        "02-NĐ_399-2026-NĐ-CP_2026-11-02_Mức lương tối thiểu người lao động (hiệu lực từ 2027-01-01)_731671.docx",
        ["D1", "D2", "D3", "D4", "D5"],
    ),
}

# Cấm cơ quan đã giải thể và cấp hành chính đã bỏ trong thẩm quyền xử phạt
DISSOLVED_AGENCY_PATTERNS = [
    ("BO_LDTBXH", re.compile(r"Bộ\s+Lao\s+động\s*[-–]\s*Thương\s+binh\s+và\s+Xã\s+hội", re.I)),
    ("BO_LDTBXH_SHORT", re.compile(r"Bộ\s+LĐ\s*[-–]?\s*TB\s*&?\s*XH", re.I)),
    ("SO_LDTBXH", re.compile(r"Sở\s+Lao\s+động\s*[-–]\s*Thương\s+binh\s+và\s+Xã\s+hội", re.I)),
    ("SO_LDTBXH_SHORT", re.compile(r"Sở\s+LĐ\s*[-–]?\s*TB\s*&?\s*XH", re.I)),
    ("PHONG_LDTBXH", re.compile(r"Phòng\s+Lao\s+động\s*[-–]\s*Thương\s+binh\s+và\s+Xã\s+hội", re.I)),
    ("PHONG_LDTBXH_SHORT", re.compile(r"Phòng\s+LĐ\s*[-–]?\s*TB\s*&?\s*XH", re.I)),
    ("THANH_TRA_LDTBXH", re.compile(r"Thanh\s+tra\s+(?:Bộ|Sở)\s+Lao\s+động", re.I)),
    ("CHANH_THANH_TRA_SO", re.compile(r"Chánh\s+Thanh\s+tra\s+(?:Bộ|Sở)", re.I)),
    ("UBND_CAP_HUYEN", re.compile(r"(?:Ủy\s+ban\s+nhân\s+dân|UBND)\s+(?:cấp\s+huyện|quận|huyện|thị\s+xã)", re.I)),
    ("BO_TTTT", re.compile(r"(?:Bộ|Sở)\s+(?:Thông\s+tin\s+và\s+Truyền\s+thông|TT&TT)", re.I)),
    ("BO_KHDT", re.compile(r"Bộ\s+Kế\s+hoạch\s+và\s+Đầu\s+tư", re.I)),
]

HYGIENE_BAD_PATTERNS = [
    ("EM_DASH_U2014", re.compile(r"\u2014")),
    ("SPACED_EN_DASH", re.compile(r"[ \t]\u2013[ \t]")),
    ("UTM_SOURCE", re.compile(r"utm_source", re.I)),
    ("LOCAL_PATH", re.compile(r"(?:/home/antigravity|/Users/|C:\\Users\\|/tmp/)", re.I)),
    (
        "EMOJI",
        re.compile(
            "[\U0001F300-\U0001FAFF\u2600-\u27BF]"
        ),
    ),
]


def nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def normalize_spaces(text: str) -> str:
    return re.sub(r"\s+", " ", nfc(text)).strip()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def format_vnd_dots(amount: int) -> str:
    return f"{amount:,}".replace(",", ".")


def is_valid_iso_date(value: Any) -> bool:
    if not isinstance(value, str) or not ISO_DATE_RE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def parse_docx_articles(path: Path) -> Dict[str, str]:
    """Trích xuất nguyên văn từng Điều từ tệp .docx (gồm cả ô bảng trong Điều)."""
    with zipfile.ZipFile(path) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    body = root.find("w:body", NS)
    if body is None:
        raise ValueError(f"Tệp {path} không có w:body")

    blocks: List[str] = []
    for child in list(body):
        tag = child.tag.rsplit("}", 1)[-1]
        if tag == "p":
            txt = normalize_spaces("".join(t.text or "" for t in child.findall(".//w:t", NS)))
            if txt:
                blocks.append(txt)
        elif tag == "tbl":
            for tr in child.findall(".//w:tr", NS):
                for tc in tr.findall("./w:tc", NS):
                    txt = normalize_spaces("".join(t.text or "" for t in tc.findall(".//w:t", NS)))
                    if txt:
                        blocks.append(txt)

    articles: Dict[str, List[str]] = {}
    current_art: Optional[str] = None
    for line in blocks:
        if re.match(r"^(?:PHỤ LỤC|Phụ lục)\b", line):
            break
        if re.match(r"^(?:Chương|Mục)\s+[IVXLCDM0-9]+\b", line):
            continue
        if re.match(
            r"^(?:Nơi nhận:|TM\.\s*CHÍNH PHỦ|CHỦ TỊCH QUỐC HỘI|KT\.\s*BỘ TRƯỞNG|BỘ TRƯỞNG)\b",
            line,
        ):
            if articles:
                break
            continue
        m = re.match(r"^Điều\s+([0-9]+[a-z]?)\.\s*(.*)$", line)
        if m:
            current_art = f"D{m.group(1)}"
            articles.setdefault(current_art, []).append(line)
        elif current_art is not None:
            articles[current_art].append(line)

    return {k: "\n".join(v) for k, v in articles.items()}


def export_source_corpus(docx_dir: Path, out_path: Path) -> int:
    documents: Dict[str, Any] = {}
    total_articles = 0
    for doc_code, (filename, wanted_articles) in CORPUS_EXPORT_SPECS.items():
        fpath = docx_dir / filename
        if not fpath.is_file():
            print(f"ERROR: Không tìm thấy tệp gốc {fpath}", file=sys.stderr)
            return 2
        parsed = parse_docx_articles(fpath)
        selected: Dict[str, str] = {}
        for art_key in wanted_articles:
            if art_key not in parsed:
                print(f"ERROR: Không tìm thấy {art_key} trong {filename}", file=sys.stderr)
                return 2
            selected[art_key] = parsed[art_key]
            total_articles += 1
        documents[doc_code] = {
            "sourceFile": filename,
            "sha256": sha256_file(fpath),
            "bytes": fpath.stat().st_size,
            "articleCount": len(selected),
            "articles": selected,
        }

    payload = {
        "schemaVersion": "1.0.0",
        "generatedDate": "2026-12-18",
        "description": "Kho trích xuất nguyên văn cấp Điều có khóa SHA-256 từ các tệp .docx gốc trong kho Google Drive 16_Lao động và việc làm và 07_Doanh nghiệp và đầu tư (phục vụ kiểm định 10 chiều Mốc 0.3).",
        "documentCount": len(documents),
        "totalArticleCount": total_articles,
        "documents": documents,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"[CORPUS-EXPORT] Đã xuất {total_articles} Điều từ {len(documents)} văn bản gốc vào {out_path}."
    )
    return 0


def expected_nd283_amount_subject(penalty_citation: str) -> str:
    for prefix in ND283_ORG_LEVEL_PREFIXES:
        if penalty_citation == prefix or penalty_citation.startswith(prefix + "."):
            return "org"
    return "individual"


def check_exact_keys(
    obj: Any,
    required: Set[str],
    optional: Set[str],
    ctx: str,
    errors: List[str],
) -> bool:
    if not isinstance(obj, dict):
        errors.append(f"{ctx}: Phải là object JSON.")
        return False
    allowed = required | optional
    missing = sorted(required - set(obj.keys()))
    extra = sorted(set(obj.keys()) - allowed)
    if missing:
        errors.append(f"{ctx}: Thiếu trường bắt buộc: {missing}")
    if extra:
        errors.append(f"{ctx}: Chứa trường lạ ngoài schema (additionalProperties=false): {extra}")
    return not missing and not extra


def validate_citation_key(
    ckey: Any,
    ctx: str,
    corpus_docs: Dict[str, Any],
    errors: List[str],
) -> Optional[Tuple[str, str]]:
    if not isinstance(ckey, str):
        errors.append(f"{ctx}: citationKey phải là chuỗi, nhận được {type(ckey).__name__}.")
        return None
    m = CITATION_KEY_RE.match(ckey)
    if not m:
        errors.append(
            f"{ctx}: citationKey '{ckey}' sai định dạng bắt buộc DOC_CODE:D<dieu>[.K<khoan>[.<diem>]] (cấm trích dẫn thiếu mã văn bản)."
        )
        return None
    doc_code, art_key, _, point_key = m.group(1), m.group(2), m.group(3), m.group(4)
    if point_key and not re.match(r"^(?:dd|[a-z][0-9]?|[0-9]+)$", point_key):
        errors.append(f"{ctx}: Điểm '{point_key}' trong '{ckey}' không hợp lệ (điểm đ viết là dd).")
    if corpus_docs:
        if doc_code not in corpus_docs:
            errors.append(f"{ctx}: Mã văn bản '{doc_code}' trong '{ckey}' chưa đăng ký trong kho nguồn.")
            return (doc_code, art_key)
        articles = corpus_docs[doc_code].get("articles", {})
        if art_key not in articles:
            errors.append(
                f"{ctx}: Không tìm thấy '{art_key}' trong văn bản '{doc_code}' ({corpus_docs[doc_code].get('sourceFile')})."
            )
    return (doc_code, art_key)


def scan_text_hygiene_and_dissolved(
    text: str,
    ctx: str,
    is_verbatim_quote: bool,
    errors: List[str],
) -> None:
    for code, rx in HYGIENE_BAD_PATTERNS:
        if is_verbatim_quote and code in {"EM_DASH_U2014", "SPACED_EN_DASH"}:
            continue
        if rx.search(text):
            errors.append(f"{ctx}: Vi phạm vệ sinh Cổng 6 [{code}].")
    if not is_verbatim_quote:
        # Loại trừ số hiệu lịch sử hợp pháp "10/2020/TT-BLĐTBXH" trước khi quét tên cơ quan giải thể
        cleaned = text.replace("10/2020/TT-BLĐTBXH", "10/2020/TT")
        for code, rx in DISSOLVED_AGENCY_PATTERNS:
            if rx.search(cleaned):
                errors.append(
                    f"{ctx}: Chứa tên cơ quan đã giải thể hoặc cấp thẩm quyền đã bãi bỏ [{code}]: '{rx.search(cleaned).group(0)}'."  # type: ignore[union-attr]
                )


def validate_cards_payload(
    payload: Any,
    corpus_payload: Optional[Dict[str, Any]] = None,
    watchlist_ids: Optional[Set[str]] = None,
    docx_articles_cache: Optional[Dict[str, Dict[str, str]]] = None,
    require_blind_review: bool = False,
) -> List[str]:
    errors: List[str] = []
    if not check_exact_keys(
        payload,
        required={"schemaVersion", "packId", "asOfDate", "cards"},
        optional=set(),
        ctx="root",
        errors=errors,
    ):
        return errors

    if payload.get("schemaVersion") != "1.0.0":
        errors.append(f"root.schemaVersion: Phải bằng '1.0.0', nhận '{payload.get('schemaVersion')}'.")
    if not isinstance(payload.get("packId"), str) or len(payload["packId"]) < 3:
        errors.append("root.packId: Phải là chuỗi có độ dài >= 3.")
    if not is_valid_iso_date(payload.get("asOfDate")):
        errors.append(f"root.asOfDate: Ngày ISO không hợp lệ '{payload.get('asOfDate')}'.")
    if not isinstance(payload.get("cards"), list) or len(payload["cards"]) == 0:
        errors.append("root.cards: Phải là mảng không rỗng.")
        return errors

    corpus_docs: Dict[str, Any] = (corpus_payload or {}).get("documents", {})
    seen_rule_ids: Set[str] = set()

    for idx, card in enumerate(payload["cards"]):
        rid = card.get("ruleId", f"INDEX_{idx}") if isinstance(card, dict) else f"INDEX_{idx}"
        cctx = f"card[{rid}]"
        if not isinstance(card, dict):
            errors.append(f"{cctx}: Phải là object.")
            continue

        tier = card.get("tier")
        req_card_keys = {
            "ruleId",
            "title",
            "group",
            "tier",
            "maxInitialLevel",
            "reviewLog",
            "dim1_validity",
            "dim2_subject",
            "dim5_authority",
            "dim6_temporal",
            "dim7_technicalBoundary",
        }
        opt_card_keys = {
            "counterExamples",
            "dim3_conductPenaltyMap",
            "dim4_penaltyStatus",
            "dim8_territorial",
            "dim9_dualDateEvaluation",
            "dim10_conductTiming",
        }
        if tier == "T2":
            req_card_keys = req_card_keys | opt_card_keys
            opt_card_keys = set()

        check_exact_keys(card, req_card_keys, opt_card_keys, cctx, errors)

        # Kiểm định danh và phân nhóm
        if not isinstance(card.get("ruleId"), str) or not RULE_ID_RE.match(card["ruleId"]):
            errors.append(f"{cctx}.ruleId: Sai mẫu mã quy tắc '{card.get('ruleId')}'.")
        elif card["ruleId"] in seen_rule_ids:
            errors.append(f"{cctx}.ruleId: Mã quy tắc bị trùng lặp '{card['ruleId']}'.")
        else:
            seen_rule_ids.add(card["ruleId"])

        title = card.get("title")
        if not isinstance(title, str) or len(title.strip()) < 5:
            errors.append(f"{cctx}.title: Tiêu đề quá ngắn hoặc không hợp lệ.")
        else:
            scan_text_hygiene_and_dissolved(title, f"{cctx}.title", False, errors)

        group = card.get("group")
        if group not in VALID_GROUPS:
            errors.append(f"{cctx}.group: Giá trị '{group}' không thuộc {sorted(VALID_GROUPS)}.")
        if tier not in VALID_TIERS:
            errors.append(f"{cctx}.tier: Giá trị '{tier}' không thuộc {sorted(VALID_TIERS)}.")
        if group in {"A", "B", "C", "A/C"} and tier != "T2":
            errors.append(f"{cctx}.tier: Quy tắc nhóm '{group}' bắt buộc ở tầng T2.")

        max_level = card.get("maxInitialLevel")
        if max_level not in VALID_LEVELS:
            errors.append(f"{cctx}.maxInitialLevel: Giá trị '{max_level}' không hợp lệ.")
        elif max_level == "RED" and group != "A":
            errors.append(
                f"{cctx}.maxInitialLevel: Chỉ quy tắc nhóm 'A' mới được phép đặt maxInitialLevel='RED' (nhóm hiện tại='{group}')."
            )
        elif group == "D" and max_level != "GRAY":
            errors.append(f"{cctx}.maxInitialLevel: Quy tắc nhóm 'D' chỉ được phép ở mức 'GRAY'.")

        # reviewLog
        rlog = card.get("reviewLog")
        if not isinstance(rlog, list) or len(rlog) < 1:
            errors.append(f"{cctx}.reviewLog: Phải có ít nhất 01 bản ghi reviewLog.")
        else:
            has_blind_approved = False
            for r_i, entry in enumerate(rlog):
                rctx = f"{cctx}.reviewLog[{r_i}]"
                check_exact_keys(
                    entry,
                    required={"role", "agent", "date", "outcome", "criticalFindingsRemaining"},
                    optional={"disagreementsResolved", "notes"},
                    ctx=rctx,
                    errors=errors,
                )
                if isinstance(entry, dict):
                    if entry.get("role") not in VALID_REVIEW_ROLES:
                        errors.append(f"{rctx}.role: Không hợp lệ '{entry.get('role')}'.")
                    if not isinstance(entry.get("agent"), str) or len(entry["agent"].strip()) < 2:
                        errors.append(f"{rctx}.agent: Phải có tên tác tử >= 2 ký tự.")
                    if not is_valid_iso_date(entry.get("date")):
                        errors.append(f"{rctx}.date: Ngày ISO không hợp lệ '{entry.get('date')}'.")
                    if entry.get("outcome") not in VALID_REVIEW_OUTCOMES:
                        errors.append(f"{rctx}.outcome: Không hợp lệ '{entry.get('outcome')}'.")
                    cfr = entry.get("criticalFindingsRemaining")
                    if not isinstance(cfr, int) or isinstance(cfr, bool) or cfr < 0:
                        errors.append(f"{rctx}.criticalFindingsRemaining: Phải là số nguyên >= 0.")
                    if (
                        entry.get("role") == "blind_reviewer"
                        and entry.get("outcome") == "approved"
                        and cfr == 0
                    ):
                        has_blind_approved = True
                    if isinstance(entry.get("notes"), str):
                        scan_text_hygiene_and_dissolved(entry["notes"], f"{rctx}.notes", False, errors)
            if require_blind_review and tier == "T2" and not has_blind_approved:
                errors.append(
                    f"{cctx}.reviewLog: Chưa có bản ghi blind_reviewer approved với criticalFindingsRemaining=0."
                )

        # Chiều 1: dim1_validity
        dim1 = card.get("dim1_validity")
        if check_exact_keys(
            dim1,
            required={"primaryCitations", "verbatimQuotes", "hierarchyConflictNote"},
            optional={"amendedBy"},
            ctx=f"{cctx}.dim1_validity",
            errors=errors,
        ):
            pcits = dim1.get("primaryCitations")
            if not isinstance(pcits, list) or len(pcits) < 1:
                errors.append(f"{cctx}.dim1_validity.primaryCitations: Phải có >= 1 khóa trích dẫn.")
            else:
                for p_i, ck in enumerate(pcits):
                    validate_citation_key(
                        ck, f"{cctx}.dim1_validity.primaryCitations[{p_i}]", corpus_docs, errors
                    )

            for a_i, ack in enumerate(dim1.get("amendedBy", []) or []):
                validate_citation_key(
                    ack, f"{cctx}.dim1_validity.amendedBy[{a_i}]", corpus_docs, errors
                )

            hnote = dim1.get("hierarchyConflictNote")
            if not isinstance(hnote, str) or len(hnote.strip()) < 15:
                errors.append(f"{cctx}.dim1_validity.hierarchyConflictNote: Phải có thuyết minh >= 15 ký tự.")
            else:
                scan_text_hygiene_and_dissolved(
                    hnote, f"{cctx}.dim1_validity.hierarchyConflictNote", False, errors
                )

            vquotes = dim1.get("verbatimQuotes")
            if not isinstance(vquotes, list) or len(vquotes) < 1:
                errors.append(f"{cctx}.dim1_validity.verbatimQuotes: Phải có >= 1 đoạn trích nguyên văn.")
            else:
                for q_i, vq in enumerate(vquotes):
                    qctx = f"{cctx}.dim1_validity.verbatimQuotes[{q_i}]"
                    if not check_exact_keys(
                        vq,
                        required={"citationKey", "sourceFile", "quote"},
                        optional=set(),
                        ctx=qctx,
                        errors=errors,
                    ):
                        continue
                    parsed_ck = validate_citation_key(vq["citationKey"], f"{qctx}.citationKey", corpus_docs, errors)
                    sfile = vq.get("sourceFile")
                    quote = vq.get("quote")
                    if not isinstance(sfile, str) or len(sfile) < 3:
                        errors.append(f"{qctx}.sourceFile: Tên tệp nguồn không hợp lệ.")
                    if not isinstance(quote, str) or len(quote.strip()) < 10:
                        errors.append(f"{qctx}.quote: Đoạn trích nguyên văn phải >= 10 ký tự.")
                        continue
                    scan_text_hygiene_and_dissolved(quote, f"{qctx}.quote", True, errors)
                    if parsed_ck and corpus_docs and parsed_ck[0] in corpus_docs:
                        doc_code, art_key = parsed_ck
                        doc_meta = corpus_docs[doc_code]
                        expected_sfile = doc_meta["sourceFile"]
                        if sfile != expected_sfile:
                            errors.append(
                                f"{qctx}.sourceFile: Khóa '{vq['citationKey']}' thuộc tệp '{expected_sfile}', không khớp '{sfile}'."
                            )
                        art_text = doc_meta.get("articles", {}).get(art_key, "")
                        if art_text and normalize_spaces(quote) not in normalize_spaces(art_text):
                            errors.append(
                                f"{qctx}.quote: KHÔNG khớp nguyên văn trong {doc_code}:{art_key} ({expected_sfile})."
                            )
                        if docx_articles_cache and expected_sfile in docx_articles_cache:
                            live_art = docx_articles_cache[expected_sfile].get(art_key, "")
                            if not live_art or normalize_spaces(quote) not in normalize_spaces(live_art):
                                errors.append(
                                    f"{qctx}.quote: KHÔNG khớp trực tiếp trên tệp .docx gốc {expected_sfile} ({art_key})."
                                )

        # Chiều 2: dim2_subject
        dim2 = card.get("dim2_subject")
        if check_exact_keys(
            dim2,
            required={"coveredSubjects", "definitionRef", "exceptions"},
            optional=set(),
            ctx=f"{cctx}.dim2_subject",
            errors=errors,
        ):
            csubs = dim2.get("coveredSubjects")
            if not isinstance(csubs, list) or len(csubs) < 1:
                errors.append(f"{cctx}.dim2_subject.coveredSubjects: Phải có >= 1 đối tượng áp dụng.")
            else:
                for s_i, s_val in enumerate(csubs):
                    if not isinstance(s_val, str) or len(s_val.strip()) < 5:
                        errors.append(f"{cctx}.dim2_subject.coveredSubjects[{s_i}]: Chuỗi không hợp lệ.")
                    else:
                        scan_text_hygiene_and_dissolved(
                            s_val, f"{cctx}.dim2_subject.coveredSubjects[{s_i}]", False, errors
                        )

            drefs = dim2.get("definitionRef")
            if not isinstance(drefs, list) or (tier == "T2" and len(drefs) < 1):
                errors.append(
                    f"{cctx}.dim2_subject.definitionRef: Mọi Phiếu T2 bắt buộc có >= 1 mục definitionRef trỏ tới điều giải thích từ ngữ/khái niệm."
                )
            elif isinstance(drefs, list):
                for d_i, dr in enumerate(drefs):
                    dctx = f"{cctx}.dim2_subject.definitionRef[{d_i}]"
                    if check_exact_keys(
                        dr,
                        required={"term", "citationKey", "summary"},
                        optional=set(),
                        ctx=dctx,
                        errors=errors,
                    ):
                        validate_citation_key(dr["citationKey"], f"{dctx}.citationKey", corpus_docs, errors)
                        if not isinstance(dr.get("term"), str) or len(dr["term"].strip()) < 2:
                            errors.append(f"{dctx}.term: Tên thuật ngữ quá ngắn.")
                        if not isinstance(dr.get("summary"), str) or len(dr["summary"].strip()) < 10:
                            errors.append(f"{dctx}.summary: Tóm tắt định nghĩa phải >= 10 ký tự.")
                        else:
                            scan_text_hygiene_and_dissolved(dr["summary"], f"{dctx}.summary", False, errors)

            excs = dim2.get("exceptions")
            if not isinstance(excs, list):
                errors.append(f"{cctx}.dim2_subject.exceptions: Phải là mảng.")
            else:
                for e_i, ex in enumerate(excs):
                    ectx = f"{cctx}.dim2_subject.exceptions[{e_i}]"
                    if check_exact_keys(
                        ex,
                        required={"citationKey", "condition"},
                        optional=set(),
                        ctx=ectx,
                        errors=errors,
                    ):
                        validate_citation_key(ex["citationKey"], f"{ectx}.citationKey", corpus_docs, errors)
                        if not isinstance(ex.get("condition"), str) or len(ex["condition"].strip()) < 10:
                            errors.append(f"{ectx}.condition: Điều kiện ngoại lệ phải >= 10 ký tự.")
                        else:
                            scan_text_hygiene_and_dissolved(ex["condition"], f"{ectx}.condition", False, errors)

        # Chiều 3 & Chiều 4 (bắt buộc với T2)
        dim3 = card.get("dim3_conductPenaltyMap")
        dim4 = card.get("dim4_penaltyStatus")
        penalty_cit_parsed: Optional[Tuple[str, str]] = None
        penalty_cit_raw: Any = None

        if dim3 is not None:
            if check_exact_keys(
                dim3,
                required={
                    "conductDescription",
                    "penaltyTiming",
                    "penaltyBehaviorExact",
                    "invalidityRiskNote",
                },
                optional={"penaltyCitation"},
                ctx=f"{cctx}.dim3_conductPenaltyMap",
                errors=errors,
            ):
                for fld in ("conductDescription", "penaltyBehaviorExact", "invalidityRiskNote"):
                    val = dim3.get(fld)
                    if not isinstance(val, str) or len(val.strip()) < 10:
                        errors.append(f"{cctx}.dim3_conductPenaltyMap.{fld}: Chuỗi quá ngắn (< 10 ký tự).")
                    else:
                        scan_text_hygiene_and_dissolved(
                            val,
                            f"{cctx}.dim3_conductPenaltyMap.{fld}",
                            fld == "penaltyBehaviorExact",
                            errors,
                        )
                if dim3.get("penaltyTiming") not in VALID_PENALTY_TIMING:
                    errors.append(
                        f"{cctx}.dim3_conductPenaltyMap.penaltyTiming: Giá trị '{dim3.get('penaltyTiming')}' không hợp lệ."
                    )
                penalty_cit_raw = dim3.get("penaltyCitation")
                if penalty_cit_raw is not None:
                    penalty_cit_parsed = validate_citation_key(
                        penalty_cit_raw,
                        f"{cctx}.dim3_conductPenaltyMap.penaltyCitation",
                        corpus_docs,
                        errors,
                    )

        if dim4 is not None:
            if check_exact_keys(
                dim4,
                required={"penaltyStatus", "amountSubject", "hasHeadcountBands"},
                optional={
                    "penaltyIndividualVnd",
                    "penaltyOrgVnd",
                    "headcountBands",
                    "remedialMeasures",
                    "statusNote",
                },
                ctx=f"{cctx}.dim4_penaltyStatus",
                errors=errors,
            ):
                pstatus = dim4.get("penaltyStatus")
                asubj = dim4.get("amountSubject")
                hbands_flag = dim4.get("hasHeadcountBands")
                p_ind = dim4.get("penaltyIndividualVnd")
                p_org = dim4.get("penaltyOrgVnd")
                hbands = dim4.get("headcountBands", [])

                if pstatus not in VALID_PENALTY_STATUS:
                    errors.append(f"{cctx}.dim4_penaltyStatus.penaltyStatus: Không hợp lệ '{pstatus}'.")
                if asubj not in VALID_AMOUNT_SUBJECT:
                    errors.append(f"{cctx}.dim4_penaltyStatus.amountSubject: Không hợp lệ '{asubj}'.")
                if not isinstance(hbands_flag, bool):
                    errors.append(f"{cctx}.dim4_penaltyStatus.hasHeadcountBands: Phải là boolean.")
                if isinstance(dim4.get("statusNote"), str):
                    scan_text_hygiene_and_dissolved(
                        dim4["statusNote"], f"{cctx}.dim4_penaltyStatus.statusNote", False, errors
                    )
                for rm_i, rm in enumerate(dim4.get("remedialMeasures", []) or []):
                    if not isinstance(rm, str) or len(rm.strip()) < 10:
                        errors.append(f"{cctx}.dim4_penaltyStatus.remedialMeasures[{rm_i}]: Không hợp lệ.")
                    else:
                        scan_text_hygiene_and_dissolved(
                            rm, f"{cctx}.dim4_penaltyStatus.remedialMeasures[{rm_i}]", False, errors
                        )

                if pstatus in ACTIVE_PENALTY_STATUSES:
                    if not isinstance(penalty_cit_raw, str):
                        errors.append(
                            f"{cctx}: penaltyStatus='{pstatus}' bắt buộc phải có dim3_conductPenaltyMap.penaltyCitation khác null."
                        )
                    if dim3 and dim3.get("penaltyTiming") == "khong_ap_dung":
                        errors.append(
                            f"{cctx}: penaltyStatus='{pstatus}' không được để penaltyTiming='khong_ap_dung'."
                        )
                    if asubj not in {"individual", "org"}:
                        errors.append(
                            f"{cctx}.dim4_penaltyStatus.amountSubject: Khi penaltyStatus='{pstatus}', amountSubject phải là 'individual' hoặc 'org'."
                        )
                    if isinstance(penalty_cit_raw, str) and penalty_cit_raw.startswith("ND-283-2026:"):
                        exp_subj = expected_nd283_amount_subject(penalty_cit_raw)
                        if asubj != exp_subj:
                            errors.append(
                                f"{cctx}.dim4_penaltyStatus.amountSubject: Theo khoản 1 Điều 7 NĐ 283/2026/NĐ-CP, '{penalty_cit_raw}' bắt buộc có amountSubject='{exp_subj}', nhận '{asubj}'."
                            )
                    if isinstance(penalty_cit_raw, str) and penalty_cit_raw.startswith("ND-330-2026:"):
                        if asubj != "org":
                            errors.append(
                                f"{cctx}.dim4_penaltyStatus.amountSubject: Theo khoản 1 Điều 7 NĐ 330/2026/NĐ-CP, '{penalty_cit_raw}' bắt buộc có amountSubject='org'."
                            )

                    if (
                        not isinstance(p_ind, list)
                        or len(p_ind) != 2
                        or not all(isinstance(x, int) and not isinstance(x, bool) and x > 0 for x in p_ind)
                        or p_ind[0] > p_ind[1]
                    ):
                        errors.append(
                            f"{cctx}.dim4_penaltyStatus.penaltyIndividualVnd: Phải là cặp số nguyên dương [min, max] với min <= max."
                        )
                    if (
                        not isinstance(p_org, list)
                        or len(p_org) != 2
                        or not all(isinstance(x, int) and not isinstance(x, bool) and x > 0 for x in p_org)
                        or p_org[0] > p_org[1]
                    ):
                        errors.append(
                            f"{cctx}.dim4_penaltyStatus.penaltyOrgVnd: Phải là cặp số nguyên dương [min, max] với min <= max."
                        )
                    if isinstance(p_ind, list) and isinstance(p_org, list) and len(p_ind) == 2 and len(p_org) == 2:
                        if p_org[0] != 2 * p_ind[0] or p_org[1] != 2 * p_ind[1]:
                            errors.append(
                                f"{cctx}.dim4_penaltyStatus.penaltyOrgVnd: Vi phạm quy tắc tổ chức gấp 02 lần cá nhân ({p_org} != 2 x {p_ind})."
                            )

                    # Đối chiếu nguyên văn hành vi bị xử phạt và con số tiền phạt trong Điều xử phạt
                    penalty_art_text = ""
                    if penalty_cit_parsed and corpus_docs and penalty_cit_parsed[0] in corpus_docs:
                        p_doc, p_art = penalty_cit_parsed
                        penalty_art_text = normalize_spaces(
                            corpus_docs[p_doc].get("articles", {}).get(p_art, "")
                        )
                        if dim3 and pstatus == "verified" and penalty_art_text:
                            beh = normalize_spaces(dim3.get("penaltyBehaviorExact", ""))
                            if beh not in penalty_art_text:
                                errors.append(
                                    f"{cctx}.dim3_conductPenaltyMap.penaltyBehaviorExact: Cụm hành vi xử phạt KHÔNG khớp nguyên văn trong {p_doc}:{p_art}."
                                )

                    if hbands_flag is True:
                        if not isinstance(hbands, list) or len(hbands) < 2:
                            errors.append(
                                f"{cctx}.dim4_penaltyStatus.headcountBands: Khi hasHeadcountBands=true phải có >= 2 bậc phạt."
                            )
                        else:
                            prev_min = 0
                            for b_i, band_obj in enumerate(hbands):
                                bctx = f"{cctx}.dim4_penaltyStatus.headcountBands[{b_i}]"
                                if not check_exact_keys(
                                    band_obj,
                                    required={"band", "individualVnd", "orgVnd"},
                                    optional=set(),
                                    ctx=bctx,
                                    errors=errors,
                                ):
                                    continue
                                b_ind = band_obj["individualVnd"]
                                b_org = band_obj["orgVnd"]
                                if (
                                    not isinstance(b_ind, list)
                                    or len(b_ind) != 2
                                    or b_ind[0] <= 0
                                    or b_ind[0] > b_ind[1]
                                ):
                                    errors.append(f"{bctx}.individualVnd: Khung cá nhân không hợp lệ.")
                                    continue
                                if (
                                    not isinstance(b_org, list)
                                    or len(b_org) != 2
                                    or b_org[0] != 2 * b_ind[0]
                                    or b_org[1] != 2 * b_ind[1]
                                ):
                                    errors.append(
                                        f"{bctx}.orgVnd: Vi phạm quy tắc tổ chức bằng 02 lần cá nhân ({b_org} != 2 x {b_ind})."
                                    )
                                if b_ind[0] < prev_min:
                                    errors.append(f"{bctx}: Thứ tự bậc phạt không tăng dần.")
                                prev_min = b_ind[0]
                                if penalty_art_text:
                                    base_pair = b_ind if asubj == "individual" else b_org
                                    for amt in base_pair:
                                        if format_vnd_dots(amt) not in penalty_art_text:
                                            errors.append(
                                                f"{bctx}: Số tiền phạt '{format_vnd_dots(amt)}' không tìm thấy trong nguyên văn {penalty_cit_raw}."
                                            )
                            if (
                                isinstance(p_ind, list)
                                and len(p_ind) == 2
                                and isinstance(hbands[0].get("individualVnd"), list)
                                and isinstance(hbands[-1].get("individualVnd"), list)
                            ):
                                env = [hbands[0]["individualVnd"][0], hbands[-1]["individualVnd"][1]]
                                if p_ind != env:
                                    errors.append(
                                        f"{cctx}.dim4_penaltyStatus.penaltyIndividualVnd: Bao khung {p_ind} không khớp bậc đầu-bậc cuối {env}."
                                    )
                    elif hbands_flag is False:
                        if hbands:
                            errors.append(
                                f"{cctx}.dim4_penaltyStatus.headcountBands: Khi hasHeadcountBands=false thì headcountBands phải rỗng."
                            )
                        if penalty_art_text and isinstance(p_ind, list) and isinstance(p_org, list):
                            base_pair = p_ind if asubj == "individual" else p_org
                            for amt in base_pair:
                                if format_vnd_dots(amt) not in penalty_art_text:
                                    errors.append(
                                        f"{cctx}.dim4_penaltyStatus: Số tiền phạt '{format_vnd_dots(amt)}' không tìm thấy trong nguyên văn {penalty_cit_raw}."
                                    )

                elif pstatus in NULL_PENALTY_STATUSES:
                    if penalty_cit_raw is not None:
                        errors.append(
                            f"{cctx}: Khi penaltyStatus='{pstatus}', penaltyCitation phải là null."
                        )
                    if asubj != "none":
                        errors.append(
                            f"{cctx}.dim4_penaltyStatus.amountSubject: Khi penaltyStatus='{pstatus}', amountSubject bắt buộc là 'none'."
                        )
                    if hbands_flag is not False or hbands:
                        errors.append(
                            f"{cctx}.dim4_penaltyStatus.hasHeadcountBands: Khi penaltyStatus='{pstatus}', hasHeadcountBands phải là false và headcountBands rỗng."
                        )
                    if p_ind is not None or p_org is not None:
                        errors.append(
                            f"{cctx}.dim4_penaltyStatus: Khi penaltyStatus='{pstatus}', penaltyIndividualVnd và penaltyOrgVnd phải là null."
                        )

        # Chiều 5: dim5_authority
        dim5 = card.get("dim5_authority")
        if check_exact_keys(
            dim5,
            required={"currentAuthorities", "authorityCitations"},
            optional=set(),
            ctx=f"{cctx}.dim5_authority",
            errors=errors,
        ):
            cauths = dim5.get("currentAuthorities")
            if not isinstance(cauths, list) or len(cauths) < 1:
                errors.append(f"{cctx}.dim5_authority.currentAuthorities: Phải có >= 1 cơ quan có thẩm quyền.")
            else:
                for au_i, au in enumerate(cauths):
                    if not isinstance(au, str) or len(au.strip()) < 3:
                        errors.append(f"{cctx}.dim5_authority.currentAuthorities[{au_i}]: Chuỗi không hợp lệ.")
                    else:
                        scan_text_hygiene_and_dissolved(
                            au, f"{cctx}.dim5_authority.currentAuthorities[{au_i}]", False, errors
                        )

            acits = dim5.get("authorityCitations")
            if not isinstance(acits, list) or len(acits) < 1:
                errors.append(f"{cctx}.dim5_authority.authorityCitations: Phải có >= 1 khóa trích dẫn thẩm quyền.")
            else:
                for ac_i, ack in enumerate(acits):
                    validate_citation_key(
                        ack, f"{cctx}.dim5_authority.authorityCitations[{ac_i}]", corpus_docs, errors
                    )

        # Chiều 6: dim6_temporal
        dim6 = card.get("dim6_temporal")
        if check_exact_keys(
            dim6,
            required={"conductValidFrom", "validTo", "watchList"},
            optional={"penaltyValidFrom", "transitionalRule"},
            ctx=f"{cctx}.dim6_temporal",
            errors=errors,
        ):
            cvf = dim6.get("conductValidFrom")
            pvf = dim6.get("penaltyValidFrom")
            vto = dim6.get("validTo")
            if not is_valid_iso_date(cvf):
                errors.append(f"{cctx}.dim6_temporal.conductValidFrom: Ngày ISO không hợp lệ '{cvf}'.")
            if pvf is not None and not is_valid_iso_date(pvf):
                errors.append(f"{cctx}.dim6_temporal.penaltyValidFrom: Ngày ISO không hợp lệ '{pvf}'.")
            if vto is not None and not is_valid_iso_date(vto):
                errors.append(f"{cctx}.dim6_temporal.validTo: Ngày ISO không hợp lệ '{vto}'.")
            if is_valid_iso_date(cvf) and is_valid_iso_date(vto) and cvf > vto:
                errors.append(f"{cctx}.dim6_temporal: conductValidFrom ({cvf}) > validTo ({vto}).")

            if dim4 and dim4.get("penaltyStatus") in ACTIVE_PENALTY_STATUSES:
                if pvf is None:
                    errors.append(
                        f"{cctx}.dim6_temporal.penaltyValidFrom: Không được null khi penaltyStatus='{dim4.get('penaltyStatus')}'."
                    )
                elif isinstance(penalty_cit_raw, str) and penalty_cit_raw.startswith("ND-283-2026:"):
                    if pvf != "2026-09-10":
                        errors.append(
                            f"{cctx}.dim6_temporal.penaltyValidFrom: Hiệu lực NĐ 283/2026/NĐ-CP (khoản 1 Điều 66) bắt buộc là '2026-09-10', nhận '{pvf}'."
                        )
            elif dim4 and dim4.get("penaltyStatus") in NULL_PENALTY_STATUSES:
                if pvf is not None:
                    errors.append(
                        f"{cctx}.dim6_temporal.penaltyValidFrom: Phải là null khi penaltyStatus='{dim4.get('penaltyStatus')}'."
                    )

            trule = dim6.get("transitionalRule")
            if trule is not None:
                if not isinstance(trule, str) or len(trule.strip()) < 10:
                    errors.append(f"{cctx}.dim6_temporal.transitionalRule: Chuỗi quá ngắn.")
                else:
                    scan_text_hygiene_and_dissolved(
                        trule, f"{cctx}.dim6_temporal.transitionalRule", False, errors
                    )

            wlist = dim6.get("watchList")
            if not isinstance(wlist, list):
                errors.append(f"{cctx}.dim6_temporal.watchList: Phải là mảng.")
            elif watchlist_ids is not None:
                for w_i, wid in enumerate(wlist):
                    if not isinstance(wid, str) or wid not in watchlist_ids:
                        errors.append(
                            f"{cctx}.dim6_temporal.watchList[{w_i}]: Mã '{wid}' không tồn tại trong watchlist_manifest.json ({sorted(watchlist_ids)})."
                        )

        # Chiều 7: dim7_technicalBoundary
        dim7 = card.get("dim7_technicalBoundary")
        if check_exact_keys(
            dim7,
            required={
                "observableEvidence",
                "requiredProfileInputs",
                "nonObservableFactors",
                "requiresUserNumberConfirmation",
            },
            optional=set(),
            ctx=f"{cctx}.dim7_technicalBoundary",
            errors=errors,
        ):
            obse = dim7.get("observableEvidence")
            if not isinstance(obse, str) or len(obse.strip()) < 15:
                errors.append(f"{cctx}.dim7_technicalBoundary.observableEvidence: Phải >= 15 ký tự.")
            else:
                scan_text_hygiene_and_dissolved(
                    obse, f"{cctx}.dim7_technicalBoundary.observableEvidence", False, errors
                )
            rinputs = dim7.get("requiredProfileInputs")
            if not isinstance(rinputs, list):
                errors.append(f"{cctx}.dim7_technicalBoundary.requiredProfileInputs: Phải là mảng.")
            else:
                for ri_i, rfield in enumerate(rinputs):
                    if rfield not in VALID_PROFILE_INPUTS:
                        errors.append(
                            f"{cctx}.dim7_technicalBoundary.requiredProfileInputs[{ri_i}]: Biến hồ sơ '{rfield}' không thuộc danh mục chuẩn Mục 5.2."
                        )
            nofs = dim7.get("nonObservableFactors")
            if not isinstance(nofs, list):
                errors.append(f"{cctx}.dim7_technicalBoundary.nonObservableFactors: Phải là mảng.")
            else:
                for nf_i, nf in enumerate(nofs):
                    if not isinstance(nf, str) or len(nf.strip()) < 10:
                        errors.append(
                            f"{cctx}.dim7_technicalBoundary.nonObservableFactors[{nf_i}]: Phải >= 10 ký tự."
                        )
                    else:
                        scan_text_hygiene_and_dissolved(
                            nf, f"{cctx}.dim7_technicalBoundary.nonObservableFactors[{nf_i}]", False, errors
                        )
            runc = dim7.get("requiresUserNumberConfirmation")
            if not isinstance(runc, bool):
                errors.append(
                    f"{cctx}.dim7_technicalBoundary.requiresUserNumberConfirmation: Phải là boolean."
                )
            elif max_level == "RED" and runc is not True:
                errors.append(
                    f"{cctx}.dim7_technicalBoundary.requiresUserNumberConfirmation: Mọi quy tắc mở mức Đỏ (maxInitialLevel='RED') bắt buộc requiresUserNumberConfirmation=true theo Mục 5.3."
                )

        # Chiều 8: dim8_territorial
        dim8 = card.get("dim8_territorial")
        if dim8 is not None:
            if check_exact_keys(
                dim8,
                required={"appliesToForeignWorkers", "territorialNote"},
                optional=set(),
                ctx=f"{cctx}.dim8_territorial",
                errors=errors,
            ):
                if not isinstance(dim8.get("appliesToForeignWorkers"), bool):
                    errors.append(f"{cctx}.dim8_territorial.appliesToForeignWorkers: Phải là boolean.")
                tnote = dim8.get("territorialNote")
                if not isinstance(tnote, str) or len(tnote.strip()) < 15:
                    errors.append(f"{cctx}.dim8_territorial.territorialNote: Phải >= 15 ký tự.")
                else:
                    scan_text_hygiene_and_dissolved(
                        tnote, f"{cctx}.dim8_territorial.territorialNote", False, errors
                    )

        # Chiều 9: dim9_dualDateEvaluation
        dim9 = card.get("dim9_dualDateEvaluation")
        if dim9 is not None:
            if check_exact_keys(
                dim9,
                required={"hasUpcomingThresholdChange", "evaluationStrategy"},
                optional={"thresholdMilestones"},
                ctx=f"{cctx}.dim9_dualDateEvaluation",
                errors=errors,
            ):
                has_up = dim9.get("hasUpcomingThresholdChange")
                miles = dim9.get("thresholdMilestones", [])
                estrat = dim9.get("evaluationStrategy")
                if not isinstance(has_up, bool):
                    errors.append(f"{cctx}.dim9_dualDateEvaluation.hasUpcomingThresholdChange: Phải là boolean.")
                if has_up is True and (not isinstance(miles, list) or len(miles) < 1):
                    errors.append(
                        f"{cctx}.dim9_dualDateEvaluation.thresholdMilestones: Bắt buộc có >= 1 mốc khi hasUpcomingThresholdChange=true."
                    )
                if isinstance(miles, list):
                    for m_i, ms in enumerate(miles):
                        mctx = f"{cctx}.dim9_dualDateEvaluation.thresholdMilestones[{m_i}]"
                        if check_exact_keys(
                            ms,
                            required={"effectiveFrom", "summary"},
                            optional=set(),
                            ctx=mctx,
                            errors=errors,
                        ):
                            if not is_valid_iso_date(ms.get("effectiveFrom")):
                                errors.append(f"{mctx}.effectiveFrom: Ngày ISO không hợp lệ.")
                            if not isinstance(ms.get("summary"), str) or len(ms["summary"].strip()) < 10:
                                errors.append(f"{mctx}.summary: Tóm tắt mốc phải >= 10 ký tự.")
                            else:
                                scan_text_hygiene_and_dissolved(ms["summary"], f"{mctx}.summary", False, errors)
                if not isinstance(estrat, str) or len(estrat.strip()) < 20:
                    errors.append(f"{cctx}.dim9_dualDateEvaluation.evaluationStrategy: Phải >= 20 ký tự.")
                else:
                    scan_text_hygiene_and_dissolved(
                        estrat, f"{cctx}.dim9_dualDateEvaluation.evaluationStrategy", False, errors
                    )

        # Chiều 10: dim10_conductTiming
        dim10 = card.get("dim10_conductTiming")
        if dim10 is not None:
            if check_exact_keys(
                dim10,
                required={"conductTiming", "retroactivityNote"},
                optional=set(),
                ctx=f"{cctx}.dim10_conductTiming",
                errors=errors,
            ):
                if dim10.get("conductTiming") not in VALID_CONDUCT_TIMING:
                    errors.append(
                        f"{cctx}.dim10_conductTiming.conductTiming: Giá trị '{dim10.get('conductTiming')}' không hợp lệ."
                    )
                rnote = dim10.get("retroactivityNote")
                if not isinstance(rnote, str) or len(rnote.strip()) < 15:
                    errors.append(f"{cctx}.dim10_conductTiming.retroactivityNote: Phải >= 15 ký tự.")
                else:
                    scan_text_hygiene_and_dissolved(
                        rnote, f"{cctx}.dim10_conductTiming.retroactivityNote", False, errors
                    )

        # Sổ phản ví dụ hợp pháp (counterExamples >= 3 đối với mọi Phiếu T2)
        cex = card.get("counterExamples")
        if tier == "T2":
            if not isinstance(cex, list) or len(cex) < 3:
                errors.append(
                    f"{cctx}.counterExamples: Mọi Phiếu T2 bắt buộc có tối thiểu 03 phản ví dụ hợp pháp (hiện có {len(cex) if isinstance(cex, list) else 0})."
                )
        if isinstance(cex, list):
            seen_case_ids: Set[str] = set()
            seen_scenarios: Set[str] = set()
            for ce_i, ce in enumerate(cex):
                cectx = f"{cctx}.counterExamples[{ce_i}]"
                if check_exact_keys(
                    ce,
                    required={"caseId", "scenario", "expectedOutcome", "legalReason"},
                    optional=set(),
                    ctx=cectx,
                    errors=errors,
                ):
                    cid = ce.get("caseId")
                    scen = ce.get("scenario")
                    eout = ce.get("expectedOutcome")
                    lrea = ce.get("legalReason")
                    if not isinstance(cid, str) or not cid.startswith(f"{rid}-"):
                        errors.append(f"{cectx}.caseId: Phải bắt đầu bằng tiền tố '{rid}-' (nhận '{cid}').")
                    elif cid in seen_case_ids:
                        errors.append(f"{cectx}.caseId: Bị trùng mã phản ví dụ '{cid}'.")
                    else:
                        seen_case_ids.add(cid)
                    if not isinstance(scen, str) or len(scen.strip()) < 15:
                        errors.append(f"{cectx}.scenario: Kịch bản phản ví dụ phải >= 15 ký tự.")
                    else:
                        norm_scen = normalize_spaces(scen).lower()
                        if norm_scen in seen_scenarios:
                            errors.append(f"{cectx}.scenario: Kịch bản phản ví dụ bị trùng lặp nội dung.")
                        seen_scenarios.add(norm_scen)
                        scan_text_hygiene_and_dissolved(scen, f"{cectx}.scenario", False, errors)
                    if eout not in VALID_COUNTER_OUTCOMES:
                        errors.append(f"{cectx}.expectedOutcome: Giá trị '{eout}' không hợp lệ.")
                    if not isinstance(lrea, str) or len(lrea.strip()) < 15:
                        errors.append(f"{cectx}.legalReason: Lý do pháp lý phải >= 15 ký tự.")
                    else:
                        scan_text_hygiene_and_dissolved(lrea, f"{cectx}.legalReason", False, errors)

    return errors


def run_self_test(
    base_payload: Dict[str, Any],
    corpus_payload: Dict[str, Any],
    watchlist_ids: Set[str],
) -> int:
    """Chạy 20 ca tiêm lỗi độc lập để kiểm chứng độ nhạy bắt lỗi của validator."""
    base_errors = validate_cards_payload(base_payload, corpus_payload, watchlist_ids)
    if base_errors:
        print("SELF-TEST PRECONDITION FAIL: Bộ Phiếu gốc chưa sạch lỗi:", base_errors, file=sys.stderr)
        return 1

    mutations: List[Tuple[str, Any]] = []

    def add_case(name: str, mutator: Any) -> None:
        mutations.append((name, mutator))

    add_case(
        "M01_BARE_CITATION_NO_DOCCODE",
        lambda p: p["cards"][0]["dim1_validity"]["primaryCitations"].__setitem__(0, "D20.K1.b"),
    )
    add_case(
        "M02_SWAPPED_DOCCODE_VS_SOURCEFILE",
        lambda p: p["cards"][0]["dim1_validity"]["verbatimQuotes"][0].__setitem__(
            "citationKey", "ND-283-2026:D20"
        ),
    )
    add_case(
        "M03_WRONG_ARTICLE_NUMBER_SWAP",
        lambda p: p["cards"][0]["dim1_validity"]["verbatimQuotes"][1].__setitem__(
            "citationKey", "ND-283-2026:D16.K1"
        ),
    )
    add_case(
        "M04_TAMPERED_VERBATIM_QUOTE_1_WORD",
        lambda p: p["cards"][0]["dim1_validity"]["verbatimQuotes"][0].__setitem__(
            "quote",
            p["cards"][0]["dim1_validity"]["verbatimQuotes"][0]["quote"].replace("36 tháng", "24 tháng"),
        ),
    )
    add_case(
        "M05_EMPTY_DEFINITION_REF_ON_T2",
        lambda p: p["cards"][0]["dim2_subject"].__setitem__("definitionRef", []),
    )
    add_case(
        "M06_WRONG_AMOUNT_SUBJECT_ORG_ON_ND283",
        lambda p: p["cards"][0]["dim4_penaltyStatus"].__setitem__("amountSubject", "org"),
    )
    add_case(
        "M07_BROKEN_2X_ORG_FINE_MULTIPLIER",
        lambda p: p["cards"][0]["dim4_penaltyStatus"].__setitem__("penaltyOrgVnd", [2000000, 25000000]),
    )
    add_case(
        "M08_TAMPERED_FINE_NUMBER_VS_DECREE_TEXT",
        lambda p: (
            p["cards"][6]["dim4_penaltyStatus"].__setitem__("penaltyIndividualVnd", [1000000, 3000000]),
            p["cards"][6]["dim4_penaltyStatus"].__setitem__("penaltyOrgVnd", [2000000, 6000000]),
        ),
    )
    add_case(
        "M09_VERIFIED_STATUS_WITH_NULL_PENALTY",
        lambda p: p["cards"][2]["dim4_penaltyStatus"].__setitem__("penaltyStatus", "verified"),
    )
    add_case(
        "M10_NO_PROVISION_FOUND_WITH_NON_NULL_FINE",
        lambda p: p["cards"][2]["dim4_penaltyStatus"].__setitem__("penaltyIndividualVnd", [1000000, 2000000]),
    )
    add_case(
        "M11_FEWER_THAN_3_COUNTER_EXAMPLES_T2",
        lambda p: p["cards"][0].__setitem__("counterExamples", p["cards"][0]["counterExamples"][:2]),
    )
    add_case(
        "M12_DISSOLVED_SO_LDTBXH_IN_AUTHORITY",
        lambda p: p["cards"][0]["dim5_authority"]["currentAuthorities"].append(
            "Giám đốc Sở Lao động - Thương binh và Xã hội"
        ),
    )
    add_case(
        "M13_DISSOLVED_BO_LDTBXH_SHORT_IN_NOTE",
        lambda p: p["cards"][0]["dim4_penaltyStatus"].__setitem__(
            "statusNote", "Hướng dẫn xử phạt của Bộ LĐ-TB&XH."
        ),
    )
    add_case(
        "M14_ABOLISHED_UBND_CAP_HUYEN",
        lambda p: p["cards"][0]["dim5_authority"]["currentAuthorities"].append(
            "Chủ tịch Ủy ban nhân dân cấp huyện"
        ),
    )
    add_case(
        "M15_RED_LEVEL_ON_GROUP_C",
        lambda p: p["cards"][4].__setitem__("maxInitialLevel", "RED"),
    )
    add_case(
        "M16_RED_WITHOUT_USER_NUMBER_CONFIRMATION",
        lambda p: p["cards"][0]["dim7_technicalBoundary"].__setitem__(
            "requiresUserNumberConfirmation", False
        ),
    )
    add_case(
        "M17_WRONG_ND283_PENALTY_EFFECTIVE_DATE",
        lambda p: p["cards"][0]["dim6_temporal"].__setitem__("penaltyValidFrom", "2026-07-15"),
    )
    add_case(
        "M18_UNKNOWN_WATCHLIST_ID",
        lambda p: p["cards"][0]["dim6_temporal"]["watchList"].append("WL-UNKNOWN-99"),
    )
    add_case(
        "M19_UPCOMING_CHANGE_WITHOUT_MILESTONES",
        lambda p: (
            p["cards"][10]["dim9_dualDateEvaluation"].__setitem__("hasUpcomingThresholdChange", True),
            p["cards"][10]["dim9_dualDateEvaluation"].__setitem__("thresholdMilestones", []),
        ),
    )
    add_case(
        "M20_GATE6_EM_DASH_HYGIENE",
        lambda p: p["cards"][0].__setitem__("title", "Hợp đồng xác định thời hạn \u2014 quá 36 tháng"),
    )

    caught = 0
    for name, fn in mutations:
        cloned = copy.deepcopy(base_payload)
        fn(cloned)
        errs = validate_cards_payload(cloned, corpus_payload, watchlist_ids)
        if errs:
            caught += 1
        else:
            print(f"[SELF-TEST MISS] Không bắt được ca lỗi giả lập: {name}", file=sys.stderr)

    ratio = caught / len(mutations)
    print(f"[SELF-TEST] Đã kiểm thử {len(mutations)} ca tiêm lỗi: bắt được {caught}/{len(mutations)} ({ratio:.1%}).")
    return 0 if caught == len(mutations) else 1


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Kiểm định tất định Phiếu quy phạm 10 chiều (MONDAY Labor Contract Doctor)."
    )
    parser.add_argument(
        "--cards",
        type=Path,
        default=Path("rulepacks/vn-2026/legal_rule_cards_core12.json"),
        help="Đường dẫn tệp JSON chứa bộ Phiếu quy phạm 10 chiều.",
    )
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path("rulepacks/vn-2026/data/legal_source_articles_core12.json"),
        help="Đường dẫn kho trích xuất Điều nguyên văn có khóa SHA-256.",
    )
    parser.add_argument(
        "--watchlist",
        type=Path,
        default=Path("watchlist_manifest.json"),
        help="Đường dẫn watchlist_manifest.json để đối chiếu mã WL-*.",
    )
    parser.add_argument(
        "--docx-dir",
        type=Path,
        default=None,
        help="Thư mục chứa tệp .docx gốc từ Google Drive (nếu có sẽ đối chiếu trực tiếp SHA-256 và XML .docx).",
    )
    parser.add_argument(
        "--export-corpus",
        action="store_true",
        help="Trích xuất kho Điều nguyên văn từ --docx-dir ra --corpus trước khi kiểm định.",
    )
    parser.add_argument(
        "--expected-count",
        type=int,
        default=None,
        help="Số lượng Phiếu kỳ vọng (ví dụ 12 cho bộ lõi Giai đoạn 0).",
    )
    parser.add_argument(
        "--require-blind-review",
        action="store_true",
        help="Bắt buộc mọi Phiếu T2 đã có bản ghi blind_reviewer approved với 0 lỗi Nghiêm trọng.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Chạy bổ sung 20 ca tiêm lỗi độc lập để xác minh độ nhạy >= 80%.",
    )
    parser.add_argument("--json", action="store_true", help="In kết quả dạng JSON.")
    args = parser.parse_args(argv)

    if args.export_corpus:
        if not args.docx_dir:
            print("ERROR: --export-corpus yêu cầu truyền --docx-dir.", file=sys.stderr)
            return 2
        rc = export_source_corpus(args.docx_dir, args.corpus)
        if rc != 0:
            return rc

    if not args.cards.is_file():
        print(f"ERROR: Không tìm thấy tệp Phiếu: {args.cards}", file=sys.stderr)
        return 2
    if not args.corpus.is_file():
        print(f"ERROR: Không tìm thấy tệp kho Điều nguồn: {args.corpus}", file=sys.stderr)
        return 2

    cards_payload = json.loads(args.cards.read_text(encoding="utf-8"))
    corpus_payload = json.loads(args.corpus.read_text(encoding="utf-8"))

    watchlist_ids: Optional[Set[str]] = None
    if args.watchlist and args.watchlist.is_file():
        wl_data = json.loads(args.watchlist.read_text(encoding="utf-8"))
        watchlist_ids = {item["watchId"] for item in wl_data.get("watchedItems", [])}

    docx_cache: Optional[Dict[str, Dict[str, str]]] = None
    docx_errors: List[str] = []
    if args.docx_dir:
        docx_cache = {}
        for doc_code, doc_meta in corpus_payload.get("documents", {}).items():
            sfile = doc_meta["sourceFile"]
            fpath = args.docx_dir / sfile
            if not fpath.is_file():
                docx_errors.append(f"docx-verify[{doc_code}]: Thiếu tệp .docx gốc '{fpath}'.")
                continue
            actual_sha = sha256_file(fpath)
            if actual_sha != doc_meta["sha256"]:
                docx_errors.append(
                    f"docx-verify[{doc_code}]: Lệch SHA-256 tệp {sfile} (expected={doc_meta['sha256']}, actual={actual_sha})."
                )
            docx_cache[sfile] = parse_docx_articles(fpath)

    errors = docx_errors + validate_cards_payload(
        cards_payload,
        corpus_payload=corpus_payload,
        watchlist_ids=watchlist_ids,
        docx_articles_cache=docx_cache,
        require_blind_review=args.require_blind_review,
    )

    if args.expected_count is not None:
        actual_count = len(cards_payload.get("cards", []))
        if actual_count != args.expected_count:
            errors.append(
                f"root.cards: Kỳ vọng đúng {args.expected_count} Phiếu, thực tế có {actual_count} Phiếu."
            )

    if args.json:
        print(
            json.dumps(
                {
                    "ok": len(errors) == 0,
                    "cardCount": len(cards_payload.get("cards", [])),
                    "errorCount": len(errors),
                    "errors": errors,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        if errors:
            print(f"[10-DIM-VALIDATOR] FAIL ({len(errors)} lỗi):", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            return 1
        total_quotes = sum(
            len(c.get("dim1_validity", {}).get("verbatimQuotes", []))
            for c in cards_payload.get("cards", [])
        )
        total_ce = sum(len(c.get("counterExamples", [])) for c in cards_payload.get("cards", []))
        print(
            f"[10-DIM-VALIDATOR] PASS: {len(cards_payload['cards'])} Phiếu hợp lệ 10/10 chiều | "
            f"{total_quotes} đoạn trích khớp nguyên văn 100% | {total_ce} phản ví dụ hợp pháp | 0 cơ quan giải thể."
        )

    if errors:
        return 1

    if args.self_test:
        return run_self_test(cards_payload, corpus_payload, watchlist_ids or set())

    return 0


if __name__ == "__main__":
    sys.exit(main())
