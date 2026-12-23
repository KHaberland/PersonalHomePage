/**
 * Rewrite relative Django media paths in HTML so images work on the Next.js origin.
 * CKEditor stores src="/media/..." which the browser would resolve against :3000.
 */

function getMediaOrigin(): string {
  const apiUrl =
    process.env.NEXT_PUBLIC_API_URL?.trim() || 'http://localhost:8000/api';
  return apiUrl.replace(/\/api\/?$/, '');
}

/** Absolute URL for a media path or leave external URLs unchanged. */
export function absolutizeMediaUrl(url: string | null | undefined): string {
  if (!url) return '';
  const trimmed = url.trim();
  if (!trimmed) return '';
  if (/^https?:\/\//i.test(trimmed) || trimmed.startsWith('data:')) {
    return trimmed;
  }
  const origin = getMediaOrigin();
  if (trimmed.startsWith('/media/')) {
    return `${origin}${trimmed}`;
  }
  if (trimmed.startsWith('media/')) {
    return `${origin}/${trimmed}`;
  }
  return trimmed;
}

/**
 * Replace src/href="/media/..." (and media/...) in HTML with absolute backend URLs.
 */
export function absolutizeMediaUrlsInHtml(
  html: string | null | undefined
): string {
  if (html == null || typeof html !== 'string' || !html.includes('media')) {
    return html ?? '';
  }

  const origin = getMediaOrigin();
  return html.replace(
    /\b(src|href)=(["'])(\/?media\/[^"']+)\2/gi,
    (_match, attr: string, quote: string, path: string) => {
      if (/^https?:\/\//i.test(path)) {
        return `${attr}=${quote}${path}${quote}`;
      }
      const normalized = path.startsWith('/') ? path : `/${path}`;
      return `${attr}=${quote}${origin}${normalized}${quote}`;
    }
  );
}
