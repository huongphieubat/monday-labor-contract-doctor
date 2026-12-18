/**
 * Bộ đọc tệp .pdf có lớp chữ dùng pdfjs-dist đóng gói cục bộ (vendor/pdfjs/).
 * - Bắt buộc isEvalSupported: false (tương thích CSP MV3 không unsafe-eval).
 * - Nạp worker, cmaps và standard_fonts hoàn toàn từ đường dẫn nội bộ ('self').
 * - Dựng lại dòng theo tọa độ (x, y), phát hiện bố cục nhiều cột, chặn 100% PDF quét và PDF lỗi bảng mã.
 * - Hoàn toàn không gọi API chrome.* và không kết nối mạng.
 */

import * as pdfjsLib from '../vendor/pdfjs/pdf.min.mjs';
import { assessVietnameseTextQuality, detectPlaceholders, hasNfdDecomposed, toNfc } from './text-quality.js';

const WORKER_URL = new URL('../vendor/pdfjs/pdf.worker.min.mjs', import.meta.url).href;
const CMAP_URL = new URL('../vendor/pdfjs/cmaps/', import.meta.url).href;
const STANDARD_FONT_URL = new URL('../vendor/pdfjs/standard_fonts/', import.meta.url).href;

if (pdfjsLib.GlobalWorkerOptions) {
  pdfjsLib.GlobalWorkerOptions.workerSrc = WORKER_URL;
}

/**
 * Dựng dòng theo tọa độ (x, y) và phát hiện bố cục nhiều cột trên từng trang.
 */
function reconstructPageLines(items, pageWidth) {
  const positioned = [];
  for (const it of items) {
    const str = String(it.str ?? '');
    if (!str.trim()) continue;
    const tr = it.transform || [1, 0, 0, 1, 0, 0];
    const x = Number(tr[4] || 0);
    const y = Number(tr[5] || 0);
    const width = Math.max(0, Number(it.width || 0));
    const fontSize = Math.max(6, Math.abs(Number(tr[0] || tr[3] || 10)));
    positioned.push({ str, x, y, width, fontSize });
  }

  if (positioned.length === 0) {
    return { lines: [], isMultiColumn: false };
  }

  // Nhóm thành các hàng ngang theo tọa độ y (từ trên xuống dưới: y giảm dần trong PDF)
  positioned.sort((a, b) => b.y - a.y || a.x - b.x);
  const rows = [];
  for (const item of positioned) {
    const yTol = Math.max(2.5, item.fontSize * 0.45);
    const lastRow = rows[rows.length - 1];
    if (lastRow && Math.abs(lastRow.y - item.y) <= yTol) {
      lastRow.items.push(item);
    } else {
      rows.push({ y: item.y, items: [item] });
    }
  }

  const joinRowItems = (rowItems) => {
    const sorted = [...rowItems].sort((a, b) => a.x - b.x);
    let line = '';
    for (let i = 0; i < sorted.length; i += 1) {
      const cur = sorted[i];
      if (i > 0) {
        const prev = sorted[i - 1];
        const gap = cur.x - (prev.x + prev.width);
        if (gap > Math.max(1.2, cur.fontSize * 0.18) && !line.endsWith(' ') && !cur.str.startsWith(' ')) {
          line += ' ';
        }
      }
      line += cur.str;
    }
    return line.replace(/[ \t]+/g, ' ').trim();
  };

  // Quét khe dọc (vertical gutter sweep) trong khoảng 30%..70% chiều rộng trang
  // để bắt chính xác PDF 2 cột ngay cả khi cột trái và cột phải xuống dòng lệch tọa độ y.
  const effectiveWidth = pageWidth > 0 ? pageWidth : 595;
  const halfMargin = 6;
  let bestSplitX = null;
  let bestScore = 0;

  for (let sx = Math.round(effectiveWidth * 0.32); sx <= Math.round(effectiveWidth * 0.68); sx += 8) {
    const leftItems = [];
    const rightItems = [];
    const crossItems = [];

    for (const it of positioned) {
      const x0 = it.x;
      const x1 = it.x + it.width;
      if (x1 <= sx - halfMargin) leftItems.push(it);
      else if (x0 >= sx + halfMargin) rightItems.push(it);
      else crossItems.push(it);
    }

    if (leftItems.length < 4 || rightItems.length < 4) continue;
    if (crossItems.length / positioned.length > 0.25) continue;

    // Kiểm tra hai cột có cùng nằm song song theo phương thẳng đứng (chồng lấn khoảng y)
    const lMinY = Math.min(...leftItems.map((i) => i.y));
    const lMaxY = Math.max(...leftItems.map((i) => i.y));
    const rMinY = Math.min(...rightItems.map((i) => i.y));
    const rMaxY = Math.max(...rightItems.map((i) => i.y));
    const overlapY = Math.min(lMaxY, rMaxY) - Math.max(lMinY, rMinY);
    const spanY = Math.max(lMaxY, rMaxY) - Math.min(lMinY, rMinY);
    if (spanY <= 0 || overlapY / spanY < 0.35) continue;

    // Đo độ rộng thực của khe dọc giữa cạnh phải nhất của cột trái và cạnh trái nhất của cột phải
    const leftMaxX = Math.max(...leftItems.map((i) => i.x + i.width));
    const rightMinX = Math.min(...rightItems.map((i) => i.x));
    const gutterWidth = rightMinX - leftMaxX;
    if (gutterWidth < 12) continue;

    const score = Math.min(leftItems.length, rightItems.length) * 10 + gutterWidth - crossItems.length * 15;
    if (score > bestScore) {
      bestScore = score;
      bestSplitX = sx;
    }
  }

  const groupItemsToLines = (itemList) => {
    const sorted = [...itemList].sort((a, b) => b.y - a.y || a.x - b.x);
    const grouped = [];
    for (const item of sorted) {
      const yTol = Math.max(2.5, item.fontSize * 0.45);
      const last = grouped[grouped.length - 1];
      if (last && Math.abs(last.y - item.y) <= yTol) {
        last.items.push(item);
      } else {
        grouped.push({ y: item.y, items: [item] });
      }
    }
    return grouped.map((r) => joinRowItems(r.items)).filter(Boolean);
  };

  if (bestSplitX !== null) {
    const headerOrFull = positioned.filter((it) => it.x < bestSplitX - halfMargin && it.x + it.width > bestSplitX + halfMargin);
    const leftOnly = positioned.filter((it) => it.x + it.width <= bestSplitX - halfMargin);
    const rightOnly = positioned.filter((it) => it.x >= bestSplitX + halfMargin);
    const lines = [
      ...groupItemsToLines(headerOrFull),
      ...groupItemsToLines(leftOnly),
      ...groupItemsToLines(rightOnly),
    ];
    return { lines, isMultiColumn: true };
  }

  const lines = rows.map((row) => joinRowItems(row.items)).filter(Boolean);
  return { lines, isMultiColumn: false };
}

/**
 * Đọc tệp .pdf từ ArrayBuffer hoặc Uint8Array bằng pdf.js chạy cục bộ không eval.
 */
export async function parsePdfBuffer(arrayBuffer, fileName = 'document.pdf') {
  const data = arrayBuffer instanceof Uint8Array ? new Uint8Array(arrayBuffer) : new Uint8Array(arrayBuffer);

  const loadingTask = pdfjsLib.getDocument({
    data,
    isEvalSupported: false,
    useSystemFonts: false,
    disableFontFace: true,
    cMapUrl: CMAP_URL,
    cMapPacked: true,
    standardFontDataUrl: STANDARD_FONT_URL,
    verbosity: 0,
  });

  const pdfDoc = await loadingTask.promise;
  const pageCount = pdfDoc.numPages;
  const pageTexts = [];
  const multiColumnPages = [];

  try {
    for (let pageNum = 1; pageNum <= pageCount; pageNum += 1) {
      const page = await pdfDoc.getPage(pageNum);
      const viewport = page.getViewport({ scale: 1.0 });
      const textContent = await page.getTextContent();
      const { lines, isMultiColumn } = reconstructPageLines(textContent.items || [], viewport.width);
      if (isMultiColumn) multiColumnPages.push(pageNum);
      pageTexts.push(lines.join('\n'));
    }
  } finally {
    await pdfDoc.destroy();
  }

  const rawJoined = pageTexts.join('\n\n');
  const normalizedFromNfd = hasNfdDecomposed(rawJoined);
  const text = toNfc(rawJoined);
  const quality = assessVietnameseTextQuality(text, { pageCount, isPdf: true });
  const placeholders = quality.status === 'OK' ? detectPlaceholders(text) : [];

  const warnings = [];
  if (quality.status !== 'OK' && quality.reason) {
    warnings.push(quality.reason);
  }
  if (multiColumnPages.length > 0) {
    warnings.push(
      `Phát hiện bố cục nhiều cột tại trang ${multiColumnPages.join(', ')}. Thứ tự ghép dòng có thể sai lệch so với bản gốc; khuyến nghị dùng tệp .docx.`
    );
  }
  if (normalizedFromNfd) {
    warnings.push('Phát hiện ký tự tiếng Việt tổ hợp (NFD); đã tự động chuẩn hóa về chuẩn dựng sẵn (NFC).');
  }
  if (placeholders.length > 0) {
    warnings.push(`Phát hiện ${placeholders.length} chỗ trống chờ điền (PLACEHOLDER_BLANK).`);
  }

  return {
    status: quality.status,
    format: 'pdf',
    fileName,
    pageCount,
    text: quality.status === 'OK' ? text : '',
    rawPreviewSample: text.slice(0, 240),
    multiColumnWarning: multiColumnPages.length > 0,
    multiColumnPages,
    quality,
    normalizedFromNfd,
    placeholders,
    warnings,
  };
}
