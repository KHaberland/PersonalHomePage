import { headers } from 'next/headers';
import { Section } from '@/components/Section';
import { getCmsPage } from '@/lib/cms-content';

const FALLBACK = {
  en: {
    title: 'Page not found',
    description: 'The page you requested does not exist or has been moved.',
    homeCta: 'Back to home',
  },
  ru: {
    title: 'Страница не найдена',
    description: 'Запрошенная страница не существует или была перемещена.',
    homeCta: 'На главную',
  },
  lv: {
    title: 'Lapa nav atrasta',
    description: 'Pieprasītā lapa neeksistē vai ir pārvietota.',
    homeCta: 'Uz sākumlapu',
  },
} as const;

export default async function LocaleNotFound() {
  const localeHeader = (await headers()).get('x-next-locale');
  const lang =
    localeHeader === 'ru' || localeHeader === 'lv' ? localeHeader : 'en';
  const fallback = FALLBACK[lang];
  const content = await getCmsPage('common', lang);
  const title = content.not_found?.title || fallback.title;
  const description = content.not_found?.description || fallback.description;
  const homeCta = content.not_found?.homeCta || fallback.homeCta;
  const homeHref = lang === 'en' ? '/en' : `/${lang}`;

  return (
    <Section bordered={false} scrollMargin={false}>
      <p className="eyebrow-blue mb-3">404</p>
      <h1 className="heading-1 mb-4 text-accent-orange">{title}</h1>
      <p className="lead mb-8 max-w-2xl">{description}</p>
      <a href={homeHref} className="btn-primary">
        {homeCta}
      </a>
    </Section>
  );
}
