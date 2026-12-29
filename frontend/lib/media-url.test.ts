import { afterEach, describe, expect, it, vi } from 'vitest';

import { absolutizeMediaUrl, absolutizeMediaUrlsInHtml } from './media-url';

describe('media-url', () => {
  afterEach(() => {
    vi.unstubAllEnvs();
  });

  it('absolutizeMediaUrl prefixes /media/ with API origin', () => {
    vi.stubEnv('NEXT_PUBLIC_API_URL', 'http://localhost:8000/api');
    expect(absolutizeMediaUrl('/media/uploads/a.png')).toBe(
      'http://localhost:8000/media/uploads/a.png'
    );
  });

  it('absolutizeMediaUrlsInHtml rewrites img src', () => {
    vi.stubEnv('NEXT_PUBLIC_API_URL', 'http://127.0.0.1:8000/api');
    const html = '<p><img src="/media/ChatGPT Image.png" alt="x"></p>';
    expect(absolutizeMediaUrlsInHtml(html)).toBe(
      '<p><img src="http://127.0.0.1:8000/media/ChatGPT Image.png" alt="x"></p>'
    );
  });

  it('leaves absolute and data URLs unchanged', () => {
    vi.stubEnv('NEXT_PUBLIC_API_URL', 'http://localhost:8000/api');
    expect(absolutizeMediaUrl('https://cdn.example/a.png')).toBe(
      'https://cdn.example/a.png'
    );
    const html = '<img src="https://cdn.example/a.png">';
    expect(absolutizeMediaUrlsInHtml(html)).toBe(html);
  });
});
