#!/usr/bin/env python3
"""Sinh bộ 05 tệp kiểm thử định dạng khó cho Bản thử dọc Mốc 0.2:
  1. hdld_track_changes_table_nfc.docx: NFD tổ hợp + bảng lồng + <w:del>/<w:ins> + comments.xml + PLACEHOLDER_BLANK
  2. hdld_valid_vn.pdf: PDF tiếng Việt có lớp chữ Unicode chuẩn (xuất từ Chrome headless)
  3. hdld_two_column.pdf: PDF tiếng Việt bố cục 2 cột (xuất từ Chrome headless)
  4. hdld_scanned_no_text.pdf: PDF dạng ảnh quét không có lớp chữ (0 ký tự trích xuất)
  5. hdld_garbled_encoding.pdf: PDF có lớp chữ lỗi bảng mã TCVN3 / thiếu ToUnicode
"""

from __future__ import annotations

import subprocess
import tempfile
import unicodedata
import zipfile
from pathlib import Path


FIXTURE_DIR = Path(__file__).resolve().parent / "fixtures"


def create_hard_docx(out_path: Path) -> None:
    # Cố ý tạo một số chuỗi ở dạng Unicode NFD (tổ hợp) để chứng minh parser chuẩn hóa về NFC
    title_nfd = unicodedata.normalize("NFD", "HỢP ĐỒNG LAO ĐỘNG SỐ 01/2027/HĐLĐ")
    clause_nfd = unicodedata.normalize("NFD", "Điều 3. Tiền lương, phụ cấp và thời gian thử việc")

    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/comments.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:r><w:t>{title_nfd}</w:t></w:r></w:p>
    <w:p><w:r><w:t>Điều 1. Thời hạn hợp đồng: [Số tháng] tháng, kể từ ngày 01/02/2027.</w:t></w:r></w:p>
    <w:p><w:r><w:t>{clause_nfd}</w:t></w:r></w:p>
    <w:p>
      <w:r><w:t>Mức lương chính thức: </w:t></w:r>
      <w:del w:id="1" w:author="HR" w:date="2026-12-18T10:00:00Z"><w:r><w:delText>4.000.000 đồng/tháng</w:delText></w:r></w:del>
      <w:ins w:id="2" w:author="GiamDoc" w:date="2026-12-18T10:05:00Z"><w:r><w:t>6.500.000 đồng/tháng</w:t></w:r></w:ins>
      <w:r><w:t> (trả qua tài khoản ngân hàng).</w:t></w:r>
    </w:p>
    <w:tbl>
      <w:tr>
        <w:tc><w:p><w:r><w:t>Khoản mục</w:t></w:r></w:p></w:tc>
        <w:tc><w:p><w:r><w:t>Chi tiết áp dụng</w:t></w:r></w:p></w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:p><w:r><w:t>Lương thử việc</w:t></w:r></w:p></w:tc>
        <w:tc>
          <w:p><w:r><w:t>85% mức lương chính thức</w:t></w:r></w:p>
          <w:tbl>
            <w:tr>
              <w:tc><w:p><w:r><w:t>Phụ cấp ăn trưa</w:t></w:r></w:p></w:tc>
              <w:tc><w:p><w:r><w:t>…… đồng/tháng</w:t></w:r></w:p></w:tc>
            </w:tr>
          </w:tbl>
        </w:tc>
      </w:tr>
    </w:tbl>
  </w:body>
</w:document>"""

    comments_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:comments xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:comment w:id="0" w:author="PhapChe" w:date="2026-12-18T10:10:00Z">
    <w:p><w:r><w:t>Cần chốt lại mức phụ cấp ăn trưa trước khi ký chính thức.</w:t></w:r></w:p>
  </w:comment>
</w:comments>"""

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types.encode("utf-8"))
        zf.writestr("_rels/.rels", rels.encode("utf-8"))
        zf.writestr("word/document.xml", document_xml.encode("utf-8"))
        zf.writestr("word/comments.xml", comments_xml.encode("utf-8"))


def render_html_to_pdf(html_content: str, out_path: Path) -> None:
    with tempfile.TemporaryDirectory() as td:
        html_file = Path(td) / "input.html"
        html_file.write_text(html_content, encoding="utf-8")
        subprocess.run(
            [
                "google-chrome",
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--print-to-pdf={out_path}",
                "--no-pdf-header-footer",
                html_file.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def build_minimal_pdf(stream_bytes: bytes) -> bytes:
    """Tạo tệp PDF 1.4 chuẩn tối giản có 1 trang với content stream tùy chỉnh."""
    objs = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n",
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n",
        (
            f"5 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
            + stream_bytes
            + b"\nendstream\nendobj\n"
        ),
    ]
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for obj in objs:
        offsets.append(len(out))
        out.extend(obj)
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )
    return bytes(out)


def create_scanned_pdf(out_path: Path) -> None:
    # Trang PDF chỉ vẽ khung hình chữ nhật mô phỏng ảnh scan, hoàn toàn không có toán tử văn bản (0 chữ)
    stream = b"q 0.9 0.9 0.9 rg 40 40 515 762 re f Q"
    out_path.write_bytes(build_minimal_pdf(stream))


def create_garbled_tcvn3_pdf(out_path: Path) -> None:
    # Lớp chữ mã hóa TCVN3 (WinAnsi bytes) gây hỏng dấu tiếng Việt khi trích xuất không có ToUnicode
    lines = [
        "C\xe9ng h\xdfa x\xb7 h\xe9i ch\xf1 ngh\xdca Vi\xd6t Nam",
        "H\xeep \xae\xe5ng lao \xae\xe9ng s\xe8 02/2027",
        "\xa7i\xd2u 1. Th\xeai h\xb9n h\xeep \xae\xe5ng l\xb5 24 th\xb8ng.",
        "\xa7i\xd2u 2. Ti\xd2n l\xad\xacng th\xf6 vi\xd6c b\xbbng 85% m\xf8c l\xad\xacng ch\xddnh th\xf8c.",
        "Ng\xad\xeai s\xf6 d\xf4ng lao \xae\xe9ng kh\xabng gi\xf7 b\xb6n ch\xddnh gi\xcay t\xea t\xefy th\xa9n.",
    ]
    ops = [b"BT /F1 12 Tf 50 760 Td 18 TL"]
    for idx, ln in enumerate(lines):
        escaped = ln.encode("latin-1").replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")
        ops.append((b"" if idx == 0 else b"T* ") + b"(" + escaped + b") Tj")
    ops.append(b"ET")
    out_path.write_bytes(build_minimal_pdf(b"\n".join(ops)))


def main() -> None:
    FIXTURE_DIR.mkdir(parents=True, exist_ok=True)

    create_hard_docx(FIXTURE_DIR / "hdld_track_changes_table_nfc.docx")

    valid_html = """<!DOCTYPE html>
<html lang="vi"><head><meta charset="UTF-8"><style>
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 12pt; line-height: 1.5; margin: 36px; }
h1 { font-size: 15pt; text-align: center; }
</style></head><body>
<h1>HỢP ĐỒNG LAO ĐỘNG XÁC ĐỊNH THỜI HẠN</h1>
<p><strong>Điều 1. Thời hạn và công việc hợp đồng</strong></p>
<p>Loại hợp đồng lao động: Xác định thời hạn 24 tháng, có hiệu lực từ ngày 01/02/2027 đến hết ngày 31/01/2029.</p>
<p>Địa điểm làm việc: Thành phố Hà Nội (Vùng I theo Nghị định 399/2026/NĐ-CP).</p>
<p><strong>Điều 2. Chế độ tiền lương và thời gian thử việc</strong></p>
<p>Mức lương chính thức: 8.500.000 đồng/tháng. Lương thử việc bằng 85% mức lương của công việc trong thời gian 60 ngày.</p>
<p>Số ngày nghỉ lễ có hưởng lương hằng năm: 13 ngày theo quy định của pháp luật từ ngày 01/03/2027.</p>
</body></html>"""
    render_html_to_pdf(valid_html, FIXTURE_DIR / "hdld_valid_vn.pdf")

    two_col_html = """<!DOCTYPE html>
<html lang="vi"><head><meta charset="UTF-8"><style>
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; margin: 28px; }
h1 { font-size: 13pt; text-align: center; margin-bottom: 16px; }
.grid { display: flex; gap: 48px; }
.col { width: 46%; }
</style></head><body>
<h1>HỢP ĐỒNG LAO ĐỘNG SONG NGỮ HAI CỘT</h1>
<div class="grid">
  <div class="col">
    <p><strong>Điều 1. Loại hợp đồng</strong></p>
    <p>Hợp đồng lao động xác định thời hạn 12 tháng.</p>
    <p>Ngày bắt đầu hiệu lực là ngày 01/02/2027.</p>
    <p>Thời gian thử việc không quá 60 ngày.</p>
    <p><strong>Điều 2. Tiền lương chính thức</strong></p>
    <p>Mức lương chính thức là 12.000.000 đồng/tháng.</p>
    <p>Lương thử việc bằng 85% mức lương chính thức.</p>
    <p>Thanh toán lương vào ngày mùng 05 hằng tháng.</p>
  </div>
  <div class="col">
    <p><strong>Article 1. Contract Type</strong></p>
    <p>Definite-term labor contract for 12 months.</p>
    <p>Effective date starts on 01 February 2027.</p>
    <p>Probation period shall not exceed 60 days.</p>
    <p><strong>Article 2. Official Salary</strong></p>
    <p>Monthly official salary is 12,000,000 VND.</p>
    <p>Probation salary equals 85% of official salary.</p>
    <p>Salary is paid on the 5th day of each month.</p>
  </div>
</div>
</body></html>"""
    render_html_to_pdf(two_col_html, FIXTURE_DIR / "hdld_two_column.pdf")

    create_scanned_pdf(FIXTURE_DIR / "hdld_scanned_no_text.pdf")
    create_garbled_tcvn3_pdf(FIXTURE_DIR / "hdld_garbled_encoding.pdf")
    print("OK: Generated 5 hard fixtures in", FIXTURE_DIR)


if __name__ == "__main__":
    main()
