/**
 * Bộ đọc tệp .docx (OOXML) thuần JavaScript, không thư viện ngoài, không API chrome.*.
 * - Giải nén ZIP bằng Web Streams DecompressionStream('deflate-raw') có sẵn ở Chrome MV3 và Node 22.
 * - Dựng văn bản ở trạng thái ĐÃ CHẤP NHẬN thay đổi: bỏ <w:del>, giữ <w:ins>.
 * - Đếm số phần tử <w:ins>, <w:del> và bình luận trong word/comments.xml để cảnh báo tài liệu chưa chốt.
 * - Hỗ trợ bảng đơn và bảng lồng, chuẩn hóa Unicode NFC, nhận diện PLACEHOLDER_BLANK.
 */

import { detectPlaceholders, hasNfdDecomposed, toNfc } from './text-quality.js';

const ZIP_EOCD_SIG = 0x06054b50;
const ZIP_CDH_SIG = 0x02014b50;
const ZIP_LFH_SIG = 0x04034b50;

const utf8Decoder = new TextDecoder('utf-8');

async function inflateRaw(compressedBytes) {
  const ds = new DecompressionStream('deflate-raw');
  const writer = ds.writable.getWriter();
  const writePromise = writer.write(compressedBytes).then(() => writer.close());
  const reader = ds.readable.getReader();
  const chunks = [];
  let total = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks.push(value);
    total += value.byteLength;
  }
  await writePromise;
  const out = new Uint8Array(total);
  let offset = 0;
  for (const c of chunks) {
    out.set(c, offset);
    offset += c.byteLength;
  }
  return out;
}

/**
 * Giải nén chọn lọc các tệp cần thiết trong gói ZIP (.docx).
 */
export async function extractZipEntries(arrayBuffer, wantedNames) {
  const bytes = arrayBuffer instanceof Uint8Array ? arrayBuffer : new Uint8Array(arrayBuffer);
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const wanted = new Set(wantedNames);

  // Tìm End of Central Directory (tối đa 65557 byte từ cuối tệp)
  let eocdOffset = -1;
  const minOffset = Math.max(0, bytes.byteLength - 65557);
  for (let i = bytes.byteLength - 22; i >= minOffset; i -= 1) {
    if (view.getUint32(i, true) === ZIP_EOCD_SIG) {
      eocdOffset = i;
      break;
    }
  }
  if (eocdOffset < 0) {
    throw new Error('Tệp không phải định dạng ZIP/.docx hợp lệ (không tìm thấy EOCD).');
  }

  const totalEntries = view.getUint16(eocdOffset + 10, true);
  const cdOffset = view.getUint32(eocdOffset + 16, true);

  const result = new Map();
  let ptr = cdOffset;
  for (let i = 0; i < totalEntries; i += 1) {
    if (ptr + 46 > bytes.byteLength || view.getUint32(ptr, true) !== ZIP_CDH_SIG) {
      throw new Error('Cấu trúc Central Directory của tệp .docx bị lỗi.');
    }
    const method = view.getUint16(ptr + 10, true);
    const compSize = view.getUint32(ptr + 20, true);
    const nameLen = view.getUint16(ptr + 28, true);
    const extraLen = view.getUint16(ptr + 30, true);
    const commentLen = view.getUint16(ptr + 32, true);
    const lfhOffset = view.getUint32(ptr + 42, true);

    const name = utf8Decoder.decode(bytes.subarray(ptr + 46, ptr + 46 + nameLen));
    ptr += 46 + nameLen + extraLen + commentLen;

    if (!wanted.has(name)) continue;

    if (view.getUint32(lfhOffset, true) !== ZIP_LFH_SIG) {
      throw new Error(`Header tệp nội bộ '${name}' không hợp lệ.`);
    }
    const lfhNameLen = view.getUint16(lfhOffset + 26, true);
    const lfhExtraLen = view.getUint16(lfhOffset + 28, true);
    const dataStart = lfhOffset + 30 + lfhNameLen + lfhExtraLen;
    const compSlice = bytes.subarray(dataStart, dataStart + compSize);

    let plainBytes;
    if (method === 0) {
      plainBytes = compSlice;
    } else if (method === 8) {
      plainBytes = await inflateRaw(compSlice);
    } else {
      throw new Error(`Phương thức nén ZIP (${method}) trong '${name}' không được hỗ trợ.`);
    }
    result.set(name, utf8Decoder.decode(plainBytes));
  }
  return result;
}

function decodeXmlEntities(str) {
  return str
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&#x([0-9a-fA-F]+);/g, (_, hex) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#([0-9]+);/g, (_, dec) => String.fromCodePoint(parseInt(dec, 10)))
    .replace(/&amp;/g, '&');
}

/**
 * Bộ phân tích XML nhẹ, tất định, hoạt động đồng nhất ở cả Chrome và Node.js.
 * Trả về cây node đơn giản: { name, children, text }.
 */
function parseSimpleXml(xmlText) {
  const root = { name: '#root', children: [], text: '' };
  const stack = [root];
  const tokenRe = /<!--[\s\S]*?-->|<\?[\s\S]*?\?>|<!\[CDATA\[([\s\S]*?)\]\]>|<(\/?)([A-Za-z_][\w:.-]*)(?:\s[^<>]*?)?(\/?)>|([^<]+)/gu;
  let m;
  while ((m = tokenRe.exec(xmlText)) !== null) {
    const parent = stack[stack.length - 1];
    if (m[1] !== undefined) {
      parent.children.push({ name: '#text', children: [], text: m[1] });
    } else if (m[5] !== undefined) {
      const txt = decodeXmlEntities(m[5]);
      if (txt) parent.children.push({ name: '#text', children: [], text: txt });
    } else if (m[3] !== undefined) {
      const isClose = m[2] === '/';
      const tagName = m[3];
      const isSelfClose = m[4] === '/';
      if (isClose) {
        for (let i = stack.length - 1; i > 0; i -= 1) {
          if (stack[i].name === tagName) {
            stack.length = i;
            break;
          }
        }
      } else {
        const node = { name: tagName, children: [], text: '' };
        parent.children.push(node);
        if (!isSelfClose) stack.push(node);
      }
    }
  }
  return root;
}

function localName(tagName) {
  const idx = tagName.indexOf(':');
  return idx >= 0 ? tagName.slice(idx + 1) : tagName;
}

function findFirst(node, lname) {
  if (localName(node.name) === lname) return node;
  for (const ch of node.children) {
    const found = findFirst(ch, lname);
    if (found) return found;
  }
  return null;
}

function countElements(node, lname) {
  let count = localName(node.name) === lname ? 1 : 0;
  for (const ch of node.children) {
    count += countElements(ch, lname);
  }
  return count;
}

/**
 * Dựng văn bản của một đoạn <w:p> theo trạng thái ĐÃ CHẤP NHẬN thay đổi:
 * - Bỏ hoàn toàn <w:del> và <w:delText>
 * - Giữ nguyên nội dung bên trong <w:ins>
 * - Bỏ các phần tử siêu dữ liệu không hiển thị (<w:pPr>, <w:rPr>, <w:instrText>)
 */
function extractParagraphText(pNode) {
  const parts = [];
  function walk(node) {
    const ln = localName(node.name);
    if (ln === 'del' || ln === 'delText' || ln === 'pPr' || ln === 'rPr' || ln === 'instrText' || ln === 'fldChar') {
      return;
    }
    if (node.name === '#text') {
      parts.push(node.text);
      return;
    }
    if (ln === 'tab') {
      parts.push('\t');
      return;
    }
    if (ln === 'br' || ln === 'cr') {
      parts.push('\n');
      return;
    }
    for (const ch of node.children) {
      walk(ch);
    }
  }
  walk(pNode);
  return parts.join('').replace(/[ \t]+/g, ' ').trim();
}

function extractTableLines(tblNode, stats, depth = 0) {
  stats.tableCount += 1;
  if (depth > 0) stats.nestedTableCount += 1;
  const rowsOut = [];
  for (const child of tblNode.children) {
    if (localName(child.name) !== 'tr') continue;
    const cellTexts = [];
    for (const tc of child.children) {
      if (localName(tc.name) !== 'tc') continue;
      const cellParts = [];
      for (const tcChild of tc.children) {
        const ln = localName(tcChild.name);
        if (ln === 'p') {
          const pTxt = extractParagraphText(tcChild);
          if (pTxt) cellParts.push(pTxt);
        } else if (ln === 'tbl') {
          const nestedLines = extractTableLines(tcChild, stats, depth + 1);
          if (nestedLines.length) cellParts.push(nestedLines.join(' ; '));
        }
      }
      cellTexts.push(cellParts.join(' '));
    }
    const line = cellTexts.filter(Boolean).join(' | ').trim();
    if (line) rowsOut.push(line);
  }
  return rowsOut;
}

/**
 * Đọc tệp .docx từ ArrayBuffer hoặc Uint8Array.
 */
export async function parseDocxBuffer(arrayBuffer, fileName = 'document.docx') {
  const entries = await extractZipEntries(arrayBuffer, ['word/document.xml', 'word/comments.xml']);
  const docXml = entries.get('word/document.xml');
  if (!docXml) {
    throw new Error('Tệp .docx thiếu phần tử bắt buộc word/document.xml.');
  }

  const docRoot = parseSimpleXml(docXml);
  const body = findFirst(docRoot, 'body');
  if (!body) {
    throw new Error('Tệp .docx không có thân văn bản <w:body>.');
  }

  const insertionCount = countElements(body, 'ins');
  const deletionCount = countElements(body, 'del');

  let commentCount = 0;
  const commentsXml = entries.get('word/comments.xml');
  if (commentsXml) {
    const commentsRoot = parseSimpleXml(commentsXml);
    commentCount = countElements(commentsRoot, 'comment');
  }

  const stats = { tableCount: 0, nestedTableCount: 0 };
  const rawBlocks = [];
  let paragraphCount = 0;

  for (const child of body.children) {
    const ln = localName(child.name);
    if (ln === 'p') {
      const txt = extractParagraphText(child);
      if (txt) {
        paragraphCount += 1;
        rawBlocks.push(txt);
      }
    } else if (ln === 'tbl') {
      const tableLines = extractTableLines(child, stats, 0);
      for (const tl of tableLines) {
        rawBlocks.push(tl);
      }
    }
  }

  const rawJoined = rawBlocks.join('\n');
  const normalizedFromNfd = hasNfdDecomposed(rawJoined);
  const text = toNfc(rawJoined);
  const placeholders = detectPlaceholders(text);

  const hasUnresolvedChanges = insertionCount > 0 || deletionCount > 0 || commentCount > 0;
  const warnings = [];
  if (hasUnresolvedChanges) {
    warnings.push(
      `Tài liệu còn thay đổi chưa chốt (${insertionCount} đoạn thêm <w:ins>, ${deletionCount} đoạn xóa <w:del>, ${commentCount} bình luận). Công cụ đã dựng văn bản theo trạng thái đã chấp nhận thay đổi.`
    );
  }
  if (normalizedFromNfd) {
    warnings.push('Phát hiện ký tự tiếng Việt tổ hợp (NFD); đã tự động chuẩn hóa về chuẩn dựng sẵn (NFC).');
  }
  if (placeholders.length > 0) {
    warnings.push(`Phát hiện ${placeholders.length} chỗ trống chờ điền (PLACEHOLDER_BLANK).`);
  }

  return {
    status: 'OK',
    format: 'docx',
    fileName,
    text,
    paragraphCount,
    tableCount: stats.tableCount,
    nestedTableCount: stats.nestedTableCount,
    trackChanges: {
      hasUnresolvedChanges,
      insertionCount,
      deletionCount,
      commentCount,
    },
    normalizedFromNfd,
    placeholders,
    warnings,
  };
}
