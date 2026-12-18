/**
 * Điều khiển giao diện trang rà soát hợp đồng lao động (Bản thử dọc Mốc 0.2).
 * Hoàn toàn không gọi API chrome.* và không thực hiện bất kỳ yêu cầu mạng nào.
 */

import { parseContractBuffer } from '../core/document-loader.js';

const el = {
  dropZone: document.getElementById('dropZone'),
  fileInput: document.getElementById('fileInput'),
  chooseFileBtn: document.getElementById('chooseFileBtn'),
  statusBar: document.getElementById('statusBar'),
  resultSection: document.getElementById('resultSection'),
  parseStatusBadge: document.getElementById('parseStatusBadge'),
  warningsBox: document.getElementById('warningsBox'),
  metricFileName: document.getElementById('metricFileName'),
  metricFormat: document.getElementById('metricFormat'),
  metricStructure: document.getElementById('metricStructure'),
  metricFlags: document.getElementById('metricFlags'),
  metricNfc: document.getElementById('metricNfc'),
  metricPlaceholders: document.getElementById('metricPlaceholders'),
  placeholderBlock: document.getElementById('placeholderBlock'),
  placeholderList: document.getElementById('placeholderList'),
  extractedTextPreview: document.getElementById('extractedTextPreview'),
};

function setStatus(message) {
  el.statusBar.textContent = message;
  el.statusBar.classList.remove('hidden');
}

function renderResult(res) {
  el.resultSection.classList.remove('hidden');

  el.parseStatusBadge.className = 'badge';
  if (res.status === 'OK') {
    el.parseStatusBadge.classList.add('badge-safe');
    el.parseStatusBadge.textContent = 'Đọc thành công (OK)';
  } else if (res.status === 'BLOCKED_SCANNED_PDF') {
    el.parseStatusBadge.classList.add('badge-err');
    el.parseStatusBadge.textContent = 'Đã chặn: PDF quét / không có lớp chữ';
  } else if (res.status === 'BLOCKED_ENCODING_ERROR') {
    el.parseStatusBadge.classList.add('badge-err');
    el.parseStatusBadge.textContent = 'Đã chặn: Lỗi bảng mã tiếng Việt';
  } else {
    el.parseStatusBadge.classList.add('badge-warn');
    el.parseStatusBadge.textContent = res.status || 'Không hỗ trợ';
  }

  el.metricFileName.textContent = res.fileName || '-';
  el.metricFormat.textContent = (res.format || '-').toUpperCase();

  if (res.format === 'docx') {
    el.metricStructure.textContent = `${res.paragraphCount} đoạn / ${res.tableCount} bảng (${res.nestedTableCount} bảng lồng)`;
    const tc = res.trackChanges || {};
    el.metricFlags.textContent = tc.hasUnresolvedChanges
      ? `Chưa chốt (${tc.insertionCount} thêm, ${tc.deletionCount} xóa, ${tc.commentCount} bình luận)`
      : 'Không có thay đổi chưa chốt';
  } else if (res.format === 'pdf') {
    el.metricStructure.textContent = `${res.pageCount} trang (${res.quality?.nonWsCount ?? 0} ký tự)`;
    el.metricFlags.textContent = res.multiColumnWarning
      ? `Nhiều cột (trang ${(res.multiColumnPages || []).join(', ')})`
      : 'Bố cục một cột';
  } else {
    el.metricStructure.textContent = '-';
    el.metricFlags.textContent = '-';
  }

  el.metricNfc.textContent = res.normalizedFromNfd ? 'Đã chuẩn hóa từ NFD sang NFC' : 'Đạt chuẩn NFC';

  const placeholders = res.placeholders || [];
  el.metricPlaceholders.textContent = String(placeholders.length);

  el.warningsBox.innerHTML = '';
  if (res.warnings && res.warnings.length > 0) {
    el.warningsBox.classList.remove('hidden');
    el.warningsBox.classList.toggle('is-blocked', res.status !== 'OK');
    const title = document.createElement('strong');
    title.textContent = res.status === 'OK' ? 'Cảnh báo định dạng tài liệu:' : 'Dừng xử lý để tránh báo nhầm:';
    const ul = document.createElement('ul');
    for (const w of res.warnings) {
      const li = document.createElement('li');
      li.textContent = w;
      ul.appendChild(li);
    }
    el.warningsBox.appendChild(title);
    el.warningsBox.appendChild(ul);
  } else {
    el.warningsBox.classList.add('hidden');
  }

  el.placeholderList.innerHTML = '';
  if (placeholders.length > 0) {
    el.placeholderBlock.classList.remove('hidden');
    for (const p of placeholders.slice(0, 30)) {
      const li = document.createElement('li');
      li.textContent = `[${p.status}] ${p.text}`;
      el.placeholderList.appendChild(li);
    }
  } else {
    el.placeholderBlock.classList.add('hidden');
  }

  if (res.status === 'OK') {
    el.extractedTextPreview.textContent = res.text;
  } else {
    el.extractedTextPreview.textContent = '(Đã dừng trích xuất văn bản để không chạy quy tắc trên dữ liệu lỗi.)';
  }
}

async function handleFile(file) {
  if (!file) return;
  setStatus(`Đang đọc cục bộ tệp "${file.name}"...`);
  try {
    const buf = await file.arrayBuffer();
    const res = await parseContractBuffer(buf, file.name);
    renderResult(res);
    setStatus(`Hoàn tất đọc tệp "${file.name}" (trạng thái: ${res.status}).`);
  } catch (err) {
    renderResult({
      status: 'PARSE_ERROR',
      format: 'unknown',
      fileName: file.name,
      text: '',
      warnings: [`Không thể đọc tệp: ${err?.message || String(err)}`],
    });
    setStatus(`Lỗi khi đọc tệp "${file.name}".`);
  }
}

el.chooseFileBtn.addEventListener('click', (evt) => {
  evt.stopPropagation();
  el.fileInput.click();
});

el.dropZone.addEventListener('click', () => {
  el.fileInput.click();
});

el.dropZone.addEventListener('keydown', (evt) => {
  if (evt.key === 'Enter' || evt.key === ' ') {
    evt.preventDefault();
    el.fileInput.click();
  }
});

el.dropZone.addEventListener('dragover', (evt) => {
  evt.preventDefault();
  el.dropZone.classList.add('drag-over');
});

el.dropZone.addEventListener('dragleave', () => {
  el.dropZone.classList.remove('drag-over');
});

el.dropZone.addEventListener('drop', (evt) => {
  evt.preventDefault();
  el.dropZone.classList.remove('drag-over');
  const file = evt.dataTransfer?.files?.[0];
  if (file) handleFile(file);
});

el.fileInput.addEventListener('change', () => {
  const file = el.fileInput.files?.[0];
  if (file) handleFile(file);
});

// Xuất hàm kiểm chứng cho kiểm thử tự động trong trình duyệt thực (không dùng mạng)
window.__HDLD_VERTICAL_SLICE__ = {
  parseContractBuffer,
  renderResult,
};
