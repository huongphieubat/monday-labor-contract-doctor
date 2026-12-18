/**
 * Tệp nền duy nhất sử dụng API chrome.*: chỉ mở trang rà soát nội bộ của tiện ích
 * khi người dùng bấm vào biểu tượng tiện ích trên thanh công cụ.
 */

chrome.action.onClicked.addListener(() => {
  const url = chrome.runtime.getURL('app/index.html');
  chrome.tabs.create({ url });
});
