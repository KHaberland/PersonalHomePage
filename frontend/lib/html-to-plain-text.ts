/**
 * Короткие поля CMS иногда сохраняются с обёрткой <p>...</p> и &nbsp; из CKEditor.
 * Убирает теги, HTML-сущности и лишние пробелы для безопасного вывода как обычного текста.
 * Снимает только теги с буквенным именем (p, br, …), чтобы не трогать «< 10 mm» / «> 5 mm».
 */
export function htmlToPlainText(html: string): string {
  return html
    .replace(/<p\b[^>]*>/gi, '')
    .replace(/<\/p>/gi, ' ')
    .replace(/<br\s*\/?>/gi, ' ')
    .replace(/<\/?[a-zA-Z][^>]*>/g, '')
    .replace(/&nbsp;|&#160;|&#xA0;/gi, ' ')
    .replace(/&quot;|&#34;/gi, '"')
    .replace(/&#39;|&apos;/gi, "'")
    .replace(/&amp;/gi, '&')
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/\u00A0/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}
