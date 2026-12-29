// 画面には出さず、トップページのタブ、SNS での共有、RSS で使う名前
export const SITE_TITLE = '日記';
export const SITE_DESCRIPTION = 'Yutos の日記';

// base（/yutos-blog/）を付けたサイト内のリンクを作る
export function url(path = '') {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const clean = path.replace(/^\//, '');
  return `${base}/${clean}`;
}

export function formatDate(date: Date) {
  return date.toLocaleDateString('ja-JP', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    timeZone: 'Asia/Tokyo',
  });
}

export function isoDate(date: Date) {
  return date.toISOString().slice(0, 10);
}
