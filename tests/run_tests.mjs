#!/usr/bin/env node
/**
 * Bộ kiểm thử tự động cho Bản thử dọc Mốc 0.2 (Node 22 thuần, không cần thư viện ngoài).
 * Kiểm chứng:
 *   1. Đọc .docx phức tạp (track changes bỏ w:del giữ w:ins, comments.xml, bảng lồng, NFD -> NFC, PLACEHOLDER_BLANK).
 *   2. Đọc .pdf tiếng Việt có lớp chữ bằng pdf.js đóng gói cục bộ (isEvalSupported: false).
 *   3. Phát hiện bố cục nhiều cột trên .pdf hai cột và phát cảnh báo.
 *   4. Chặn 100% PDF quét không có lớp chữ (BLOCKED_SCANNED_PDF).
 *   5. Chặn 100% PDF lỗi bảng mã TCVN3 / thiếu ToUnicode (BLOCKED_ENCODING_ERROR).
 *   6. Từ chối định dạng không hỗ trợ.
 */

import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import { parseContractBuffer } from '../core/document-loader.js';
import { assessVietnameseTextQuality, detectPlaceholders, toNfc } from '../core/text-quality.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const FIXTURES = path.join(__dirname, 'fixtures');

let passed = 0;
let failed = 0;

async function runCase(name, fn) {
  try {
    await fn();
    passed += 1;
    console.log(`  [PASS] ${name}`);
  } catch (err) {
    failed += 1;
    console.error(`  [FAIL] ${name}: ${err?.message || err}`);
  }
}

console.log('=== MONDAY Labor Contract Doctor - Stage 0 M0.2 Automated Tests ===');

await runCase('docx_track_changes_nested_table_nfd_placeholders', async () => {
  const buf = await fs.readFile(path.join(FIXTURES, 'hdld_track_changes_table_nfc.docx'));
  const res = await parseContractBuffer(buf, 'hdld_track_changes_table_nfc.docx');

  assert.equal(res.status, 'OK');
  assert.equal(res.format, 'docx');
  assert.equal(res.trackChanges.hasUnresolvedChanges, true);
  assert.equal(res.trackChanges.insertionCount, 1);
  assert.equal(res.trackChanges.deletionCount, 1);
  assert.equal(res.trackChanges.commentCount, 1);
  assert.equal(res.normalizedFromNfd, true);
  assert.equal(res.text, toNfc(res.text));

  // Bắt buộc dựng trạng thái ĐÃ CHẤP NHẬN: giữ 6.500.000, loại bỏ hoàn toàn 4.000.000
  assert.ok(res.text.includes('6.500.000 đồng/tháng'), 'Thiếu nội dung <w:ins>');
  assert.ok(!res.text.includes('4.000.000'), 'Vẫn còn sót nội dung <w:del>');

  // Hỗ trợ bảng đơn và bảng lồng
  assert.ok(res.tableCount >= 2, `Kỳ vọng >= 2 bảng (gồm bảng lồng), nhận ${res.tableCount}`);
  assert.ok(res.nestedTableCount >= 1, `Kỳ vọng >= 1 bảng lồng, nhận ${res.nestedTableCount}`);
  assert.ok(res.text.includes('Phụ cấp ăn trưa'), 'Thiếu nội dung trong bảng lồng');

  // Nhận diện PLACEHOLDER_BLANK
  assert.ok(res.placeholders.length >= 2, `Kỳ vọng >= 2 placeholder, nhận ${res.placeholders.length}`);
  assert.ok(res.placeholders.some((p) => p.text.includes('[Số tháng]')));
  assert.ok(res.placeholders.some((p) => p.text.includes('……')));
});

await runCase('pdf_valid_vietnamese_unicode_text_layer', async () => {
  const buf = await fs.readFile(path.join(FIXTURES, 'hdld_valid_vn.pdf'));
  const res = await parseContractBuffer(buf, 'hdld_valid_vn.pdf');

  assert.equal(res.status, 'OK');
  assert.equal(res.format, 'pdf');
  assert.equal(res.pageCount, 1);
  assert.equal(res.multiColumnWarning, false);
  assert.ok(res.text.includes('HỢP ĐỒNG LAO ĐỘNG'), 'Thiếu tiêu đề tiếng Việt');
  assert.ok(res.text.includes('8.500.000 đồng/tháng'), 'Thiếu số tiền lương');
  assert.ok(res.text.includes('85%'), 'Thiếu tỷ lệ lương thử việc');
  assert.ok(res.text.includes('13 ngày'), 'Thiếu số ngày nghỉ lễ');
});

await runCase('pdf_two_column_layout_detection_and_warning', async () => {
  const buf = await fs.readFile(path.join(FIXTURES, 'hdld_two_column.pdf'));
  const res = await parseContractBuffer(buf, 'hdld_two_column.pdf');

  assert.equal(res.status, 'OK');
  assert.equal(res.multiColumnWarning, true, 'Phải phát hiện và cảnh báo PDF bố cục 2 cột');
  assert.deepEqual(res.multiColumnPages, [1]);
  assert.ok(/12\.000\.000\s+đồng\/tháng/u.test(res.text), 'Thiếu số tiền lương ở cột trái');
  assert.ok(
    res.text.indexOf('Điều 2. Tiền lương chính thức') < res.text.indexOf('Article 1. Contract Type'),
    'Cột trái phải được ghép đọc trước cột phải'
  );
  assert.ok(res.warnings.some((w) => w.includes('nhiều cột')));
});

await runCase('pdf_scanned_image_only_blocked_100pct', async () => {
  const buf = await fs.readFile(path.join(FIXTURES, 'hdld_scanned_no_text.pdf'));
  const res = await parseContractBuffer(buf, 'hdld_scanned_no_text.pdf');

  assert.equal(res.status, 'BLOCKED_SCANNED_PDF');
  assert.equal(res.text, '', 'Không được trả văn bản khi đã chặn PDF quét');
  assert.ok(res.warnings.some((w) => w.includes('PDF quét')));
});

await runCase('pdf_garbled_tcvn3_encoding_blocked_100pct', async () => {
  const buf = await fs.readFile(path.join(FIXTURES, 'hdld_garbled_encoding.pdf'));
  const res = await parseContractBuffer(buf, 'hdld_garbled_encoding.pdf');

  assert.equal(res.status, 'BLOCKED_ENCODING_ERROR');
  assert.equal(res.text, '', 'Không được trả văn bản khi đã chặn PDF lỗi bảng mã');
  assert.ok(res.warnings.some((w) => w.includes('bảng mã')));
});

await runCase('text_quality_placeholder_and_unsupported_format', async () => {
  const ph = detectPlaceholders('Mức lương: ...... đồng/tháng; chức danh: <Chức danh>; thời hạn: [Số tháng].');
  assert.equal(ph.length, 3);
  assert.ok(ph.every((p) => p.status === 'PLACEHOLDER_BLANK'));

  const qBad = assessVietnameseTextQuality('Hîp ®ång lao ®éng s« 01 n¨m 2027 t¹i Hµ Néi', { pageCount: 1, isPdf: true });
  assert.equal(qBad.status, 'BLOCKED_ENCODING_ERROR');

  const unsup = await parseContractBuffer(new TextEncoder().encode('plain text file'), 'contract.txt');
  assert.equal(unsup.status, 'UNSUPPORTED_FORMAT');
});

console.log(`=== Summary: passed=${passed}, failed=${failed} ===`);
if (failed > 0) {
  process.exit(1);
}
