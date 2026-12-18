/**
 * Chuẩn hóa Unicode NFC, kiểm tra chất lượng lớp chữ tiếng Việt (phát hiện PDF quét,
 * lỗi bảng mã TCVN3/VNI/thiếu ToUnicode) và nhận diện chỗ trống chờ điền PLACEHOLDER_BLANK.
 * Hoàn toàn thuần JavaScript, không phụ thuộc API chrome.* và không kết nối mạng.
 */

export function toNfc(text) {
  return String(text ?? '').normalize('NFC');
}

export function hasNfdDecomposed(text) {
  const raw = String(text ?? '');
  return raw !== raw.normalize('NFC');
}

// Các ký tự Latin-1 / ký hiệu không thuộc bảng chữ tiếng Việt Unicode chuẩn
// nhưng xuất hiện dày đặc trong văn bản mã hóa TCVN3 (ABC), VNI-Windows hoặc lỗi ToUnicode.
const RE_MOJIBAKE_CHAR = /[\uFFFD\uE000-\uF8FF\u0000-\u0008\u000B\u000C\u000E-\u001F\u00A1-\u00AF\u00B1-\u00BF\u00C6\u00C7\u00CB\u00CE\u00CF\u00D0\u00D1\u00D6-\u00D8\u00DB\u00DC\u00DE\u00DF\u00E4-\u00E7\u00EB\u00EE\u00EF\u00F1\u00F6-\u00F8\u00FB\u00FC\u00FE\u00FF]/gu;

// Mẫu cụm từ TCVN3/VNI rất đặc trưng trong hợp đồng lao động Việt Nam
const RE_TCVN3_VNI_SIGNATURE = /(?:Hîp\s+®ång|®ång\s+lao\s+®éng|Céng\s+hßa|Chñ\s+nghÜa|§iÒu\s+\d+|Ng­êi\s+lao\s+®éng|Ng­êi\s+sö\s+dông|TiÒn\s+l­¬ng|Thêi\s+h¹n|Hop\s+dong|Ñieàu\s+\d+|Ngöôøi\s+lao\s+ñoäng|Coäng\s+hoøa)/gu;

// Chữ cái tiếng Việt Unicode hợp lệ (kể cả chữ có dấu mở rộng)
const RE_VI_LETTER = /[A-Za-zÀ-ÃÈ-ÊÌÍÒ-ÕÙÚÝà-ãè-êìíò-õùúýĂăĐđĨĩŨũƠơƯưẠ-ỹ]/gu;
const RE_VI_DIACRITIC = /[À-ÃÈ-ÊÌÍÒ-ÕÙÚÝà-ãè-êìíò-õùúýĂăĐđĨĩŨũƠơƯưẠ-ỹ]/gu;
const RE_NON_WS = /\S/gu;

// Nhận diện chỗ trống chờ điền (PLACEHOLDER_BLANK) trong mẫu hợp đồng
const RE_PLACEHOLDER_PATTERNS = [
  { kind: 'dotted_blank', regex: /(?:…{2,}|\.{4,}|_{3,})(?:\s*(?:đồng|VNĐ|VND|tháng|ngày|%|phần trăm|giờ))?/gu },
  { kind: 'bracket_placeholder', regex: /\[[^\]\n]{1,60}\]/gu },
  { kind: 'angle_placeholder', regex: /<[^>\n]{1,60}>/gu },
];

export function detectPlaceholders(text) {
  const nfc = toNfc(text);
  const found = [];
  const seen = new Set();
  for (const { kind, regex } of RE_PLACEHOLDER_PATTERNS) {
    regex.lastIndex = 0;
    let m;
    while ((m = regex.exec(nfc)) !== null) {
      const value = m[0].trim();
      const key = `${m.index}:${value}`;
      if (seen.has(key)) continue;
      seen.add(key);
      found.push({
        status: 'PLACEHOLDER_BLANK',
        kind,
        text: value,
        index: m.index,
      });
    }
  }
  found.sort((a, b) => a.index - b.index);
  return found;
}

/**
 * Đánh giá chất lượng lớp chữ trích xuất từ PDF hoặc tài liệu.
 * Trả về status:
 *   - 'OK'
 *   - 'BLOCKED_SCANNED_PDF'
 *   - 'BLOCKED_ENCODING_ERROR'
 */
export function assessVietnameseTextQuality(rawText, options = {}) {
  const pageCount = Math.max(1, Number(options.pageCount || 1));
  const isPdf = Boolean(options.isPdf);
  const text = toNfc(rawText);

  const nonWsMatches = text.match(RE_NON_WS) || [];
  const nonWsCount = nonWsMatches.length;
  const charsPerPage = nonWsCount / pageCount;

  const mojibakeMatches = text.match(RE_MOJIBAKE_CHAR) || [];
  const signatureMatches = text.match(RE_TCVN3_VNI_SIGNATURE) || [];
  const validLetterMatches = text.match(RE_VI_LETTER) || [];
  const viDiacriticMatches = text.match(RE_VI_DIACRITIC) || [];

  const mojibakeRatio = nonWsCount > 0 ? mojibakeMatches.length / nonWsCount : 0;
  const validLetterRatio = nonWsCount > 0 ? validLetterMatches.length / nonWsCount : 0;
  const replacementCount = (text.match(/\uFFFD/gu) || []).length;

  // Chặn lỗi bảng mã trước nếu đã có chữ ký TCVN3/VNI rõ ràng hoặc mật độ ký tự hỏng cao trên đoạn >= 15 ký tự
  const encodingCorrupted =
    signatureMatches.length > 0 ||
    replacementCount >= 3 ||
    (nonWsCount >= 15 && mojibakeRatio > 0.03) ||
    (nonWsCount >= 60 && validLetterRatio < 0.45);

  if (encodingCorrupted) {
    return {
      status: 'BLOCKED_ENCODING_ERROR',
      nonWsCount,
      charsPerPage: Number(charsPerPage.toFixed(1)),
      mojibakeRatio: Number(mojibakeRatio.toFixed(4)),
      validLetterRatio: Number(validLetterRatio.toFixed(4)),
      viDiacriticCount: viDiacriticMatches.length,
      tcvn3VniHits: signatureMatches.length,
      reason:
        'Phát hiện lỗi bảng mã tiếng Việt (font TCVN3/VNI hoặc PDF thiếu bảng ánh xạ ToUnicode). Công cụ dừng phân tích để tránh báo nhầm; vui lòng chuyển sang tệp .docx Unicode.',
    };
  }

  if (isPdf && (nonWsCount < 40 || charsPerPage < 25)) {
    return {
      status: 'BLOCKED_SCANNED_PDF',
      nonWsCount,
      charsPerPage: Number(charsPerPage.toFixed(1)),
      mojibakeRatio: Number(mojibakeRatio.toFixed(4)),
      validLetterRatio: Number(validLetterRatio.toFixed(4)),
      viDiacriticCount: viDiacriticMatches.length,
      tcvn3VniHits: 0,
      reason:
        'Tệp PDF không có lớp chữ hoặc là ảnh chụp/PDF quét (mật độ ký tự quá thấp). Bản đầu chưa hỗ trợ OCR; vui lòng dùng tệp .docx gốc hoặc PDF xuất trực tiếp từ Word.',
    };
  }

  return {
    status: 'OK',
    nonWsCount,
    charsPerPage: Number(charsPerPage.toFixed(1)),
    mojibakeRatio: Number(mojibakeRatio.toFixed(4)),
    validLetterRatio: Number(validLetterRatio.toFixed(4)),
    viDiacriticCount: viDiacriticMatches.length,
    tcvn3VniHits: 0,
    reason: null,
  };
}
