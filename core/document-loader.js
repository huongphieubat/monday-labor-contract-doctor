/**
 * Bộ điều phối nạp tệp .docx / .pdf thuần ES module, không phụ thuộc chrome.*.
 */

import { parseDocxBuffer } from './docx-parser.js';
import { parsePdfBuffer } from './pdf-parser.js';

export async function parseContractBuffer(arrayBuffer, fileName = '') {
  const lower = String(fileName || '').toLowerCase();
  const bytes = arrayBuffer instanceof Uint8Array ? arrayBuffer : new Uint8Array(arrayBuffer);

  const isPdfMagic =
    bytes.byteLength >= 4 &&
    bytes[0] === 0x25 &&
    bytes[1] === 0x50 &&
    bytes[2] === 0x44 &&
    bytes[3] === 0x46;

  const isZipMagic =
    bytes.byteLength >= 4 &&
    bytes[0] === 0x50 &&
    bytes[1] === 0x4b &&
    (bytes[2] === 0x03 || bytes[2] === 0x05 || bytes[2] === 0x07);

  if (lower.endsWith('.pdf') || (!lower.endsWith('.docx') && isPdfMagic)) {
    return parsePdfBuffer(bytes, fileName || 'document.pdf');
  }
  if (lower.endsWith('.docx') || isZipMagic) {
    return parseDocxBuffer(bytes, fileName || 'document.docx');
  }

  return {
    status: 'UNSUPPORTED_FORMAT',
    format: 'unknown',
    fileName,
    text: '',
    warnings: ['Định dạng tệp không được hỗ trợ. Bản đầu chỉ nhận tệp .docx và .pdf có lớp chữ.'],
  };
}
