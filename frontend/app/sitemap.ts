import type { MetadataRoute } from 'next';
import { CALCULATOR_SLUGS } from '@/components/calculators';
import { getPosts } from '@/lib/api';
import type { Lang } from '@/lib/api-types';
import { getBaseUrl } from '@/lib/seo';
import { routing } from '@/i18n/routing';

const STATIC_PATHS = [
  '',
  '/about',
  '/experience',
  '/expertise',
  '/solutions',
  '/tools',
  '/knowledge',
  '/blog',
  '/book',
  '/contact',
  '/privacy',
  '/cookie-policy',
  '/terms',
];

async function getPublishedPostSlugs(lang: Lang): Promise<string[]> {
  const slugs: string[] = [];
  let page = 1;

  while (page <= 50) {
    const data = await getPosts(lang, { page: String(page) }).catch(() => null);
    if (!data) break;
    for (const post of data.results) {
      if (post.slug) slugs.push(post.slug);
    }
    if (!data.next) break;
    page += 1;
  }

  return slugs;
}

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = getBaseUrl();
  const entries: MetadataRoute.Sitemap = [];

  for (const locale of routing.locales) {
    const localePrefix = `/${locale}`;
    const lang = locale as Lang;

    // Статические страницы
    for (const path of STATIC_PATHS) {
      entries.push({
        url: `${baseUrl}${localePrefix}${path}`,
        lastModified: new Date(),
        changeFrequency: path === '' ? 'weekly' : 'monthly',
        priority: path === '' ? 1 : 0.8,
      });
    }

    // Страницы калькуляторов
    for (const slug of CALCULATOR_SLUGS) {
      entries.push({
        url: `${baseUrl}${localePrefix}/tools/${slug}`,
        lastModified: new Date(),
        changeFrequency: 'monthly',
        priority: 0.7,
      });
    }

    const postSlugs = await getPublishedPostSlugs(lang);
    for (const slug of postSlugs) {
      entries.push({
        url: `${baseUrl}${localePrefix}/blog/${slug}`,
        lastModified: new Date(),
        changeFrequency: 'monthly',
        priority: 0.6,
      });
    }
  }

  return entries;
}
