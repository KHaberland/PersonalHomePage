import type { MetadataRoute } from 'next';
import { headers } from 'next/headers';
import { getBaseUrl } from '@/lib/seo';

const LIVE_HOSTS = new Set(['olegsuvorov.com', 'www.olegsuvorov.com']);

function requestHost(headerValue: string | null): string {
  return (headerValue || '').split(':')[0]?.trim().toLowerCase() || '';
}

export default async function robots(): Promise<MetadataRoute.Robots> {
  const baseUrl = getBaseUrl();
  const hostHeader = (await headers()).get('host');
  const host = requestHost(hostHeader);
  const isLiveHost = LIVE_HOSTS.has(host) && !(hostHeader || '').includes(':');

  if (!isLiveHost) {
    return {
      rules: [
        {
          userAgent: '*',
          disallow: '/',
        },
      ],
    };
  }

  return {
    rules: [
      {
        userAgent: '*',
        allow: '/',
        disallow: ['/api/', '/_next/', '/manage/', '/admin/'],
      },
    ],
    sitemap: `${baseUrl}/sitemap.xml`,
  };
}
